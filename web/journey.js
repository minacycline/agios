/* Journey screen. Shows one liturgy stop at a time.
   It listens by itself and goes to the part it hears. Back and Next are the
   manual backup. */
(function () {
  const G = window.AgiosGuides, $ = id => document.getElementById(id);
  let sections = [], idx = 0, tracker = null, demoTimer = null, waiting = false, starting = false, pendingAuto = false, quietCount = 0;
  const TEST_NO_MIC = /[?&]nomic=1/.test(location.search);   // for screenshots and tests

  async function load() {
    const r = await fetch('../content/sections.json'); sections = (await r.json()).sections;
    idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0)));
    $('jDots').innerHTML = sections.map(() => '<i></i>').join('');
    render(false);
    if (pendingAuto) { pendingAuto = false; if (!TEST_NO_MIC) startListening(); }
  }

  function render(animate) {
    const g = $('jGuide'), mode = window.AgiosGuide.get().mode;
    if (waiting) {                                       // listening, place not found yet: never guess
      const who = mode === 'demi' ? 'demi' : 'kiro';
      g.innerHTML = window.AgiosGuide.draw(who, 'listen'); g.classList.add('still');
      $('jName').textContent = 'Listening for the Liturgy';
      $('jWho').textContent = who === 'kiro' ? 'Kiro' : 'Demi';
      $('jLine').textContent = 'I am listening to find where we are in the Liturgy.';
      $('jRow').hidden = true; $('jSayBox').hidden = true;
      [...$('jDots').children].forEach(d => d.className = '');
      $('jPrevStop').hidden = $('jNextStop').hidden = true;
      $('jBack').disabled = true; $('jNext').textContent = 'Next';
      $('journey').setAttribute('aria-label', 'Listening for the Liturgy');
      return;
    }
    const s = sections[idx]; if (!s) return;
    $('jRow').hidden = false;
    const kiroTurn = mode === 'kiro' ? true : mode === 'demi' ? false : idx % 2 === 0;   // both: take turns, one comment per stop
    g.innerHTML = window.AgiosGuide.draw(kiroTurn ? 'kiro' : 'demi', s.pose);
    g.classList.toggle('still', !!s.keep_still);
    $('jName').textContent = s.path_stop;
    $('jWho').textContent = kiroTurn ? 'Kiro' : 'Demi';
    $('jLine').textContent = kiroTurn ? s.kiro_line : s.demi_line;
    $('jLook').textContent = s.look_up;
    $('jTurnLabel').textContent = s.think_about ? 'Think about' : 'Your turn';
    $('jTurn').textContent = s.think_about || s.your_turn;
    const say = s.say_it_with_me;
    $('jSayBox').hidden = !say;
    if (say) { $('jSay').textContent = say.text; $('jSound').textContent = say.sound ? 'Say: ' + say.sound + (say.meaning ? '  (' + say.meaning + ')' : '') : ''; $('jSound').hidden = !say.sound; }
    [...$('jDots').children].forEach((d, i) => d.className = i < idx ? 'done' : i === idx ? 'now' : '');
    $('jPrevStop').hidden = idx === 0; $('jNextStop').hidden = idx === sections.length - 1;
    $('jBack').disabled = idx === 0; $('jNext').textContent = idx === sections.length - 1 ? 'Finish' : 'Next';
    $('journey').setAttribute('aria-label', 'Stop ' + (idx + 1) + ' of ' + sections.length + ': ' + s.path_stop);
    if (animate) { for (const [el, c] of [[g, 'walk'], [$('jBubble'), 'pop']]) { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); } }
    sessionStorage.setItem('agiosStop', idx);
  }

  function setStop(i, why) {
    i = Math.max(0, Math.min(sections.length - 1, i)); if (i === idx && !waiting) return;
    idx = i; waiting = false; render(true); if (why) note(why);
  }
  function note(t) { $('jNote').textContent = t; }

  // Test report: everything it heard and decided, so Mina can send it after a test. Kept only until the page closes.
  const report = [];
  const clock = () => new Date().toTimeString().slice(0, 8);
  function logLine(t) { report.push(clock() + '  ' + t); if (report.length > 3000) report.shift(); }
  function reportText() {
    const build = (document.querySelector('meta[name=build]') || {}).content;
    return ['AGIOS TEST REPORT', 'Version: ' + build, 'Date: ' + new Date().toString(), 'Device: ' + navigator.userAgent,
      'Screen: ' + innerWidth + ' x ' + innerHeight, 'Lines: ' + report.length, ''].concat(report).join('\n');
  }
  function openReport() { $('rText').value = reportText(); $('report').hidden = false; }
  async function copyReport() {
    const t = $('rText').value;
    try { await navigator.clipboard.writeText(t); $('rCopy').textContent = 'Copied'; }
    catch (e) { $('rText').focus(); $('rText').select(); try { document.execCommand('copy'); $('rCopy').textContent = 'Copied'; } catch (e2) { $('rCopy').textContent = 'Select all and copy'; } }
    setTimeout(() => { $('rCopy').textContent = 'Copy report'; }, 2500);
  }
  const baseNote = 'Test version. Words are drafts, not yet approved by Abouna.';

  // Pretend liturgy: plays a made-up transcript through the real listener logic.
  async function demo() {
    if (demoTimer) { clearInterval(demoTimer); demoTimer = null; $('jDemo').textContent = 'Pretend'; note(baseNote); return; }
    const [cues, lines] = await Promise.all([fetch('../listener/cues.json').then(r => r.json()), fetch('../listener/demo_transcript.json').then(r => r.json())]);
    tracker = window.AgiosTracker.create({ order: sections.map(s => s.id), cues: cues.cues });
    if (window.AgiosListen.on) stopListening();
    idx = 0; waiting = false; render(true); let k = 0; $('jDemo').textContent = 'Stop pretend';
    demoTimer = setInterval(() => {
      const l = lines.lines[k++]; if (!l) { clearInterval(demoTimer); demoTimer = null; $('jDemo').textContent = 'Pretend'; note('Pretend liturgy finished.'); return; }
      const r = tracker.feed(l.text, l.t);
      note('Pretend hearing: "' + l.text + '"' + (r.moved ? '' : '  (staying)'));
      if (r.moved) setStop(r.index);
    }, 2600);
  }

  // Listening: starts by itself when the journey opens. This device hears the
  // liturgy, finds the part, goes straight to it, and keeps following from there.
  async function startListening() {
    const L = window.AgiosListen;
    if (L.on || starting) return;
    starting = true;
    if (demoTimer) demo();
    try {
      const cues = await fetch('../listener/cues.json').then(r => r.json());
      tracker = window.AgiosTracker.create({ order: sections.map(s => s.id), cues: cues.cues, config: { locate: true, farSkip: true, notForLocating: cues.not_for_locating || [] } });
      waiting = true; render(false); $('jListen').textContent = 'Stop listening';
      await L.start({
        status: t => { note(t); if (!/%$/.test(t)) logLine('STATUS  ' + t); },
        quiet: () => { note('Listening... (quiet right now)'); quietCount++; },
        text: (text, t, ms) => {
          if (quietCount) { logLine('(quiet for ' + quietCount + ' pieces)'); quietCount = 0; }
          const r = tracker.feed(text, t);
          logLine('HEARD   "' + text + '"  [' + (ms / 1000).toFixed(1) + ' s]');
          logLine(r.moved ? '  MOVED to ' + r.section + ' (sure ' + r.confidence + ')' : '  stayed at ' + (r.section || 'waiting') + ': ' + r.reason);
          note('Heard: "' + text + '"' + (r.moved ? '' : '  (staying)') + '  [' + (ms / 1000).toFixed(1) + ' s]');
          if (r.moved) setStop(r.index);
        }
      });
    } catch (e) {
      L.stop(); waiting = false; render(false); $('jListen').textContent = 'Start listening';
      note('Could not listen: ' + (e.message || e) + '. Use Back and Next.'); logLine('PROBLEM could not listen: ' + (e.message || e));
    }
    starting = false;
  }
  function stopListening() {
    if (window.AgiosListen.on) window.AgiosListen.stop();
    if (demoTimer) demo();
    $('jListen').textContent = 'Start listening';
    if (waiting) { waiting = false; render(false); }
    note(baseNote);
  }
  function manual(i) { const was = waiting; setStop(was ? 0 : i); logLine('BY HAND to ' + sections[idx].id); if (tracker && window.AgiosListen.on) tracker.jump(idx); }

  function refresh(autoListen) {
    if (!sections.length) { pendingAuto = !!autoListen; return; }
    idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0))); render(false);
    if (autoListen && !TEST_NO_MIC) startListening();
  }
  window.AgiosJourney = { load, setStop, refresh, stopListening, get sections() { return sections; } };
  document.addEventListener('DOMContentLoaded', () => {
    $('jBack').addEventListener('click', () => manual(idx - 1));
    $('jNext').addEventListener('click', () => { if (idx === sections.length - 1) location.hash = 'end'; else manual(idx + 1); });
    $('jDemo').addEventListener('click', demo); $('jDemo').hidden = !/[?&]test=1/.test(location.search);
    $('jReport').addEventListener('click', openReport); $('rCopy').addEventListener('click', copyReport); $('rClose').addEventListener('click', () => { $('report').hidden = true; });
    $('jListen').addEventListener('click', () => { if (window.AgiosListen.on || starting) stopListening(); else { window.AgiosListen.prime(); startListening(); } });
    note(baseNote); load();
  });
})();
