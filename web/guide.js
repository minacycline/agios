/* Pick your guide! and the End screen.
   The child picks a guide one time. The choice is kept on this device only (never sent anywhere).
   A grown-up can change it in Settings, and "Reset this device" forgets it (for a shared iPad). */
(function () {
  const G = window.AgiosGuides, $ = id => document.getElementById(id);
  const DEF = { mode: 'both',
    kiro: { outfit: 'tonia', skin: 'medium', hair: 'curly', eyes: 'round', glasses: false, wheelchair: false },
    demi: { outfit: 'dress', skin: 'light', hair: 'curly', eyes: 'round', glasses: false, wheelchair: false, coverStyle: 'scarf', coverColor: 'white' } };
  const clone = o => JSON.parse(JSON.stringify(o));
  // Kept on the device. If the browser will not keep things (private mode), it lasts until the page closes.
  const mem = {};
  const rd = k => { try { const v = localStorage.getItem(k); return v === null ? (k in mem ? mem[k] : null) : v; } catch (e) { return k in mem ? mem[k] : null; } };
  const wr = (k, v) => { mem[k] = v; try { localStorage.setItem(k, v); } catch (e) {} };
  const rm = k => { delete mem[k]; try { localStorage.removeItem(k); } catch (e) {} };
  function get() { try { const s = JSON.parse(rd('agiosGuide')); if (s && s.kiro && s.demi) return s; } catch (e) {} return clone(DEF); }
  function save(s) { wr('agiosGuide', JSON.stringify(s)); }
  const chosen = () => rd('agiosGuideSet') === '1';            // the child has picked already
  const editing = () => sessionStorage.getItem('agiosGuideEdit') === '1';   // opened from Settings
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
  // Back to the start. The guide choice stays.
  function reset() { clearTimeout(endTimer); sessionStorage.removeItem('agiosStop'); sessionStorage.removeItem('agiosGuideEdit'); location.hash = ''; }
  // Reset this device (grown-ups): also forget the guide, so the next child picks again.
  function forget() { rm('agiosGuide'); rm('agiosGuideSet'); reset(); }
  // Settings: change the guide, then come back to the same stop.
  function edit() { sessionStorage.setItem('agiosGuideEdit', '1'); location.hash = 'guide'; }

  window.AgiosGuide = { get, draw, render, showEnd, reset, forget, edit, chosen, editing };
  document.addEventListener('DOMContentLoaded', () => {
    $('gOptions').addEventListener('click', onTap);
    $('gGo').addEventListener('click', () => {
      window.AgiosListen.prime(); save(get()); wr('agiosGuideSet', '1');
      if (editing()) { sessionStorage.removeItem('agiosGuideEdit'); sessionStorage.setItem('agiosKeep', '1'); }   // from Settings: keep the place
      else sessionStorage.setItem('agiosStop', 0);
      location.hash = 'journey';
    });
    $('eAgain').addEventListener('click', reset);
  });
})();
