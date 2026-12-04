/* Journey screen. Shows one liturgy stop at a time.
   It listens by itself and goes to the part it hears. Back and Next are the
   manual backup. */
(function () {
  const G = window.AgiosGuides, $ = id => document.getElementById(id);
  let sections = [], idx = 0, tracker = null, demoTimer = null, waiting = false, starting = false, pendingAuto = false, quietCount = 0, lvl = 0;
  let listenTok = 0, needTap = false, loadFailed = false, quietStart = false;
  let trying = { phase: 'ready', pct: '', heard: '', pieces: 0, since: 0 };   // what the listening screen tells the child while it looks for the place
  const church = () => sessionStorage.getItem('agiosMode') !== 'home';
  const R = window.AgiosRelay;
  let linkOn = false, following = false, linkDownT = null, lastN = null;   // church link: this device follows the servant
  const linked = () => !!(R && R.code());
  const busyListening = () => window.AgiosListen.on || (starting && !quietStart) || following;   // a quiet retry keeps the arrows until it really hears
  const onJourney = () => location.hash === '#journey';
  const TEST_NO_MIC = /[?&]nomic=1/.test(location.search) || !(window.AGIOS_VOICE === true || /[?&]voice=1/.test(location.search));   // voice off (config.js) or tests: never use the microphone

  // ---------- Languages: each church (or family) picks the language of the words ----------
  let langs = [{ code: 'en', name: 'English', file: 'sections.json', dir: 'ltr' }], lang = 'en', churchLang = null;
  const ownLang = () => { try { return localStorage.getItem('agiosLang'); } catch (e) { return null; } };
  const langOf = code => langs.find(l => l.code === code);
  async function fetchStops(L) { const r = await fetch('../content/' + L.file); const j = await r.json(); if (!j.sections || !j.sections.length) throw new Error('empty'); return j.sections; }
  function applyDir(L) { const d = L.dir === 'rtl' ? 'rtl' : 'ltr'; document.querySelector('#journey .j-words').dir = d; $('jName').dir = d; $('journey').lang = L.code; }
  // from: 'device' (a grown-up chose it here; it wins and is remembered) or 'church' (the servant chose it for everyone)
  async function setLang(code, from) {
    if (from === 'church') { churchLang = code; if (ownLang() && langOf(ownLang())) return; }
    const L = langOf(code); if (!L) return;
    if (from === 'device') { try { localStorage.setItem('agiosLang', code); } catch (e) {} if (linkOn && R.leading()) R.lang(code); }
    if (code === lang && sections.length) return langBox();
    try { const next = await fetchStops(L); sections = next; lang = L.code; applyDir(L); idx = Math.min(idx, sections.length - 1); geo = null; $('jDots').innerHTML = sections.map(() => '<i></i>').join(''); render(false); logLine('LANGUAGE ' + L.name + ' (' + from + ')'); }
    catch (e) { logLine('PROBLEM language ' + code + ' could not be loaded, staying on ' + lang); }
    langBox();
  }
  function langBox() {
    if (!$('sLang')) return; $('sLang').hidden = langs.length < 2;
    $('sLangBtns').innerHTML = langs.map(l => '<button type="button" data-lang="' + l.code + '" aria-pressed="' + (l.code === lang) + '">' + l.name + '</button>').join('');
  }

  async function load() {
    try {
      try { const j = await (await fetch('../content/languages.json')).json(); if (j.languages && j.languages.length) langs = j.languages; } catch (e) { /* older copy or no internet: English */ }
      const L = langOf(ownLang()) || langOf(churchLang) || langs[0];
      try { sections = await fetchStops(L); lang = L.code; applyDir(L); } catch (e) { if (L === langs[0]) throw e; sections = await fetchStops(langs[0]); lang = langs[0].code; applyDir(langs[0]); }
      loadFailed = false; langBox();
    }
    catch (e) {   // first open with no internet: say so calmly and try again by itself
      loadFailed = true; $('jName').textContent = 'Getting ready'; $('jWho').textContent = ''; $('jLine').textContent = 'I need the internet one time to get ready. I will try again.';
      $('jRow').hidden = true; $('jSayBox').hidden = true; setTimeout(load, 4000); return;
    }
    idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0)));
    $('jDots').innerHTML = sections.map(() => '<i></i>').join('');
    render(false);
    if (pendingAuto) { pendingAuto = false; if (church() && onJourney()) { if (linked()) follow(); else if (!TEST_NO_MIC) startListening(); } }
  }

  function render(animate) {
    const g = $('jGuide'), J = $('journey'), mode = window.AgiosGuide.get().mode;
    if (waiting) {                                       // listening, place not found yet: never guess
      const who = mode === 'both' ? ['kiro', 'demi'] : [mode === 'demi' ? 'demi' : 'kiro'];
      g.innerHTML = who.map(w => window.AgiosGuide.draw(w, 'hear')).join('');
      g.classList.remove('still'); g.classList.toggle('duo', who.length === 2); J.classList.add('waiting');
      $('jName').textContent = trying.phase === 'servant' ? 'Waiting for the Liturgy' : 'Listening for the Liturgy';
      $('jWho').textContent = who.length === 2 ? 'Kiro and Demi' : who[0] === 'kiro' ? 'Kiro' : 'Demi';
      tryText();
      $('jRow').hidden = true; $('jSayBox').hidden = true; $('jDyk').hidden = true; $('jDykCard').hidden = true;
      [...$('jDots').children].forEach(d => d.className = '');
      $('jPrevStop').hidden = $('jNextStop').hidden = true; if (window.AgiosFilm) AgiosFilm.stop(); $('jScene').innerHTML = ''; J.classList.remove('quiet', 'film');
      J.setAttribute('aria-label', 'Listening for the Liturgy'); nav();
      return;
    }
    J.classList.remove('waiting'); g.classList.remove('duo'); $('jTry').hidden = true;
    const s = sections[idx]; if (!s) return;
    $('jRow').hidden = false;
    const kiroTurn = mode === 'kiro' ? true : mode === 'demi' ? false : idx % 2 === 0;   // both: take turns, one comment per stop
    g.innerHTML = window.AgiosGuide.draw(kiroTurn ? 'kiro' : 'demi', s.pose);
    g.classList.toggle('roll', !!window.AgiosGuide.get()[kiroTurn ? 'kiro' : 'demi'].wheelchair);   // a wheelchair rolls in smoothly, it does not bob like walking
    g.classList.toggle('still', !!s.keep_still);
    // the same small picture as on the map, beside the stop name
    $('jName').innerHTML = (ICON[s.id] ? '<span class="j-ico" aria-hidden="true"><svg viewBox="0 0 24 24">' + ICON[s.id] + '</svg></span>' : '') + '<span>' + s.path_stop.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>';
    scene(s);
    $('jWho').textContent = kiroTurn ? 'Kiro' : 'Demi';
    $('jLine').textContent = kiroTurn ? s.kiro_line : s.demi_line;
    $('jLook').textContent = s.look_up;
    $('jTurnLabel').textContent = s.think_about ? 'Think about' : 'Your turn';
    $('jTurn').textContent = s.think_about || s.your_turn;
    // Did you know? A small true fact from the Diocese's own lessons. Opens only when the child taps it.
    $('jDyk').hidden = !s.did_you_know; $('jDykCard').hidden = true;
    const say = s.say_it_with_me;
    $('jSayBox').hidden = !say;
    if (say) { $('jSay').textContent = say.text; $('jSound').textContent = say.sound ? 'Say: ' + say.sound + (say.meaning ? '  (' + say.meaning + ')' : '') : ''; $('jSound').hidden = !say.sound; }
    [...$('jDots').children].forEach((d, i) => d.className = i < idx ? 'done' : i === idx ? 'now' : '');
    $('jPrevStop').hidden = idx === 0; $('jNextStop').hidden = idx === sections.length - 1;
    nav();
    $('journey').setAttribute('aria-label', 'Stop ' + (idx + 1) + ' of ' + sections.length + ': ' + s.path_stop);
    sessionStorage.setItem('agiosStop', idx);
  }

  // The listening screen always says what it is doing, so nobody wonders if it is stuck.
  // Only the words change here (the guides are not redrawn), so nothing flickers.
  function tryText() {
    if (!waiting) return;
    const two = window.AgiosGuide.get().mode === 'both', I = two ? 'We' : 'I', am = two ? 'We are' : 'I am';
    const long = trying.since && (Date.now() - trying.since) > 40000;
    let line, small;
    if (trying.phase === 'servant') { line = am + ' waiting for the Liturgy to start.'; small = 'Linked to your church.'; }
    else if (needTap) { line = 'Tap the screen one time so ' + I.toLowerCase() + ' can start listening.'; small = ''; }
    else if (trying.phase === 'ready') { line = am + ' getting ready to listen.'; small = trying.pct ? 'Getting ready: <b>' + trying.pct + '</b>' : 'Getting ready...'; }
    else if (trying.phase === 'quiet') { line = 'It is quiet. ' + am + ' waiting for the prayers.'; small = 'Listening. It is quiet right now.'; }
    else if (trying.phase === 'heard') {
      line = long ? I + ' can hear, but ' + I.toLowerCase() + ' do not know these words yet. ' + am + ' still trying.' : am + ' listening to find where we are in the Liturgy.';
      small = 'Still trying. ' + I + ' heard: <b>' + trying.heard.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</b>';
    } else { line = am + ' listening to find where we are in the Liturgy.'; small = 'Listening...'; }
    if ($('jLine').textContent !== line) $('jLine').textContent = line;
    $('jTry').hidden = !small; if (small && $('jTry').innerHTML !== small) $('jTry').innerHTML = small;
  }

  // The arrows are for the child only when this device is NOT listening (practice at home, or the hearing could not start).
  // While it listens, the child cannot move the journey by hand; the grown-up area (PIN) can.
  function nav() {
    const J = $('journey'), last = sections.length - 1, hand = !busyListening() && !waiting;
    J.classList.toggle('hand', hand);
    $('jBack').disabled = idx === 0; $('jNext').disabled = idx === last;
    $('jFinish').hidden = waiting || idx !== last;
    $('jNav').hidden = !hand && $('jFinish').hidden;
    if ($('sWhere')) $('sWhere').textContent = waiting ? (trying.phase === 'servant' ? 'Waiting for the servant' : 'Listening, place not found yet') : sections[idx] ? 'Stop ' + (idx + 1) + ' of ' + sections.length + ': ' + sections[idx].path_stop : '';
  }

  // English cues always; Arabic cues too when this device listens for English and Arabic.
  function withArabic(c) {
    if (window.AgiosListen.hear() === 'en' || !c.cues_ar) return c.cues;
    const all = {}; for (const k of Object.keys(c.cues)) all[k] = c.cues[k].concat(c.cues_ar[k] || []); return all;
  }
  function hearBox() {
    const h = window.AgiosListen.hear();
    [...$('sHearBtns').children].forEach(b => b.setAttribute('aria-pressed', String(b.dataset.hear === h)));
  }
  // ---------- Path map: the whole journey as one road with every stop on it ----------
  let geo = null, mapTok = 0, mapL = 0;
  const REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // One small line picture per stop, so a child can find a stop without reading. Objects only: no people, no holy figures.
  const ICON = {
    offering: '<circle cx="12" cy="12" r="8"/><path d="M12 8v8M8 12h8"/>',
    thanksgiving: '<path d="M12 4c-3 4-5 8-5 12l5 4 5-4c0-4-2-8-5-12z"/><path d="M12 4v16"/>',
    pauline: '<rect x="5" y="4.5" width="14" height="15" rx="2"/><path d="M8.5 9h7M8.5 12h7M8.5 15h4"/>',
    catholic: '<rect x="4" y="6.5" width="16" height="11" rx="2"/><path d="M4.5 8l7.5 5.5L19.5 8"/>',
    acts: '<path d="M4 15h16l-2.5 4h-11z"/><path d="M12 15V4l6 8h-6"/>',
    synaxarion: '<path d="M6 4h11a1 1 0 0 1 1 1v15H7.5A1.500 1.500 0 0 1 6 18.500z"/><path d="M12 8l1 2.100 2.300.300-1.700 1.600.400 2.300-2-1.100-2 1.100.400-2.300-1.700-1.600 2.300-.300z"/>',
    trisagion: '<path d="M5.500 9v7M3 11.500h5M12 6v9M9 9h6M18.500 9v7M16 11.500h5"/>',
    gospel: '<path d="M12 7c-2-1.600-5-2-8-1.500v12c3-.500 6-.100 8 1.500 2-1.600 5-2 8-1.500v-12c-3-.500-6-.100-8 1.500z"/><path d="M12 7v12M16 9.500v4M14.300 11h3.400"/>',
    sermon: '<path d="M5 6h14a1.500 1.500 0 0 1 1.500 1.500v7A1.500 1.500 0 0 1 19 16h-7l-4 3.500V16H5a1.500 1.500 0 0 1-1.500-1.500v-7A1.500 1.500 0 0 1 5 6z"/>',
    litanies: '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c-3 2.500-3 13.500 0 16M12 4c3 2.500 3 13.500 0 16"/>',
    creed: '<path d="M12 3.500l7 2.500v5.500c0 4-3 7-7 9-4-2-7-5-7-9V6z"/><path d="M12 8v7M9.200 10.500h5.600"/>',
    reconciliation: '<path d="M5 19c4-2 9-7 13-14"/><path d="M9 15.500c-2.500-.500-3.500-2-3.500-4 2 .200 3.500 1.500 3.500 4zM12.500 12c-2.300-.800-3-2.400-2.600-4.400 1.900.600 3 2.200 2.600 4.400zM11 15c.600 2.300 2.200 3.200 4.200 3-.400-1.900-1.900-3.200-4.200-3zM14.500 11c1 2.100 2.700 2.700 4.600 2.200-.700-1.800-2.400-2.800-4.600-2.200z"/>',
    anaphora: '<path d="M12 21s-6-3.800-6-7.800a3.400 3.400 0 0 1 6-2 3.400 3.400 0 0 1 6 2c0 4-6 7.800-6 7.800z"/><path d="M12 8V2.500M9.500 5L12 2.500 14.500 5"/>',
    institution: '<circle cx="7.500" cy="14" r="4.500"/><path d="M7.500 12v4M5.500 14h4M14 7h6.500c0 3.500-1.300 5.500-3.250 5.500S14 10.500 14 7zM17.250 12.500V18M15 18.500h4.500"/>',
    epiclesis: '<path d="M12 3v9M9 9.500l3 3 3-3M5 4l3 6M19 4l-3 6M6 19c2-2 10-2 12 0"/>',
    commemoration: '<rect x="9.500" y="10" width="5" height="10" rx="1"/><path d="M12 10V8M12 3c-2 2.200-2 3.800 0 5 2-1.200 2-2.800 0-5z"/>',
    fraction: '<path d="M10.500 5a7 7 0 0 0 0 14l-1.500-3.500 1.500-2.200-1.500-3 1.500-2.300z"/><path d="M13.500 5a7 7 0 0 1 0 14l1.200-3.200-1.200-2.300 1.200-3z"/>',
    confession: '<path d="M12 3.500v17M6.500 9h11"/>',
    communion: '<path d="M6.500 4h11c0 5-2.200 8-5.500 8s-5.500-3-5.500-8zM12 12v6.500M8.500 20h7"/>',
    dismissal: '<path d="M5 20V5a1 1 0 0 1 1-1h7.500v16M3.500 20h12M14 12h7M18.500 9.500L21 12l-2.500 2.500"/>'
  };
  // A bigger moving picture of the same object beside the guide. Objects only: no people, no holy figures.
  // Calm in church (slow, small moves); a little more playful when practicing at home.
  // Holy moments (keep_still): no motion and no sparkles, only a soft steady glow.
  const MOTION = { offering: 'bob', thanksgiving: 'flick', pauline: 'page', catholic: 'bob', acts: 'sail', synaxarion: 'page', trisagion: 'glow3',
    gospel: 'glow', sermon: 'talk', litanies: 'turn', creed: 'shine', reconciliation: 'sway', anaphora: 'lift', institution: 'glow', epiclesis: 'glow',
    commemoration: 'flick', fraction: 'split', confession: 'glow', communion: 'glow', dismissal: 'exit' };
  const EXTRA = {
    acts: '<path class="sx-wave" d="M1 21.5c2-1.200 3.500-1.200 5.500 0s3.500 1.200 5.500 0 3.500-1.200 5.500 0 3.500 1.200 5.500 0"/>',
    sermon: '<g class="sx-dots"><circle cx="8.500" cy="11" r="1"/><circle cx="12" cy="11" r="1"/><circle cx="15.500" cy="11" r="1"/></g>',
    thanksgiving: '<g class="sx-smoke"><path d="M9 3c-1-1 1-2 0-3"/><path d="M15 3c1-1-1-2 0-3"/></g>'
  };
  const SPARK = '<g class="sx-spark"><path d="M3 4l.7 1.600L5.300 6.300 3.700 7 3 8.600 2.300 7 .7 6.300 2.300 5.600z"/><path d="M21 2.500l.6 1.300 1.300.6-1.300.6-.6 1.300-.6-1.300-1.300-.6 1.300-.6z"/><path d="M20.500 17l.5 1.100 1.100.5-1.100.5-.5 1.100-.5-1.100-1.100-.5 1.100-.5z"/><path d="M2.500 17.500l.5 1 1 .5-1 .5-.5 1-.5-1-1-.5 1-.5z"/></g>';
  function scene(s) {
    const J = $('journey'), box = $('jScene'), still = !!s.keep_still, m = MOTION[s.id] || 'bob';
    J.classList.toggle('quiet', still); J.classList.toggle('home', !church());
    // The film: a real picture of what is happening at this stop, with a moving camera. The guide becomes a small
    // narrator in the corner. If the film cannot load (no picture kept yet), the small gold picture below is used.
    const film = !!(window.AgiosFilm && AgiosFilm.has(s.id));
    J.classList.toggle('film', film);
    if (film) { AgiosFilm.play(box, s.id, { still: still }); return; }
    if (!ICON[s.id]) { box.innerHTML = ''; return; }
    let art = ICON[s.id];
    if (m === 'split') { const parts = art.split('/>').filter(Boolean); art = '<g class="sx-l">' + parts[0] + '/></g><g class="sx-r">' + parts.slice(1).join('/>') + '/></g>'; }
    box.innerHTML = '<svg viewBox="-2 -2 28 28"><circle class="sx-halo" cx="12" cy="12" r="12.6"/>' + (still ? '' : (EXTRA[s.id] || '') + SPARK) +
      '<g class="sx-art sx-' + (still ? 'still' : m) + '">' + art + '</g></svg>';
  }
  function twoLines(name) {
    if (name.length <= 11 || name.indexOf(' ') < 0) return [name];
    const w = name.split(' '); let best = 1, gap = 1e9;
    for (let k = 1; k < w.length; k++) { const g = Math.abs(w.slice(0, k).join(' ').length - w.slice(k).join(' ').length); if (g < gap) { gap = g; best = k; } }
    return [w.slice(0, best).join(' '), w.slice(best).join(' ')];
  }
  function buildMap() {
    const land = innerWidth > innerHeight, cols = land ? 7 : 4, rows = Math.ceil(sections.length / cols);
    const cw = land ? 106 : 98, rh = land ? 128 : 132, mx = 54, my = 74;
    const W = mx * 2 + cw * (cols - 1), H = my + rh * (rows - 1) + 66;
    const pts = sections.map((s, i) => { const r = Math.floor(i / cols), c = i % cols; return [mx + cw * (r % 2 ? cols - 1 - c : c), my + rh * r]; });
    const all = [[pts[0][0] - 36, pts[0][1]]].concat(pts), len = [0];
    for (let i = 1; i < all.length; i++) len.push(len[i - 1] + Math.hypot(all[i][0] - all[i - 1][0], all[i][1] - all[i - 1][1]));
    const d = 'M' + all.map(p => p.join(' ')).join('L'), total = len[len.length - 1];
    let h = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Journey map">' +
      '<path d="' + d + '" class="m-base"/><path d="' + d + '" class="m-done" id="mDone" stroke-dasharray="0 ' + total + '"/><path d="' + d + '" class="m-dash"/>';
    sections.forEach((s, i) => {
      const t = twoLines(s.path_stop), up = i % cols === cols - 1 && i < sections.length - 1, right = Math.floor(i / cols) % 2 === 0;   // at a turn the road goes down, so the name sits above the road, beside the stop
      h += '<g class="m-stop" data-i="' + i + '" transform="translate(' + pts[i][0] + ' ' + pts[i][1] + ')" role="button" aria-label="Stop ' + (i + 1) + ': ' + s.path_stop + '">' +
        '<circle r="30" class="m-hit"/><circle r="19" class="m-dot"/>' +
        (ICON[s.id] ? '<g class="m-ico" transform="translate(-11.4 -11.4) scale(0.95)">' + ICON[s.id] + '</g>' : '') +
        '<circle cx="-16" cy="-16" r="8.500" class="m-badge"/><text class="m-num" x="-16" y="-12.200">' + (i + 1) + '</text>' +
        t.map((line, k) => '<text class="m-name"' + (up ? ' x="' + (right ? -29 : 29) + '" style="text-anchor:' + (right ? 'end' : 'start') + '"' : '') + ' y="' + (up ? -29 - (t.length - 1 - k) * 13.5 : 38 + k * 13.5) + '">' + line.replace(/&/g, '&amp;') + '</text>').join('') + '</g>';
    });
    h += '<g id="mMark"><circle r="23" class="m-ring"/><g id="mWho"></g></g></svg>';
    $('mRoad').innerHTML = h;
    geo = { len, total, land, W, H, pts, base: $('mRoad').querySelector('.m-base'), svg: $('mRoad').querySelector('svg') };
    $('mRoad').querySelectorAll('.m-stop').forEach(g => g.addEventListener('click', () => { if ($('jMap').classList.contains('jump')) { closeMap(); manual(+g.dataset.i); } }));
  }
  function mapWho(i) {
    const mode = window.AgiosGuide.get().mode, who = mode === 'kiro' ? 'kiro' : mode === 'demi' ? 'demi' : (i < 0 || i % 2 === 0) ? 'kiro' : 'demi';
    $('mWho').innerHTML = window.AgiosGuide.draw(who, 'listen').replace('<svg class="guide"', '<svg x="-21" y="-66" width="42" height="63" class="guide"');
  }
  // paint the map with the marker L units along the road; "at" is the stop we are standing on (or -1)
  function mapPaint(L, at) {
    mapL = L; if (!geo) return;   // (the language just changed: the map is rebuilt the next time it opens)
    const p = geo.base.getPointAtLength(L);
    $('mMark').setAttribute('transform', 'translate(' + p.x.toFixed(1) + ' ' + p.y.toFixed(1) + ')');
    $('mDone').setAttribute('stroke-dasharray', L.toFixed(1) + ' ' + geo.total);
    $('mRoad').querySelectorAll('.m-stop').forEach((g, i) => { g.setAttribute('class', 'm-stop' + (i === at ? ' now' : geo.len[i + 1] <= L + 0.5 ? ' done' : '')); });
  }
  function openMap(allowJump) {
    const M = $('jMap'); mapTok++; if (allowJump !== true && allowJump !== false) allowJump = M.classList.contains('jump') && !M.hidden;   // (a resize keeps what it was)
    if (!geo || geo.land !== (innerWidth > innerHeight)) buildMap();
    M.className = 'j-map open' + (allowJump || !busyListening() ? ' jump' : ''); M.hidden = false;
    $('mTitle').textContent = 'Our journey'; mapWho(waiting ? -1 : idx); cam(0, 0, geo.W, geo.H); M.style.opacity = '';
    mapPaint(waiting ? 0 : geo.len[idx + 1], waiting ? -1 : idx);
  }
  function closeMap() { mapTok++; const M = $('jMap'); M.hidden = true; M.className = 'j-map'; M.style.opacity = ''; }
  function cam(x, y, w, h) { if (geo && geo.svg) geo.svg.setAttribute('viewBox', x.toFixed(1) + ' ' + y.toFixed(1) + ' ' + w.toFixed(1) + ' ' + h.toFixed(1)); }
  // The whole map first, the guide walks along the road to the new stop, then the camera zooms into that stop
  // and the stop opens out of it. "intro" (opening the journey): the map stays a moment longer before the walk.
  const ease = k => k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
  function travel(from, to, after, intro) {
    const M = $('jMap'), tok = ++mapTok, wasShown = !M.hidden && M.classList.contains('auto');
    if (!geo || geo.land !== (innerWidth > innerHeight)) buildMap();
    const L0 = wasShown ? mapL : geo.len[from + 1], L1 = geo.len[to + 1], steps = Math.abs(to - from);
    const calm = church(), dur = Math.max(650, Math.min(1500, 430 + steps * 110)) * (calm ? 1.15 : 1), hold = intro ? 700 : 250, zoom = calm ? 1000 : 850;
    M.className = 'j-map auto'; M.style.opacity = ''; M.hidden = false; cam(0, 0, geo.W, geo.H);
    $('mTitle').textContent = intro ? 'Our journey' : sections[to].path_stop; mapWho(to); mapPaint(L0, -1);
    const t0 = performance.now() + hold;
    (function walk(now) {
      if (tok !== mapTok) return;
      const k = Math.min(1, Math.max(0, (now - t0) / dur));
      mapPaint(L0 + (L1 - L0) * ease(k), k === 1 ? to : -1);
      if (k < 1) return requestAnimationFrame(walk);
      M.classList.add('arrived'); $('mTitle').textContent = sections[to].path_stop;
      const [px, py] = geo.pts[to], zw = geo.W / (geo.land ? 4.2 : 3.2), zh = zw * geo.H / geo.W, z0 = performance.now() + 250;
      (function dive(n) {
        if (tok !== mapTok) return;
        const q = Math.min(1, Math.max(0, (n - z0) / zoom)), e = ease(q);
        const w = geo.W + (zw - geo.W) * e, h = geo.H + (zh - geo.H) * e;
        cam((px - w / 2) * e, (py - h / 2 + h * 0.08) * e, w, h);   // the stop comes to the middle as the camera closes in
        M.style.opacity = q < 0.55 ? '' : String(1 - (q - 0.55) / 0.45);
        if (q === 0.55 || (q > 0.55 && !M.dataset.landed)) { M.dataset.landed = '1'; after(); }   // the stop starts opening while the map is still fading
        if (q < 1) return requestAnimationFrame(dive);
        delete M.dataset.landed; M.hidden = true; M.className = 'j-map'; M.style.opacity = ''; cam(0, 0, geo.W, geo.H);
      })(performance.now());
    })(performance.now());
  }
  // Opening the journey: start on the whole map, walk to the stop, zoom in.
  function intro() {
    if (REDUCED || !sections.length || waiting || !onJourney()) return;
    const J = $('journey'); J.classList.remove(...MOVE);
    travel(-1, idx, () => { void J.offsetWidth; J.classList.add('mv', 'fwd', 'far', 'zoomin'); }, true);
  }
  addEventListener('hashchange', () => { if (location.hash === '#journey') setTimeout(intro, 60); });
  // Going to a stop. The map shows the walk along the road, then the stop opens with a short, calm entrance.
  // "heard" adds a soft gold ring: the app heard this part.
  const MOVE = ['mv', 'fwd', 'back', 'far', 'heard', 'zoomin'];
  function setStop(i, why, heard) {
    if (!sections.length) return;
    i = Math.max(0, Math.min(sections.length - 1, i)); if (i === idx && !waiting) return;
    const from = waiting ? -1 : idx, J = $('journey'), far = from < 0 || Math.abs(i - from) > 1;
    [...$('jDots').children].forEach((d, k) => { d.style.transitionDelay = '0ms'; });
    idx = i; waiting = false; render(false);
    const enter = () => { J.classList.remove(...MOVE); void J.offsetWidth;
      J.classList.add('mv', 'zoomin', i < from ? 'back' : 'fwd'); if (far) J.classList.add('far'); if (heard) J.classList.add('heard'); };
    J.classList.remove(...MOVE);
    if (REDUCED) { closeMap(); enter(); } else travel(from, i, enter);
    if (heard && navigator.vibrate) { try { navigator.vibrate(15); } catch (e) {} }   // one soft tap on a section change (phones that allow it; iPhones do not)
    if (why) note(why);
  }
  function level(v) { const x = Math.min(1, v * 14); lvl += (x - lvl) * (x > lvl ? 0.6 : 0.2); $('journey').style.setProperty('--lvl', lvl.toFixed(2)); }
  function note(t) { $('jNote').textContent = t; }

  // Test report: everything it heard and decided, so Mina can send it after a test. Kept only until the page closes.
  const report = [];
  const clock = () => new Date().toTimeString().slice(0, 8);
  function logLine(t) { report.push(clock() + '  ' + t); if (report.length > 3000) report.shift(); }
  function reportText() {
    const build = (document.querySelector('meta[name=build]') || {}).content;
    return ['AGIOS TEST REPORT', 'Version: ' + build, 'Date: ' + new Date().toString(), 'Device: ' + navigator.userAgent,
      'Screen: ' + innerWidth + ' x ' + innerHeight, 'Lines: ' + report.length, 'Problems: ' + ((window.AgiosOops || []).join(' | ') || 'none'), ''].concat(report).join('\n');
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
    idx = 0; waiting = false; render(false); let k = 0; $('jDemo').textContent = 'Stop pretend';
    demoTimer = setInterval(() => {
      const l = lines.lines[k++]; if (!l) { clearInterval(demoTimer); demoTimer = null; $('jDemo').textContent = 'Pretend'; note('Pretend liturgy finished.'); return; }
      const r = tracker.feed(l.text, l.t);
      note('Pretend hearing: "' + l.text + '"' + (r.moved ? '' : '  (staying)'));
      if (r.moved) setStop(r.index);
    }, 2600);
  }

  // Listening: starts by itself when the journey opens. This device hears the
  // liturgy, finds the part, goes straight to it, and keeps following from there.
  // keep = true: start again quietly and stay on the stop we are on (used after the hearing stopped by itself).
  async function startListening(keep) {
    const L = window.AgiosListen;
    if (L.on || starting || !sections.length) return;
    keep = keep === true && !waiting;
    starting = true; quietStart = keep; const tok = ++listenTok;
    if (demoTimer) demo();
    try {
      const cues = await fetch('../listener/cues.json').then(r => r.json());
      tracker = window.AgiosTracker.create({ order: sections.map(s => s.id), cues: withArabic(cues), config: { locate: true, farSkip: true, skipThreshold: 0.85, notForLocating: cues.not_for_locating || [] } });
      if (!keep) { waiting = true; needTap = false; trying = { phase: 'ready', pct: '', heard: '', pieces: 0, since: 0 }; $('journey').classList.add('mic'); }
      render(false); $('jListen').textContent = 'Stop listening';
      await L.start({
        status: t => { note(t); if (!/%$/.test(t)) logLine('STATUS  ' + t); needTap = /^Tap the screen/.test(t);
          const m = /(\d+)%$/.exec(t); if (m) { trying.phase = 'ready'; trying.pct = m[1] + '%'; } else if (/^Listening/.test(t)) { trying.phase = 'listen'; if (!trying.since) trying.since = Date.now(); }
          tryText(); },
        quiet: () => { note('Listening... (quiet right now)'); quietCount++; if (trying.phase !== 'heard' || quietCount > 3) trying.phase = 'quiet'; if (!trying.since) trying.since = Date.now(); tryText(); },
        text: (text, t, ms) => {
          if (tok !== listenTok) return;
          if (quietCount) { logLine('(quiet for ' + quietCount + ' pieces)'); quietCount = 0; }
          const r = tracker.feed(text, t);
          const clean = String(text).replace(/\[[^\]]*\]|\([^)]*\)/g, '').trim();   // drop markers like [BLANK_AUDIO]
          if (clean) { trying.phase = 'heard'; trying.heard = clean.length > 70 ? clean.slice(0, 68) + '...' : clean; trying.pieces++; } if (!trying.since) trying.since = Date.now();
          tryText();
          logLine('HEARD   "' + text + '"  [' + (ms / 1000).toFixed(1) + ' s]');
          logLine(r.moved ? '  MOVED to ' + r.section + ' (sure ' + r.confidence + ')' : '  stayed at ' + (r.section || 'waiting') + ': ' + r.reason);
          note('Heard: "' + text + '"' + (r.moved ? '' : '  (staying)') + '  [' + (ms / 1000).toFixed(1) + ' s]');
          if (r.moved) { setStop(r.index, null, true); share(); }
        },
        level,
        lost: why => { logLine('PROBLEM hearing stopped: ' + why + '. Starting again.'); if (tok !== listenTok) return; const wasWaiting = waiting; L.stop(); starting = false; quietStart = false; $('journey').classList.remove('mic'); nav(); restart(wasWaiting); }
      });
      if (tok !== listenTok || !onJourney()) { L.stop(); starting = false; quietStart = false; return; }   // the child left the journey while it was getting ready
      starting = false; quietStart = false; $('journey').classList.add('mic'); logLine('STATUS  sound pickup: ' + L.tap + ' way');
      if (keep && tracker) tracker.jump(idx);   // we already know our place: keep it
      nav();
    } catch (e) {
      if (tok !== listenTok) { starting = false; quietStart = false; return; }
      L.stop(); starting = false; quietStart = false; waiting = false; needTap = false; render(false); $('jListen').textContent = 'Start listening'; $('journey').classList.remove('mic');
      note('Could not listen: ' + (e.message || e) + '. The arrows are on, so the child can follow by hand. It will try again by itself.'); logLine('PROBLEM could not listen: ' + (e.message || e));
      // try again quietly in a little while (for example when the internet comes back), keeping the child's place
      const refused = /microphone|Permission|NotAllowed|denied/i.test(String(e && (e.name + ' ' + e.message)));
      clearTimeout(retryTimer); if (!refused && ++restarts <= 12) retryTimer = setTimeout(() => { if (onJourney() && church() && !window.AgiosListen.on && !starting) startListening(true); }, RETRY_MS);
    }
  }
  // The hearing stopped by itself (phone was locked, another app took the microphone). Start again and keep our place.
  // At most 12 automatic tries per visit to the journey, so a device that keeps failing settles on the arrows instead of flickering.
  let restarts = 0, retryTimer = null; const RETRY_MS = 45000;
  function restart(wasWaiting) {
    if (!onJourney() || ++restarts > 12) { $('jListen').textContent = 'Start listening'; waiting = false; render(false); return; }
    setTimeout(() => { if (onJourney() && !window.AgiosListen.on && !starting) startListening(!wasWaiting); }, 800);
  }
  function stopListening() {
    listenTok++; starting = false; quietStart = false;
    if (window.AgiosListen.on) window.AgiosListen.stop();
    if (demoTimer) demo();
    $('jListen').textContent = 'Start listening'; $('journey').classList.remove('mic');
    if (waiting) { waiting = false; needTap = false; }
    if (sections.length && onJourney()) render(false);
    clearTimeout(retryTimer); note(baseNote);
  }
  function manual(i) { if (!sections.length) return; setStop(i); logLine('BY HAND to ' + sections[idx].id); if (tracker && window.AgiosListen.on) tracker.jump(idx); share(); }

  // ---------- Church link: a servant's taps move every device in the church ----------
  const FRESH = 6 * 60 * 60 * 1000;   // a stop sent more than 6 hours ago is from an earlier Liturgy: ignore it
  function share() { if (linkOn && R.leading()) { R.send(idx); linkText(); } }
  function follow(keep) {
    if (linkOn || !linked()) return; linkOn = true; lastN = null;
    const lead = R.leading();
    if (!lead && keep !== true) { waiting = true; needTap = false; trying = { phase: 'servant', pct: '', heard: '', pieces: 0, since: 0 }; }
    $('journey').classList.add('link'); render(false); logLine('LINK    church ' + R.code() + (lead ? ' (servant device)' : ''));
    R.connect({
      up: () => { clearTimeout(linkDownT); linkDownT = null; lastN = null; following = !R.leading(); nav(); linkText(); logLine('LINK    connected'); },
      state: m => {
        const first = lastN === null, isNew = first || m.n > lastN; lastN = m.n; if (!isNew) return;
        if (m.lang && m.lang !== churchLang) setLang(m.lang, 'church');
        const fresh = Math.abs(Date.now() - m.at) < FRESH;
        if (m.ended) { if (!first && !R.leading() && onJourney()) { logLine('LINK    servant ended the Liturgy'); location.hash = 'end'; } return; }
        if (m.live && fresh && m.stop >= 0 && m.stop < sections.length && (waiting || m.stop !== idx)) { logLine('LINK    servant moved to ' + sections[m.stop].id); setStop(m.stop); if (tracker && window.AgiosListen.on) tracker.jump(idx); }
        linkText();
      },
      // Link lost: wait a little (it often comes right back), then give the child the arrows. It keeps trying by itself.
      down: () => { linkText(); if (!linkDownT) linkDownT = setTimeout(arrows, 12000); },   // (every failed try calls this: do not restart the wait)
      auth: m => { linkText(m.ok ? '' : m.why === 'wait' ? 'Too many wrong servant codes. Wait 5 minutes.' : 'The servant code is not right any more. This device now only follows.'); following = !R.leading(); nav(); },
      ack: () => linkText()
    });
    clearTimeout(linkDownT); linkDownT = setTimeout(arrows, 12000);   // also when the link never opens at all
  }
  function arrows() { linkDownT = null; if (!linkOn || R.up) return; following = false; if (waiting) { waiting = false; render(false); } nav(); logLine('LINK    not connected, arrows on, trying again'); }
  function unfollow() { if (!linkOn) return; linkOn = false; following = false; clearTimeout(linkDownT); linkDownT = null; R.disconnect(); $('journey').classList.remove('link'); if (waiting && trying.phase === 'servant') waiting = false; }
  function leave() { stopListening(); unfollow(); }
  // The church link box in the grown-up area
  function linkText(extra) {
    if (!R || !R.enabled() || !$('sLink')) return;
    $('sLink').hidden = false; const c = R.code(); $('lkOff').hidden = !!c; $('lkOn').hidden = !c; $('lkSend').hidden = $('lkCopy').hidden = $('lkQR').hidden = !R.leading();
    $('lkStatus').textContent = extra || (!c ? 'Off. One servant can move every device in the church.' :
      'Church code: ' + c + '. ' + (R.leading() ? 'This device leads. ' : 'This device follows the servant. ') + (!linkOn ? '' : R.up ? (R.leading() && R.devices ? R.devices + (R.devices === 1 ? ' device connected.' : ' devices connected.') : 'Connected.') : 'Not connected right now. Trying again.'));
    if (window.AgiosChurchLine) window.AgiosChurchLine();
  }
  function linkForm(kind) {
    const F = $('lkForm'); F.hidden = !kind; F.dataset.kind = kind || ''; $('lkOff').hidden = !!kind || !!R.code(); $('lkMsg').textContent = kind === 'create' ? 'Choose a servant code. Only servants should know it.' : kind === 'join' ? 'For a child\'s device, leave the servant code empty.' : '';
    $('lkCodeRow').hidden = kind !== 'join'; $('lkCode').value = ''; $('lkPass').value = ''; if (kind) (kind === 'join' ? $('lkCode') : $('lkPass')).focus();
  }
  async function linkSubmit(e) {
    e.preventDefault(); const kind = $('lkForm').dataset.kind, pass = $('lkPass').value.trim();
    $('lkOk').disabled = true; $('lkMsg').textContent = 'One moment...';
    try {
      if (kind === 'create') await R.create(pass); else await R.join($('lkCode').value, pass);
      linkForm(''); unfollow(); if (church() && onJourney()) { stopListening(); follow(true); } linkText();
    } catch (err) { $('lkMsg').textContent = /fetch|network|load/i.test(String(err.message)) ? 'The church link cannot be reached right now.' : err.message; }
    $('lkOk').disabled = false;
  }

  // keep = true: we came back from Settings, so stay on the stop we were on.
  function refresh(autoListen, keep) {
    if (!sections.length) { pendingAuto = !!autoListen; return; }
    idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0))); restarts = 0; render(false);
    if (autoListen && church()) { if (linked()) follow(keep === true); else if (!TEST_NO_MIC) startListening(keep === true); }
  }
  // For screenshots and tests only: show the listening look without a microphone.
  function preview(on, t) { waiting = !!on; if (t) trying = Object.assign({ phase: 'listen', pct: '', heard: '', pieces: 0, since: 0 }, t); $('journey').classList.toggle('mic', !!on); render(false); if (on) level(0.05); }
  // Voice off: hide the listening button and the "Listen for" setting. The servant uses Back and Next.
  const VOICE = window.AGIOS_VOICE === true || /[?&]voice=1/.test(location.search);
  if (!VOICE) { const b = $('jListen'); if (b) { b.hidden = true; b.parentNode.style.gridTemplateColumns = '1fr 1fr'; } if ($('sHear')) $('sHear').hidden = true; }
  // Keep the screen on while the journey is open in church (one iPad shown on the TV for the whole Liturgy).
  let awake = null;
  async function stayAwake() {
    if (!onJourney() || !church() || document.visibilityState !== 'visible' || awake) return;
    try { if (navigator.wakeLock) { awake = await navigator.wakeLock.request('screen'); awake.addEventListener('release', () => { awake = null; }); } } catch (e) { /* this device may sleep: set Auto-Lock to Never */ }
  }
  document.addEventListener('visibilitychange', stayAwake); window.addEventListener('hashchange', () => setTimeout(stayAwake, 300)); document.addEventListener('pointerdown', stayAwake);
  window.AgiosJourney = { load, setStop, refresh, stopListening, startListening, leave, follow, setLang, get lang() { return lang; }, get langs() { return langs; }, get following() { return following; }, preview, openMap, closeMap, manual, get sections() { return sections; }, get idx() { return idx; }, get waiting() { return waiting; } };
  document.addEventListener('DOMContentLoaded', () => {
    const step = d => manual(waiting ? 0 : idx + d);
    $('jBack').addEventListener('click', () => { if (!busyListening()) step(-1); });
    $('jNext').addEventListener('click', () => { if (!busyListening()) step(1); });
    $('jFinish').addEventListener('click', () => { location.hash = 'end'; });
    // grown-up area (behind the PIN)
    $('sBack').addEventListener('click', () => step(-1)); $('sNext').addEventListener('click', () => step(1));
    $('sJump').addEventListener('click', () => { window.AgiosGrown.close(); openMap(true); });
    $('jDyk').addEventListener('click', () => { const s = sections[idx]; if (!s || !s.did_you_know) return; $('jDykText').textContent = s.did_you_know.text; $('jDykCard').hidden = false; $('jDykOk').focus(); logLine('DID YOU KNOW opened at ' + s.id); });
    const dykClose = () => { $('jDykCard').hidden = true; $('jDyk').focus(); };
    $('jDykOk').addEventListener('click', dykClose); $('jDykCard').addEventListener('click', e => { if (e.target === $('jDykCard')) dykClose(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !$('jDykCard').hidden) dykClose(); });
    $('sFinish').addEventListener('click', () => { if (linkOn && R.leading()) R.end(); window.AgiosGrown.close(); location.hash = 'end'; });
    if (R && R.enabled()) {
      $('lkCreate').addEventListener('click', () => linkForm('create')); $('lkJoin').addEventListener('click', () => linkForm('join'));
      $('lkCancel').addEventListener('click', () => { linkForm(''); linkText(); }); $('lkForm').addEventListener('submit', linkSubmit);
      $('lkSend').addEventListener('click', () => { const ok = R.send(idx); linkText(ok ? 'Sent: stop ' + (idx + 1) + ' to everyone.' : 'Not connected right now. It will be sent as soon as the link is back.'); });
      $('lkQR').addEventListener('click', () => window.AgiosShowQR());
      $('lkCopy').addEventListener('click', async () => { try { await navigator.clipboard.writeText(R.familyLink()); linkText('Family link copied. Send it to the families.'); } catch (e) { linkText('Family link: ' + R.familyLink()); } });
      $('lkLeave').addEventListener('click', () => { unfollow(); R.leave(); linkText(); if (church() && onJourney() && !TEST_NO_MIC) startListening(true); else nav(); });
      $('jLock').addEventListener('click', () => linkText()); linkText();
    }
    $('sLangBtns').addEventListener('click', e => { const b = e.target.closest('button'); if (b) setLang(b.dataset.lang, 'device'); });
    hearBox();
    $('sHearBtns').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
      try { localStorage.setItem('agiosHear', b.dataset.hear); } catch (x) {} hearBox();
      if (window.AgiosListen.on || starting) { stopListening(); setTimeout(() => { restarts = 0; startListening(); }, 300); } });
    $('sReset').addEventListener('click', () => { window.AgiosGrown.close(); if (R && R.code()) { unfollow(); R.leave(); } try { localStorage.removeItem('agiosAsked'); } catch (e) {} window.AgiosGuide.forget(); });
    $('sGuide').addEventListener('click', () => { window.AgiosGrown.close(); window.AgiosGuide.edit(); });
    $('jDemo').addEventListener('click', demo); $('jDemo').hidden = !/[?&]test=1/.test(location.search);
    $('jReport').addEventListener('click', openReport); $('rCopy').addEventListener('click', copyReport); $('rClose').addEventListener('click', () => { $('report').hidden = true; });
    $('jMapBtn').addEventListener('click', () => openMap(false)); $('mClose').addEventListener('click', closeMap);
    addEventListener('resize', () => { if (!$('jMap').hidden && $('jMap').classList.contains('open')) openMap(); });
    $('jListen').addEventListener('click', () => { if (window.AgiosListen.on || starting) stopListening(); else { restarts = 0; window.AgiosListen.prime(); startListening(); } });
    note(baseNote); load();
  });
})();
