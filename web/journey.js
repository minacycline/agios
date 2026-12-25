/* Journey screen. Shows one liturgy stop at a time.
   It listens by itself and goes to the part it hears. Back and Next are the
   manual backup. */
(function () {
  const G = window.AgiosGuides, $ = id => document.getElementById(id);
  let sections = [], stations = [], idx = 0, tracker = null, demoTimer = null, waiting = false, starting = false, pendingAuto = false, quietCount = 0, lvl = 0;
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
  async function fetchStops(L) { const r = await fetch('../content/' + L.file); const j = await r.json(); if (!j.sections || !j.sections.length) throw new Error('empty'); j.sections.stations = j.stations || []; return j.sections; }
  function useStops(list) { sections = list; stations = list.stations || []; }
  // The bus stops (stations). A stop with no station number rides with the one before it.
  const stationOf = i => { const s = sections[i]; return s && s.station ? stations.find(x => x.n === s.station) || null : null; };
  const firstOfStation = i => i === 0 || (sections[i] && sections[i - 1] && sections[i].station !== sections[i - 1].station);
  // One bar per bus stop, cut into its small stops, with "Stop 3 of 30" beside it (Mina, 2026-12-24: easier to see where we are).
  function dotsHTML() { let h = '', n = 0; const close = () => { if (n) h = h.replace('@N', n) + '</span>'; n = 0; };
    sections.forEach((s, i) => { if (firstOfStation(i)) { close(); h += '<span class="seg" style="flex-grow:@N">'; } h += '<i></i>'; n++; }); close(); return h; }
  const dotEls = () => [...$('jDots').querySelectorAll('i')];
  function paintDots(fn) { dotEls().forEach((d, i) => { d.className = fn ? fn(i) : ''; }); }
  function applyDir(L) { const d = L.dir === 'rtl' ? 'rtl' : 'ltr'; document.querySelector('#journey .j-words').dir = d; $('jName').dir = d; $('journey').lang = L.code; }
  // from: 'device' (a grown-up chose it here; it wins and is remembered) or 'church' (the servant chose it for everyone)
  async function setLang(code, from) {
    if (from === 'church') { churchLang = code; if (ownLang() && langOf(ownLang())) return; }
    const L = langOf(code); if (!L) return;
    if (from === 'device') { try { localStorage.setItem('agiosLang', code); } catch (e) {} if (linkOn && R.leading()) R.lang(code); }
    if (code === lang && sections.length) return langBox();
    try { const next = await fetchStops(L); useStops(next); lang = L.code; applyDir(L); idx = Math.min(idx, sections.length - 1); geo = null; $('jDots').innerHTML = dotsHTML(); render(false); logLine('LANGUAGE ' + L.name + ' (' + from + ')'); }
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
      try { useStops(await fetchStops(L)); lang = L.code; applyDir(L); } catch (e) { if (L === langs[0]) throw e; useStops(await fetchStops(langs[0])); lang = langs[0].code; applyDir(langs[0]); }
      loadFailed = false; langBox();
    }
    catch (e) {   // first open with no internet: say so calmly and try again by itself
      loadFailed = true; $('jName').textContent = 'Getting ready'; $('jWho').textContent = ''; $('jLine').textContent = 'I need the internet one time to get ready. I will try again.';
      $('jRow').hidden = true; $('jSayBox').hidden = true; setTimeout(load, 4000); return;
    }
    idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0)));
    $('jDots').innerHTML = dotsHTML();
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
      paintDots(); $('jStation').textContent = ''; $('jCount').textContent = ''; stopReading();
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
    paintDots(i => i < idx ? 'done' : i === idx ? 'now' : '');
    const st = stationOf(idx); $('jStation').textContent = st ? 'Bus Stop ' + st.n + ': ' + st.name : '';
    $('jCount').textContent = 'Stop ' + (idx + 1) + ' of ' + sections.length;
    // Stand, sit, kneel or bow: a small picture so a child knows what to do without reading.
    const po = POSTURE[s.posture]; $('jPosture').hidden = !po; if (po) $('jPosture').innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + po[1] + '</svg>' + po[0];
    stopReading(); roomy();
    $('jPrevStop').hidden = idx === 0; $('jNextStop').hidden = idx === sections.length - 1;
    nav();
    $('journey').setAttribute('aria-label', (st ? 'Bus stop ' + st.n + ', ' + st.name + '. ' : '') + 'Stop ' + (idx + 1) + ' of ' + sections.length + ': ' + s.path_stop);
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
  // ---------- Read to me (practice at home): the phone's own free voice reads the stop. Nothing is recorded or sent. ----------
  const CAN_READ = 'speechSynthesis' in window && typeof window.SpeechSynthesisUtterance === 'function';
  let reading = false;
  function readText() {
    const s = sections[idx]; if (!s) return [];
    const out = [$('jLine').textContent, 'Look up. ' + s.look_up, (s.think_about ? 'Think about. ' + s.think_about : s.your_turn ? 'Your turn. ' + s.your_turn : '')];
    if (s.say_it_with_me) out.push('Say it with me. ' + s.say_it_with_me.text);
    return out.filter(Boolean);
  }
  function stopReading() { if (!reading) return; reading = false; try { speechSynthesis.cancel(); } catch (e) {} const b = $('jRead'); if (b) { b.classList.remove('on'); b.setAttribute('aria-pressed', 'false'); } }
  function readToMe() {
    if (!CAN_READ || church() || waiting) return;
    if (reading) return stopReading();
    const parts = readText(); if (!parts.length) return;
    try { speechSynthesis.cancel(); } catch (e) {}
    const vs = speechSynthesis.getVoices() || [], v = vs.find(x => /^en[-_]US/i.test(x.lang) && x.localService) || vs.find(x => /^en[-_]US/i.test(x.lang)) || vs.find(x => /^en/i.test(x.lang));
    reading = true; $('jRead').classList.add('on'); $('jRead').setAttribute('aria-pressed', 'true');
    parts.forEach((t, k) => { const u = new SpeechSynthesisUtterance(t); u.lang = v ? v.lang : 'en-US'; if (v) u.voice = v; u.rate = 0.9; u.pitch = 1.1;
      if (k === parts.length - 1) { u.onend = u.onerror = () => { if (reading) { reading = false; $('jRead').classList.remove('on'); $('jRead').setAttribute('aria-pressed', 'false'); } }; }
      speechSynthesis.speak(u); });
    logLine('READ TO ME ' + s_id());
  }
  const s_id = () => sections[idx] ? sections[idx].id : '';
  // Tall phones leave empty room above the picture: use it for bigger words. Taken back at once if the picture would shrink.
  function roomy() {
    const J = $('journey'), st = J.querySelector('.j-stage'); J.classList.remove('roomy');
    const fr = J.querySelector('.fm-frame'); if (!fr || !st || innerWidth > innerHeight) return;
    const need = fr.offsetHeight; if (st.clientHeight - need < 64) return;
    J.classList.add('roomy'); if (st.clientHeight - 10 < need || J.querySelector('.fm-frame').offsetHeight < need - 1) J.classList.remove('roomy');
  }
  function nav() {
    const J = $('journey'), last = sections.length - 1, hand = !busyListening() && !waiting;
    J.classList.toggle('hand', hand);
    $('jBack').disabled = idx === 0; $('jNext').disabled = idx === last; $('jNext').hidden = !waiting && idx === last;
    $('jRead').hidden = church() || !CAN_READ || waiting;   // Read to me: practice at home only, never in church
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
  const POSTURE = {
    stand: ['Stand', '<circle cx="12" cy="4.500" r="2.500"/><path d="M12 7.500v8M8 10.500h8M12 15.500l-3 6M12 15.500l3 6"/>'],
    sit:   ['Sit',   '<circle cx="10" cy="4.500" r="2.500"/><path d="M10 7.500v7h6v6.500M10 10.500l4 1.500M5.500 9v12.500M5.500 16.500H10"/>'],
    kneel: ['Kneel', '<circle cx="11" cy="4.500" r="2.500"/><path d="M11 7.500v7.500M11 15v5.500h7M11 10l4-2.500"/>'],
    bow:   ['Bow',   '<circle cx="16.500" cy="7" r="2.500"/><path d="M14.500 9.500l-3.500 6M11 15.500v6M13 12l3.500 2.500"/>']
  };
  const ICON = {
    why: '<path d="M12 20s-7.500-4.600-7.500-10.200a4.100 4.100 0 0 1 7.500-2.300 4.100 4.100 0 0 1 7.500 2.300C19.500 15.400 12 20 12 20z"/>',
    ready: '<path d="M3.500 7h17v3.200a1.800 1.800 0 0 0 0 3.600V17h-17v-3.200a1.800 1.800 0 0 0 0-3.600z"/><path d="M14.500 7.500v1.500M14.500 11.250v1.500M14.500 15v1.500"/>',
    vespers: '<path d="M15.500 4.500a7.500 7.500 0 1 0 4.500 12.500 6.300 6.300 0 0 1-4.500-12.500z"/>',
    matins: '<circle cx="12" cy="12" r="4"/><path d="M12 3v2.200M12 18.800V21M3 12h2.200M18.800 12H21M5.600 5.600l1.600 1.600M16.800 16.800l1.600 1.600M5.600 18.400l1.600-1.600M16.800 7.200l1.600-1.600"/>',
    hours: '<circle cx="12" cy="12" r="8.500"/><path d="M12 7v5l3.300 2.200"/>',
    offering: '<circle cx="12" cy="12" r="8"/><path d="M12 8v8M8 12h8"/>',
    procession: '<path d="M18.500 8.500A7.500 7.500 0 1 0 19.500 14"/><path d="M19 3.800v4.900h-4.900"/><circle cx="12" cy="12" r="2.500"/>',
    gift_circle: '<path d="M12 15.800s-3.600-2.200-3.600-4.600a2 2 0 0 1 3.600-1.200 2 2 0 0 1 3.600 1.200c0 2.400-3.600 4.600-3.600 4.600z"/><path d="M4.800 11.500a7.200 7.200 0 0 1 12.300-5M19.200 12.500a7.200 7.200 0 0 1-12.300 5"/><path d="M17.400 3.200v3.500h-3.500M6.600 20.800v-3.500h3.500"/>',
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
    holy: '<path d="M12 10C10 5.500 6 4 2.500 5c1 4.500 4.500 7.500 9.500 7.500S20.500 9.500 21.500 5C18 4 14 5.500 12 10z"/><path d="M12 12.500v8M9 16.500h6"/>',
    anaphora: '<path d="M12 21s-6-3.800-6-7.800a3.400 3.400 0 0 1 6-2 3.400 3.400 0 0 1 6 2c0 4-6 7.800-6 7.800z"/><path d="M12 8V2.500M9.500 5L12 2.500 14.500 5"/>',
    institution: '<circle cx="7.500" cy="14" r="4.500"/><path d="M7.500 12v4M5.500 14h4M14 7h6.500c0 3.500-1.300 5.500-3.250 5.500S14 10.500 14 7zM17.250 12.500V18M15 18.500h4.500"/>',
    epiclesis: '<path d="M12 3v9M9 9.500l3 3 3-3M5 4l3 6M19 4l-3 6M6 19c2-2 10-2 12 0"/>',
    commemoration: '<rect x="9.500" y="10" width="5" height="10" rx="1"/><path d="M12 10V8M12 3c-2 2.200-2 3.800 0 5 2-1.200 2-2.800 0-5z"/>',
    fraction: '<path d="M10.500 5a7 7 0 0 0 0 14l-1.500-3.500 1.500-2.200-1.500-3 1.500-2.300z"/><path d="M13.500 5a7 7 0 0 1 0 14l1.200-3.200-1.200-2.300 1.200-3z"/>',
    confession: '<path d="M12 3.500v17M6.500 9h11"/>',
    communion: '<path d="M6.500 4h11c0 5-2.200 8-5.500 8s-5.500-3-5.500-8zM12 12v6.500M8.500 20h7"/>',
    water: '<path d="M12 3.500c-3.200 4.600-5.200 7.300-5.200 10.200a5.200 5.200 0 0 0 10.400 0c0-2.900-2-5.600-5.200-10.200z"/><path d="M9.800 14.500a2.300 2.300 0 0 0 2.200 2.200"/>',
    dismissal: '<path d="M5 20V5a1 1 0 0 1 1-1h7.500v16M3.500 20h12M14 12h7M18.500 9.500L21 12l-2.500 2.500"/>',
    light: '<path d="M12 2.800c-2 2.300-2 4.100 0 5.600 2-1.500 2-3.300 0-5.600z"/><rect x="8.500" y="10" width="7" height="10.500" rx="1.500"/><path d="M6 20.500h12"/>'
  };
  // A bigger moving picture of the same object beside the guide. Objects only: no people, no holy figures.
  // Calm in church (slow, small moves); a little more playful when practicing at home.
  // Holy moments (keep_still): no motion and no sparkles, only a soft steady glow.
  const MOTION = { ready: 'bob', vespers: 'flick', matins: 'shine', hours: 'turn', procession: 'turn', gift_circle: 'turn', holy: 'glow3', water: 'bob', light: 'shine', offering: 'bob', thanksgiving: 'flick', pauline: 'page', catholic: 'bob', acts: 'sail', synaxarion: 'page', trisagion: 'glow3',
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
  // The map is one road with 5 bus stops (the stations). Each bus stop has a sign with its number and name,
  // and its small stops come after it as small circles with their pictures. The road snakes back and forth, one row
  // per bus stop. Bus stop 4 (Lift Up Your Hearts) rides through the clouds: the road goes up.
  function buildMap() {
    const land = innerWidth > innerHeight, n = sections.length;
    let groups = stations.map(st => sections.map((s, i) => i).filter(i => sections[i].station === st.n)).filter(g => g.length);
    if (!groups.length || groups.reduce((a, g) => a + g.length, 0) !== n) groups = [sections.map((s, i) => i)];   // no stations: one row
    // Upright phone: a bus stop with more than 6 small stops takes two rows of the road, so every stop is wide enough for a finger (Mina, 2026-12-24).
    const rows = []; groups.forEach(g => { const parts = !land && g.length > 6 ? [g.slice(0, Math.ceil(g.length / 2)), g.slice(Math.ceil(g.length / 2))] : [g];
      parts.forEach((p, k) => rows.push({ g: p, head: k === 0, all: g, n: parts.length })); });
    const W = land ? 780 : 400, mx = land ? 60 : 40, gap = land ? 64 : 50, rh = land ? 96 : rows.length > 5 ? 104 : 122, my = land ? 82 : 92, r0 = land ? 14 : 11.5;
    const H = my + rh * (rows.length - 1) + 44;
    const pts = [], signs = [], all = [], stopAt = [], hitW = [];   // hitW: how wide a finger target each stop gets (as wide as the road allows)
    rows.forEach((row, r) => {
      const g = row.g, fwd = r % 2 === 0, y = my + rh * r, sx = fwd ? mx : W - mx, x0 = fwd ? mx + gap : W - mx - gap, x1 = fwd ? W - mx : mx;
      if (r === 0) all.push([sx + (fwd ? -34 : 34), y]);
      if (row.head) signs.push({ x: sx, y, fwd, st: stations.find(x => x.n === sections[g[0]].station) || null, first: row.all[0], last: row.all[row.all.length - 1], rows: row.n });
      all.push([sx, y]);
      g.forEach((i, k) => { pts[i] = [g.length === 1 ? (x0 + x1) / 2 : x0 + (x1 - x0) * k / (g.length - 1), y]; hitW[i] = g.length === 1 ? 60 : Math.min(60, Math.abs(x1 - x0) / (g.length - 1)); stopAt[i] = all.length; all.push(pts[i]); });
    });
    const len = [0];
    for (let i = 1; i < all.length; i++) len.push(len[i - 1] + Math.hypot(all[i][0] - all[i - 1][0], all[i][1] - all[i - 1][1]));
    const sl = stopAt.map(k => len[k]), signL = []; signs.forEach(sg => { signL.push(len[stopAt[sg.first] - 1]); });
    const d = 'M' + all.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L'), total = len[len.length - 1];
    let h = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Journey map: a bus ride with ' + signs.length + ' bus stops">';
    signs.forEach(sg => { if (sg.st && sg.st.id === 'faithful') {   // the road goes up into the sky
      let c = '<g class="m-sky" aria-hidden="true"><rect x="' + (mx - 30) + '" y="' + (sg.y - 58) + '" width="' + (W - 2 * mx + 60) + '" height="' + (96 + rh * ((sg.rows || 1) - 1)) + '" rx="40" class="m-skyglow"/>';
      for (let q = 0; q < (land ? 7 : 4); q++) { const cx = mx + 20 + (W - 2 * mx - 40) * (q + 0.5) / (land ? 7 : 4), cy = sg.y + (q % 2 ? 22 : -36);
        c += '<g class="m-cloud" transform="translate(' + cx.toFixed(1) + ' ' + cy + ')"><ellipse rx="22" ry="8"/><ellipse cx="-9" cy="-5" rx="10" ry="8"/><ellipse cx="7" cy="-7" rx="12" ry="10"/></g>'; }
      h += c + '</g>'; } });
    h += '<path d="' + d + '" class="m-base"/><path d="' + d + '" class="m-done" id="mDone" stroke-dasharray="0 ' + total + '"/><path d="' + d + '" class="m-dash"/>';
    signs.forEach((sg, r) => {
      const name = sg.st ? sg.st.name : 'Our journey', num = sg.st ? sg.st.n : r + 1, tx = sg.fwd ? 20 : -20;
      h += '<g class="m-sign" data-i="' + sg.first + '" data-last="' + sg.last + '" transform="translate(' + sg.x + ' ' + sg.y + ')" role="button" aria-label="Bus stop ' + num + ': ' + name + '">' +
        '<circle r="30" class="m-hit"/><path d="M0 0V-34" class="m-pole"/><rect x="-15" y="-62" width="30" height="30" rx="8" class="m-board"/>' +
        '<text class="m-snum" y="-40.500">' + num + '</text><circle r="9" class="m-sdot"/>' +
        '<text class="m-sname" x="' + tx + '" y="-44" style="text-anchor:' + (sg.fwd ? 'start' : 'end') + '">' + name.replace(/&/g, '&amp;') + '</text></g>';
    });
    sections.forEach((s, i) => {
      h += '<g class="m-stop" data-i="' + i + '" transform="translate(' + pts[i][0].toFixed(1) + ' ' + pts[i][1] + ')" role="button" aria-label="Stop ' + (i + 1) + ': ' + s.path_stop + '">' +
        '<rect x="' + (-hitW[i] / 2).toFixed(1) + '" y="-30" width="' + hitW[i].toFixed(1) + '" height="60" class="m-hit"/><circle r="' + r0 + '" class="m-dot"/>' +
        (ICON[s.id] ? '<g class="m-ico" transform="translate(' + (-r0 * 0.75).toFixed(2) + ' ' + (-r0 * 0.75).toFixed(2) + ') scale(' + (r0 * 0.0625).toFixed(3) + ')">' + ICON[s.id] + '</g>' : '') + '</g>';
    });
    h += '<g id="mMark"><circle r="26" class="m-ring"/><g id="mWho"></g></g></svg>';
    $('mRoad').innerHTML = h;
    geo = { sl, signL, total, land, W, H, pts, at: i => i < 0 ? 0 : sl[i], base: $('mRoad').querySelector('.m-base'), svg: $('mRoad').querySelector('svg') };
    $('mRoad').querySelectorAll('.m-stop, .m-sign').forEach(g => g.addEventListener('click', () => mapPick(+g.dataset.i)));
  }
  // The marker is the bus: the guide looks out of the front window.
  // Tapping a stop on the map shows its name first; "Ride there" (or a second tap on the same stop) goes.
  let pick = -1;
  // Short screens: never draw the map so small that a finger misses a stop; it scrolls up and down instead (Mina, 2026-12-25).
  const MAP_MIN = 0.78;   // screen pixels per map unit: a stop is then at least 40 px wide and 46 px tall
  function mapSize() {
    const R = $('mRoad'), v = geo.svg; v.style.height = ''; R.classList.remove('scroll');
    const fit = Math.min(R.clientWidth / geo.W, R.clientHeight / geo.H), k = Math.min(MAP_MIN, R.clientWidth / geo.W);
    if (fit < k) { v.style.height = Math.ceil(geo.H * k) + 'px'; R.classList.add('scroll'); }
  }
  function mapShow(i, middle) {   // bring stop i into the part of the map that is on screen
    const R = $('mRoad'), g = R.querySelectorAll('.m-stop')[i]; if (!g || !R.classList.contains('scroll')) { R.scrollTop = 0; return; }
    const r = g.getBoundingClientRect(), v = R.getBoundingClientRect(), pad = 44;
    if (middle) R.scrollTop += r.top + r.height / 2 - (v.top + v.height / 2);
    else if (r.top < v.top + pad) R.scrollTop -= v.top + pad - r.top; else if (r.bottom > v.bottom - pad) R.scrollTop += r.bottom - (v.bottom - pad);
  }
  function mapPick(i) {
    const M = $('jMap'); if (!M.classList.contains('jump') || !sections[i]) return;
    if (pick === i) return mapGo();
    pick = i; $('mRoad').querySelectorAll('.m-stop').forEach((g, k) => g.classList.toggle('pick', k === i));
    $('mPickName').textContent = (i + 1) + '. ' + sections[i].path_stop; M.classList.add('picked');
    const top = $('mRoad').scrollTop; mapSize(); $('mRoad').scrollTop = top; mapShow(i);   // the name takes room below, so the map gets shorter
  }
  function mapGo() { const i = pick; pick = -1; if (i < 0 || !$('jMap').classList.contains('jump')) return; closeMap(); manual(i); }
  function mapWho(i) {
    const mode = window.AgiosGuide.get().mode, who = mode === 'kiro' ? 'kiro' : mode === 'demi' ? 'demi' : (i < 0 || i % 2 === 0) ? 'kiro' : 'demi';
    const face = window.AgiosGuide.draw(who, 'listen').replace('<svg class="guide"', '<svg x="-28.500" y="-29" width="34" height="51" class="guide"');
    $('mWho').innerHTML = '<g class="m-bus" transform="translate(0 -15)"><rect x="-27" y="-30" width="54" height="27" rx="8" class="bus-body"/>' +
      '<rect x="-22" y="-26" width="21" height="13" rx="3" class="bus-win"/><rect x="3" y="-26" width="9" height="13" rx="2.500" class="bus-win"/><rect x="14" y="-26" width="8" height="13" rx="2.500" class="bus-win"/>' +
      '<clipPath id="mBusWin"><rect x="-22" y="-26" width="21" height="13" rx="3"/></clipPath><g clip-path="url(#mBusWin)">' + face + '</g>' +
      '<rect x="-27" y="-9" width="54" height="4" class="bus-stripe"/><circle cx="-15" cy="-3" r="5" class="bus-wheel"/><circle cx="15" cy="-3" r="5" class="bus-wheel"/></g>';
  }
  // paint the map with the marker L units along the road; "at" is the stop we are standing on (or -1)
  function mapPaint(L, at) {
    mapL = L; if (!geo) return;   // (the language just changed: the map is rebuilt the next time it opens)
    const p = geo.base.getPointAtLength(L);
    $('mMark').setAttribute('transform', 'translate(' + p.x.toFixed(1) + ' ' + p.y.toFixed(1) + ')');
    $('mDone').setAttribute('stroke-dasharray', L.toFixed(1) + ' ' + geo.total);
    $('mRoad').querySelectorAll('.m-stop').forEach((g, i) => { g.setAttribute('class', 'm-stop' + (i === at ? ' now' : geo.sl[i] <= L + 0.5 ? ' done' : '')); });
    $('mRoad').querySelectorAll('.m-sign').forEach((g, r) => { const here = at >= +g.dataset.i && at <= +g.dataset.last; g.setAttribute('class', 'm-sign' + (here ? ' now' : geo.signL[r] <= L + 0.5 ? ' done' : '')); });
  }
  function openMap(allowJump) {
    const M = $('jMap'); mapTok++; pick = -1; if (allowJump !== true && allowJump !== false) allowJump = M.classList.contains('jump') && !M.hidden;   // (a resize keeps what it was)
    if (!geo || geo.land !== (innerWidth > innerHeight)) buildMap();
    M.className = 'j-map open' + (allowJump || !busyListening() ? ' jump' : ''); M.hidden = false;
    $('mTitle').textContent = 'Our bus ride'; mapWho(waiting ? -1 : idx); cam(0, 0, geo.W, geo.H); M.style.opacity = '';
    mapPaint(waiting ? 0 : geo.at(idx), waiting ? -1 : idx);
    mapSize(); mapShow(waiting ? 0 : idx, true);
  }
  function closeMap() { mapTok++; const M = $('jMap'); M.hidden = true; M.className = 'j-map'; M.style.opacity = ''; }
  function cam(x, y, w, h) { if (geo && geo.svg) geo.svg.setAttribute('viewBox', x.toFixed(1) + ' ' + y.toFixed(1) + ' ' + w.toFixed(1) + ' ' + h.toFixed(1)); }
  // The whole map first, the guide walks along the road to the new stop, then the camera zooms into that stop
  // and the stop opens out of it. "intro" (opening the journey): the map stays a moment longer before the walk.
  const ease = k => k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
  function travel(from, to, after, intro) {
    const M = $('jMap'), tok = ++mapTok, wasShown = !M.hidden && M.classList.contains('auto');
    if (!geo || geo.land !== (innerWidth > innerHeight)) buildMap();
    const L0 = wasShown ? mapL : geo.at(from), L1 = geo.at(to), steps = Math.abs(to - from);
    const calm = church(), dur = Math.max(650, Math.min(1500, 430 + steps * 110)) * (calm ? 1.15 : 1), hold = intro ? 700 : 250, zoom = calm ? 1000 : 850;
    M.className = 'j-map auto'; M.style.opacity = ''; M.hidden = false; cam(0, 0, geo.W, geo.H); geo.svg.style.height = ''; $('mRoad').classList.remove('scroll'); $('mRoad').scrollTop = 0;
    $('mTitle').textContent = intro ? 'Our bus ride' : sections[to].path_stop; mapWho(to); mapPaint(L0, -1);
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
    dotEls().forEach(d => { d.style.transitionDelay = '0ms'; });
    idx = i; waiting = false; render(false);
    const enter = () => { J.classList.remove(...MOVE); void J.offsetWidth;
      J.classList.add('mv', 'zoomin', i < from ? 'back' : 'fwd'); if (far) J.classList.add('far'); if (heard) J.classList.add('heard'); };
    J.classList.remove(...MOVE);
    // The whole map plays only when the bus reaches a new bus stop or jumps far. One step inside the same bus stop opens at once (Mina, 2026-12-24: faster Next).
    const sameBus = from >= 0 && Math.abs(i - from) === 1 && sections[i].station === sections[from].station;
    if (REDUCED || sameBus) { closeMap(); enter(); } else travel(from, i, enter);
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

  // The listener only follows stops that have hearing phrases (cues). Stops with none (getting ready, the thinking
  // stops) are skipped by the hearing and reached with Next. Indexes going in and out are the journey's own.
  function makeTracker(cueMap, config) {
    const heard = sections.map((s, i) => i).filter(i => (cueMap[sections[i].id] || []).length);
    const t = window.AgiosTracker.create({ order: heard.map(i => sections[i].id), cues: cueMap, config });
    const out = r => { if (r && r.section) r.index = sections.findIndex(s => s.id === r.section); return r; };
    return { feed: (text, at) => out(t.feed(text, at)), jump: (i, at) => { let k = -1; heard.forEach((h, j) => { if (h <= i) k = j; }); t.jump(k, at); return i; },
      log: t.log, get index() { return t.index < 0 ? -1 : heard[t.index]; }, get section() { return t.section; } };
  }
  // Pretend liturgy: plays a made-up transcript through the real listener logic.
  async function demo() {
    if (demoTimer) { clearInterval(demoTimer); demoTimer = null; $('jDemo').textContent = 'Pretend'; note(baseNote); return; }
    const [cues, lines] = await Promise.all([fetch('../listener/cues.json').then(r => r.json()), fetch('../listener/demo_transcript.json').then(r => r.json())]);
    tracker = makeTracker(cues.cues);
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
      tracker = makeTracker(withArabic(cues), { locate: true, farSkip: true, skipThreshold: 0.85, notForLocating: cues.not_for_locating || [] });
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
    $('jRead').addEventListener('click', readToMe); addEventListener('hashchange', stopReading); addEventListener('pagehide', stopReading);
    addEventListener('resize', () => { if (onJourney() && !waiting) roomy(); });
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
    $('jMapBtn').addEventListener('click', () => openMap(false)); $('mClose').addEventListener('click', closeMap); $('mGo').addEventListener('click', mapGo);
    addEventListener('resize', () => { if (!$('jMap').hidden && $('jMap').classList.contains('open')) openMap(); });
    $('jListen').addEventListener('click', () => { if (window.AgiosListen.on || starting) stopListening(); else { restarts = 0; window.AgiosListen.prime(); startListening(); } });
    note(baseNote); load();
  });
})();
