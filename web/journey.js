/* Journey screen. Shows one liturgy stop at a time.
   Position comes from: the test buttons now; the servant screen and the
   listener later (same setStop call). */
(function () {
  const G = window.AgiosGuides, $ = id => document.getElementById(id);
  let sections = [], idx = 0, tracker = null, demoTimer = null;

  async function load() {
    const r = await fetch('../content/sections.json'); sections = (await r.json()).sections;
    idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0)));
    $('jDots').innerHTML = sections.map(() => '<i></i>').join('');
    render(false);
  }

  function render(animate) {
    const s = sections[idx]; if (!s) return;
    const mode = window.AgiosGuide.get().mode;
    const kiroTurn = mode === 'kiro' ? true : mode === 'demi' ? false : idx % 2 === 0;   // both: take turns, one comment per stop
    const g = $('jGuide');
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
    i = Math.max(0, Math.min(sections.length - 1, i)); if (i === idx) return;
    idx = i; render(true); if (why) note(why);
  }
  function note(t) { $('jNote').textContent = t; }
  const baseNote = 'Test version. Words are drafts, not yet approved by Abouna.';

  // Pretend liturgy: plays a made-up transcript through the real listener logic.
  async function demo() {
    if (demoTimer) { clearInterval(demoTimer); demoTimer = null; $('jDemo').textContent = 'Pretend'; note(baseNote); return; }
    const [cues, lines] = await Promise.all([fetch('../listener/cues.json').then(r => r.json()), fetch('../listener/demo_transcript.json').then(r => r.json())]);
    tracker = window.AgiosTracker.create({ order: sections.map(s => s.id), cues: cues.cues });
    idx = 0; render(true); let k = 0; $('jDemo').textContent = 'Stop pretend';
    demoTimer = setInterval(() => {
      const l = lines.lines[k++]; if (!l) { clearInterval(demoTimer); demoTimer = null; $('jDemo').textContent = 'Pretend'; note('Pretend liturgy finished.'); return; }
      const r = tracker.feed(l.text, l.t);
      note('Pretend hearing: "' + l.text + '"' + (r.moved ? '' : '  (staying)'));
      if (r.moved) setStop(r.index);
    }, 2600);
  }

  // Listen (test): this device hears the liturgy and the journey goes to that part.
  async function listen() {
    const L = window.AgiosListen;
    if (L.on) { L.stop(); $('jListen').textContent = 'Listen (test)'; note(baseNote); return; }
    if (demoTimer) demo();
    const cues = await fetch('../listener/cues.json').then(r => r.json());
    tracker = window.AgiosTracker.create({ order: sections.map(s => s.id), cues: cues.cues, config: { locate: true, notForLocating: cues.not_for_locating || [] } });
    $('jListen').textContent = 'Stop listening';
    try {
      await L.start({
        status: note,
        quiet: () => note('Listening... (quiet right now)'),
        text: (text, t, ms) => {
          const r = tracker.feed(text, t);
          note('Heard: "' + text + '"' + (r.moved ? '' : '  (staying)') + '  [' + (ms / 1000).toFixed(1) + ' s]');
          if (r.moved) setStop(r.index);
        }
      });
    } catch (e) { L.stop(); $('jListen').textContent = 'Listen (test)'; note('Could not listen: ' + (e.message || e)); }
  }
  function manual(i) { setStop(i); if (tracker && window.AgiosListen.on) tracker.jump(idx); }

  function refresh() { if (!sections.length) return; idx = Math.min(sections.length - 1, Math.max(0, +(sessionStorage.getItem('agiosStop') || 0))); render(false); }
  function stopListening() { if (window.AgiosListen.on) listen(); if (demoTimer) demo(); }
  window.AgiosJourney = { load, setStop, refresh, stopListening, get sections() { return sections; } };
  document.addEventListener('DOMContentLoaded', () => {
    $('jBack').addEventListener('click', () => manual(idx - 1));
    $('jNext').addEventListener('click', () => { if (idx === sections.length - 1) location.hash = 'end'; else manual(idx + 1); });
    $('jDemo').addEventListener('click', demo);
    $('jListen').addEventListener('click', listen);
    note(baseNote); load();
  });
})();
