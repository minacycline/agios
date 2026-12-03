/* Pick your guide! and the End screen.
   Choices live only for this visit (shared iPad: they are forgotten at the end). */
(function () {
  const G = window.AgiosGuides, $ = id => document.getElementById(id);
  const DEF = { mode: 'both',
    kiro: { outfit: 'tonia', skin: 'medium', hair: 'curly', eyes: 'round', glasses: false, wheelchair: false },
    demi: { outfit: 'dress', skin: 'light', hair: 'curly', eyes: 'round', glasses: false, wheelchair: false, coverStyle: 'scarf', coverColor: 'white' } };
  const clone = o => JSON.parse(JSON.stringify(o));
  function get() { try { const s = JSON.parse(sessionStorage.getItem('agiosGuide')); if (s && s.kiro && s.demi) return s; } catch (e) {} return clone(DEF); }
  function save(s) { sessionStorage.setItem('agiosGuide', JSON.stringify(s)); }
  function draw(who, pose, label) { const s = get(); return G[who](Object.assign({}, s[who], { pose: pose || 'wave', label: label || (who === 'kiro' ? 'Kiro' : 'Demi') })); }

  const SKIN = [['light', 'Light', '#EBC09E'], ['medium', 'Medium', '#C68A5E'], ['brown', 'Brown', '#A0673F'], ['deep', 'Deep', '#6E4429']];
  const SAME = [['skin', 'Skin', SKIN], ['hair', 'Hair', [['curly', 'Curly'], ['straight', 'Straight']]], ['eyes', 'Eyes', [['round', 'Round'], ['almond', 'Almond']]], ['glasses', 'Glasses', [[false, 'No glasses'], [true, 'Glasses']]], ['wheelchair', 'Wheelchair', [[false, 'No wheelchair'], [true, 'Wheelchair']]]];
  const ROWS = {
    kiro: [['outfit', 'Clothes', [['tonia', 'Tonia'], ['tonia-sash', 'Tonia with sash'], ['sunday', 'Sunday clothes']]]].concat(SAME),
    demi: [['outfit', 'Dress', [['dress', 'Sunday dress'], ['white', 'White dress'], ['burgundy', 'Dress with cardigan']]],
           ['coverStyle', 'Head covering', [['scarf', 'Scarf'], ['lace', 'Gold-trim veil'], ['tied', 'Tied scarf'], ['cross', 'Scarf with cross']]],
           ['coverColor', 'Covering color', [['white', 'White', '#FFFFFF'], ['cream', 'Cream', '#F3E9D2'], ['blue', 'Light blue', '#CFE3F4'], ['pink', 'Pink', '#F6D3DC']]]].concat(SAME)
  };
  const MODES = [['kiro', 'Kiro'], ['demi', 'Demi'], ['both', 'Kiro and Demi']];

  function chips(who, key, opts, cur) {
    return opts.map(([v, label, color]) => '<button type="button" class="chip" aria-pressed="' + (cur === v) + '" data-who="' + who + '" data-key="' + key + '" data-val="' + v + '">' +
      (color ? '<i style="background:' + color + '"></i>' : '') + label + '</button>').join('');
  }
  function render() {
    const s = get(), show = s.mode === 'both' ? ['kiro', 'demi'] : [s.mode];
    $('gPreview').innerHTML = show.map(w => '<div class="g-fig">' + draw(w, 'wave') + '</div>').join('');
    let h = '<div class="g-group"><h3>Who walks with you?</h3><div class="chips">' + chips('', 'mode', MODES, s.mode) + '</div></div>';
    for (const w of show) {
      h += '<div class="g-group"><h3 class="g-who">' + (w === 'kiro' ? 'Kiro' : 'Demi') + '</h3>';
      for (const [key, label, opts] of ROWS[w]) h += '<div class="g-row"><span class="g-label">' + label + '</span><div class="chips">' + chips(w, key, opts, s[w][key]) + '</div></div>';
      h += '</div>';
    }
    $('gOptions').innerHTML = h;
  }
  function onTap(e) {
    const b = e.target.closest('.chip'); if (!b) return;
    const s = get(), key = b.dataset.key, raw = b.dataset.val, val = raw === 'true' ? true : raw === 'false' ? false : raw;
    if (key === 'mode') s.mode = val; else s[b.dataset.who][key] = val;
    save(s); const y = $('gOptions').scrollTop; render(); $('gOptions').scrollTop = y;
    const again = $('gOptions').querySelector('[data-who="' + (b.dataset.who || '') + '"][data-key="' + key + '"][data-val="' + raw + '"]'); if (again) again.focus({ preventScroll: true });
  }

  // End screen
  let endTimer = null;
  function showEnd() {
    const s = get(), show = s.mode === 'both' ? ['kiro', 'demi'] : [s.mode];
    $('eGuides').innerHTML = show.map(w => '<div class="g-fig">' + draw(w, 'wave') + '</div>').join('');
    clearTimeout(endTimer); endTimer = setTimeout(reset, 120000);   // shared iPad: back to the start after 2 minutes
  }
  function reset() { clearTimeout(endTimer); sessionStorage.removeItem('agiosGuide'); sessionStorage.removeItem('agiosStop'); location.hash = ''; }

  window.AgiosGuide = { get, draw, render, showEnd, reset };
  document.addEventListener('DOMContentLoaded', () => {
    $('gOptions').addEventListener('click', onTap);
    $('gGo').addEventListener('click', () => { window.AgiosListen.prime(); sessionStorage.setItem('agiosStop', 0); location.hash = 'journey'; });
    $('eAgain').addEventListener('click', reset);
  });
})();
