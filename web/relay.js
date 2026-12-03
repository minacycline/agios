/* Church link: one servant's taps move every device in the same church.
   A device only tells the relay its church code (and, for a servant, the servant code). Nothing about a child is sent.
   If the link is lost, the journey falls back to the arrows and keeps trying quietly. */
(function () {
  const q = /[?&]relay=([^&]+)/.exec(location.search), local = ['localhost', '127.0.0.1'].indexOf(location.hostname) >= 0;
  // On a developer's own computer (localhost) the church link is off unless ?relay=... says where it is, so tests never touch the real relay.
  const BASE = String(local ? (q ? decodeURIComponent(q[1]) : '') : (window.AGIOS_RELAY || '')).replace(/\/+$/, '');
  const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', CODE = /^[A-HJ-NP-Z2-9]{4}$/, PASS = /^\d{4}$/;
  const mem = {};
  const rd = k => { try { const v = localStorage.getItem(k); return v === null ? (mem[k] || null) : v; } catch (e) { return mem[k] || null; } };
  const wr = (k, v) => { mem[k] = v; try { localStorage.setItem(k, v); } catch (e) {} };
  const rm = k => { delete mem[k]; try { localStorage.removeItem(k); } catch (e) {} };
  let ws = null, cb = {}, want = false, up = false, authed = false, backoff = 1000, timer = null, pingT = null, lastMsg = 0, devices = 0, servants = 0, pending = null, last = null;

  const enabled = () => !!BASE;
  const code = () => (enabled() && CODE.test(rd('agiosChurch') || '')) ? rd('agiosChurch') : null;
  const leading = () => !!(code() && PASS.test(rd('agiosServant') || ''));
  const clean = c => String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  const api = (c, what, opt) => fetch(BASE + '/room/' + c + '/' + what, opt).then(r => r.json());

  function open() {
    if (!want || !code() || ws) return;
    let s; try { s = ws = new WebSocket(BASE.replace(/^http/, 'ws') + '/room/' + code() + '/ws'); } catch (e) { ws = null; return retry(); }
    s.onopen = () => {
      if (ws !== s) return; backoff = 1000; up = true; lastMsg = Date.now();
      if (leading()) s.send(JSON.stringify({ t: 'auth', code: code(), pass: rd('agiosServant') }));
      cb.up && cb.up();
      pingT = setInterval(() => { if (Date.now() - lastMsg > 130000) { try { s.close(); } catch (e) {} return; } try { s.send('ping'); } catch (e) {} }, 60000);   // one small check a minute, to notice a dead link
    };
    s.onmessage = e => {
      if (ws !== s) return; lastMsg = Date.now(); if (e.data === 'pong') return;
      let m; try { m = JSON.parse(e.data); } catch (x) { return; }
      if (m.t === 'state') { last = m; cb.state && cb.state(m); }
      else if (m.t === 'auth') { authed = !!m.ok; if (m.devices) devices = m.devices; if (!m.ok && m.why === 'wrong') rm('agiosServant'); if (authed && pending !== null) { const p = pending; pending = null; send(p); } cb.auth && cb.auth(m); }
      else if (m.t === 'ack') { devices = m.devices; servants = m.servants || 0; cb.ack && cb.ack(m); }
    };
    s.onclose = s.onerror = () => { if (ws !== s) return; drop(); if (want) { cb.down && cb.down(); retry(); } };
  }
  function drop() { clearInterval(pingT); ws = null; up = false; authed = false; }
  function retry() { clearTimeout(timer); timer = setTimeout(open, backoff); backoff = Math.min(backoff * 2, 20000); }
  function connect(callbacks) { cb = callbacks || {}; want = true; clearTimeout(timer); open(); }
  function disconnect() { want = false; clearTimeout(timer); const s = ws; drop(); cb = {}; pending = null; if (s) { s.onclose = s.onerror = s.onmessage = s.onopen = null; try { s.close(); } catch (e) {} } }
  // Servant: tell every device which stop we are on. If the link is down right now, it is sent as soon as it is back.
  function send(stop) { if (!leading()) return false; if (ws && up && authed) { ws.send(JSON.stringify({ t: 'set', stop })); return true; } pending = stop; return false; }
  // Servant: set the language for the whole church.
  function lang(code) { if (ws && up && authed) { ws.send(JSON.stringify({ t: 'lang', lang: code })); return true; } return false; }
  function end() { if (ws && up && authed) ws.send(JSON.stringify({ t: 'end' })); }
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && want && !ws) { backoff = 1000; clearTimeout(timer); open(); } });
  addEventListener('online', () => { if (want && !ws) { backoff = 1000; clearTimeout(timer); open(); } });

  // Start a new church link. The relay picks nothing: this device makes a code and asks for it.
  async function create(pass) {
    if (!PASS.test(pass)) throw new Error('The servant code must be 4 numbers.');
    for (let n = 0; n < 6; n++) {
      let c = ''; const r = crypto.getRandomValues(new Uint8Array(4)); for (let i = 0; i < 4; i++) c += ABC[r[i] % 32];
      const res = await api(c, 'create', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ pass }) });
      if (res.ok) { wr('agiosChurch', c); wr('agiosServant', pass); return c; }
      if (res.why === 'limit') throw new Error('Too many new church links were made from here today. Please try again tomorrow.');
      if (res.why !== 'taken') throw new Error('The church link could not be made (' + (res.why || 'unknown') + ').');
    }
    throw new Error('The church link could not be made. Please try again.');
  }
  // Check a servant code without saving anything.
  function check(c, pass) {
    return new Promise(res => {
      let done = false, s; const fin = v => { if (done) return; done = true; try { s.close(); } catch (e) {} res(v); };
      try { s = new WebSocket(BASE.replace(/^http/, 'ws') + '/room/' + c + '/ws'); } catch (e) { return res('down'); }
      s.onopen = () => s.send(JSON.stringify({ t: 'auth', code: c, pass }));
      s.onmessage = e => { let m; try { m = JSON.parse(e.data); } catch (x) { return; } if (m.t === 'auth') fin(m.ok ? 'ok' : m.why); };
      s.onerror = s.onclose = () => fin('down'); setTimeout(() => fin('down'), 8000);
    });
  }
  // Join a church. With a servant code this device can lead. Without it, it only follows.
  async function join(c, pass) {
    c = clean(c); if (!CODE.test(c)) throw new Error('A church code has 4 letters or numbers.');
    let info; try { info = await api(c, 'info'); } catch (e) { throw new Error('The church link cannot be reached right now.'); }
    if (!info.exists) throw new Error('There is no church with that code. Please check it.');
    if (pass) {
      if (!PASS.test(pass)) throw new Error('The servant code must be 4 numbers.');
      const r = await check(c, pass);
      if (r === 'wait') throw new Error('Too many wrong tries. Please wait 5 minutes.');
      if (r !== 'ok') throw new Error(r === 'wrong' ? 'That is not the servant code.' : 'The church link cannot be reached right now.');
      wr('agiosServant', pass);
    } else rm('agiosServant');
    wr('agiosChurch', c); return c;
  }
  function leave() { disconnect(); rm('agiosChurch'); rm('agiosServant'); last = null; }
  const familyLink = () => code() ? location.origin + location.pathname + '?church=' + code() : '';

  // A family link (…?church=CODE) joins this device to the church one time. Asked once, then remembered.
  const fromLink = (async () => {
    const m = /[?&]church=([^&#]+)/.exec(location.search); if (!m || !enabled()) return null;
    try { history.replaceState(null, '', location.pathname + location.search.replace(/([?&])church=[^&#]+&?/, '$1').replace(/[?&]$/, '') + location.hash); } catch (e) {}
    const c = clean(decodeURIComponent(m[1])); if (c === code()) return c;
    try { const keep = code() === c ? rd('agiosServant') : null; await join(c, keep); return c; } catch (e) { return null; }
  })();

  window.AgiosRelay = { enabled, code, leading, connect, disconnect, send, end, lang, create, join, leave, familyLink, fromLink, get up() { return up; }, get authed() { return authed; }, get devices() { return devices; }, get servants() { return servants; }, get last() { return last; } };
})();
