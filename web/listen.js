/* Listen (test): this device's microphone -> Whisper in the browser -> heard text.
   TEST ONLY for now. Nothing is recorded or sent anywhere; sound is turned into
   text on the device and then thrown away. */
(function () {
  const RATE = 16000;
  // Which hearing model: English only (small, fast) or English and Arabic (bigger, one-time download, slower).
  // Measured 2026-12-03 on the mini PC, Arabic read speech (5 FLEURS clips): base got 53% of words right at 0.43 s per second of sound.
  const hearSet = () => { try { return localStorage.getItem('agiosHear') || 'en'; } catch (e) { return 'en'; } };
  const modelFor = h => h === 'en' ? 'Xenova/whisper-tiny.en' : 'Xenova/whisper-base';
  let loaded = '';
  let WINDOW = 5; const STEP = 2;   // every 2 seconds, listen again to the last 5 seconds, so it reacts quickly
  let worker = null, ready = false, loading = null, busy = false, ctx = null, stream = null, node = null, buf = [], bufLen = 0, t0 = 0, on = false, cb = {}, wake = null, busyAt = 0, tap = '';
  const say = t => cb.status && cb.status(t);

  function resample(input, inRate) {
    if (inRate === RATE) return input;
    const ratio = inRate / RATE, n = Math.floor(input.length / ratio), out = new Float32Array(n);
    for (let i = 0; i < n; i++) { const a = Math.floor(i * ratio), b = Math.min(input.length, Math.floor((i + 1) * ratio)); let s = 0; for (let j = a; j < b; j++) s += input[j]; out[i] = s / Math.max(1, b - a); }
    return out;
  }

  function ensureWorker() {
    const want = modelFor(hearSet());
    if ((ready || loading) && loaded !== want) { try { worker && worker.terminate(); } catch (x) {} worker = null; ready = false; loading = null; busy = false; }
    if (ready) return Promise.resolve();
    if (loading) return loading;
    loading = new Promise((res, rej) => {
      let last = performance.now();
      const w = worker = new Worker('listen-worker.js', { type: 'module' });
      // If nothing arrives for a while (very slow or broken internet), give up cleanly instead of waiting forever.
      const watch = setInterval(() => { if (ready || worker !== w) return clearInterval(watch);
        if (performance.now() - last > API.stallMs) { clearInterval(watch); try { w.terminate(); } catch (x) {} worker = null; loading = null; rej(new Error('the hearing could not get ready (slow or no internet)')); } }, 1000);
      worker.onmessage = e => {
        const m = e.data; last = performance.now();
        if (m.type === 'progress') say('Getting the hearing model (one time): ' + m.pct + '%');
        else if (m.type === 'ready') { ready = true; res(); }
        else if (m.type === 'text') { busy = false; cb.text && cb.text(m.text, m.t, m.ms); }
        else if (m.type === 'error') { busy = false; say('Hearing problem: ' + m.message); if (!ready) { try { w.terminate(); } catch (x) {} worker = null; loading = null; rej(new Error(m.message)); } }
      };
      // If the hearing part dies (for example the phone ran out of memory), forget it so it can be started fresh.
      worker.onerror = e => { const was = ready; try { w.terminate(); } catch (x) {} worker = null; ready = false; loading = null; busy = false;
        if (was) { if (on && cb.lost) cb.lost('the hearing part stopped'); } else rej(new Error(e.message || 'the hearing part could not start')); };
      loaded = want; worker.postMessage({ type: 'load', model: want, multi: !/\.en$/.test(want) });
    });
    return loading;
  }

  function send(samples, t) {
    let e = 0, n = 0; for (let i = 0; i < samples.length; i += 4) { e += samples[i] * samples[i]; n++; }
    if (Math.sqrt(e / n) < 0.006) { cb.quiet && cb.quiet(); return false; }
    if (busy && performance.now() - busyAt > 25000) {   // stuck on one piece for far too long: start the hearing part again
      try { worker.terminate(); } catch (x) {} worker = null; ready = false; loading = null; busy = false; if (cb.lost) cb.lost('one piece took too long'); return false; }
    if (busy || !worker || !ready) return false;
    busy = true; busyAt = performance.now(); worker.postMessage({ type: 'audio', samples, t }, [samples.buffer]); return true;
  }

  async function start(callbacks) {
    cb = callbacks || {};
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) throw new Error('this browser cannot use the microphone here');
    say('Asking for the microphone...');
    stream = await navigator.mediaDevices.getUserMedia({ audio: { channelCount: 1, echoCancellation: false, noiseSuppression: false, autoGainControl: true } });
    prime(); if (ctx.state === 'suspended') { try { await ctx.resume(); } catch (e) {} }
    const src = ctx.createMediaStreamSource(stream), mute = ctx.createGain(); mute.gain.value = 0;
    // New way first (sound is collected off the main thread). Older browsers use the old way.
    let feed = null; node = null; tap = 'old';
    try { if (ctx.audioWorklet && window.AudioWorkletNode) { await ctx.audioWorklet.addModule('listen-tap.js'); node = new AudioWorkletNode(ctx, 'agios-tap', { numberOfInputs: 1, numberOfOutputs: 1, channelCount: 1 }); node.port.onmessage = e => { if (feed) feed(e.data); }; tap = 'new'; } } catch (e) { node = null; tap = 'old'; }
    if (!node) { node = ctx.createScriptProcessor(4096, 1, 1); node.onaudioprocess = e => { if (feed) feed(new Float32Array(e.inputBuffer.getChannelData(0))); }; }
    src.connect(node); node.connect(mute); mute.connect(ctx.destination);
    say('Getting the hearing model (one time)...');
    await ensureWorker();
    WINDOW = hearSet() === 'en' ? 5 : 8;   // Arabic needs longer pieces (5 seconds cut words in half and made it loop)
    on = true; t0 = performance.now(); buf = []; bufLen = 0;
    const rate = ctx.sampleRate, winN = Math.floor(rate * WINDOW), stepN = Math.floor(rate * STEP);
    let fresh = 0;
    feed = d => {
      if (!on) return;
      buf.push(d); bufLen += d.length; fresh += d.length;
      if (cb.level) { let q = 0; for (let i = 0; i < d.length; i += 8) q += d[i] * d[i]; cb.level(Math.sqrt(q / (d.length / 8))); }   // how loud right now, for the listening picture
      while (bufLen - buf[0].length >= winN) { bufLen -= buf[0].length; buf.shift(); }   // keep only the last few seconds
      if (fresh < stepN || (busy && performance.now() - busyAt < 25000)) return;   // if still working on the last piece, send as soon as it is free
      fresh = 0;
      const all = new Float32Array(bufLen); let o = 0; for (const b of buf) { all.set(b, o); o += b.length; }
      send(resample(all, rate), (performance.now() - t0) / 1000);
    };
    stream.getAudioTracks().forEach(tr => { tr.onended = () => { if (on && cb.lost) cb.lost('the microphone was taken away'); }; });
    await keepAwake();
    say(ctx.state !== 'running' ? 'Tap the screen once so I can listen.' : 'Listening...');
    ctx.onstatechange = () => { if (on && ctx) say(ctx.state === 'running' ? 'Listening...' : 'Tap the screen once so I can listen.'); };
  }

  async function keepAwake() { try { if (navigator.wakeLock) wake = await navigator.wakeLock.request('screen'); } catch (e) { /* screen may sleep on this device */ } }
  // Coming back to the app (after the phone was locked or another app was open): wake the sound engine and the screen lock again.
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState !== 'visible' || !on) return;
    if (ctx && ctx.state !== 'running') ctx.resume().catch(() => {});
    if (stream && stream.getAudioTracks().some(tr => tr.readyState === 'ended')) { if (cb.lost) cb.lost('the microphone stopped while the app was away'); return; }
    keepAwake();
  });

  // Call inside a tap, so phones let the sound engine start.
  function prime() { if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume().catch(() => {}); }
  document.addEventListener('pointerdown', () => { if (on && ctx && ctx.state === 'suspended') ctx.resume().catch(() => {}); });

  function stop() {
    on = false;
    if (node) { node.onaudioprocess = null; if (node.port) node.port.onmessage = null; try { node.disconnect(); } catch (e) {} }
    if (stream) stream.getTracks().forEach(t => { t.onended = null; t.stop(); });
    if (ctx) { ctx.onstatechange = null; try { ctx.close(); } catch (e) {} }
    busy = false; cb = {};
    if (wake) { try { wake.release(); } catch (e) {} }
    node = stream = ctx = wake = null;
  }

  // For checking the hearing with a sound file instead of the microphone.
  async function testUrl(url, callbacks) {
    cb = callbacks || {}; await ensureWorker();
    const ac = new (window.AudioContext || window.webkitAudioContext)();
    const audio = await ac.decodeAudioData(await (await fetch(url)).arrayBuffer());
    const mono = resample(audio.getChannelData(0), audio.sampleRate); ac.close();
    const out = [], step = RATE * STEP, userText = cb.text;
    for (let i = 0; i + RATE < mono.length; i += step) {
      await new Promise(res => {
        cb.text = (x, t, ms) => { out.push({ t, text: x, ms }); userText && userText(x, t, ms); res(); };
        busy = false; if (!send(mono.slice(Math.max(0, i + step - RATE * WINDOW), i + step), (i + step) / RATE)) res();
      });
    }
    cb.text = userText; return out;
  }

  // Get the hearing model ready early, so listening can begin the moment the journey opens.
  function preload() { return ensureWorker().catch(() => {}); }

  const API = window.AgiosListen = { start, stop, prime, preload, testUrl, hear: hearSet, stallMs: 30000, get on() { return on; }, get tap() { return tap; } };
})();
