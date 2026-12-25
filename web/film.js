/* Agios film: the moving picture at each stop, with a camera that zooms and pans.
   Each stop has one or more clips. A clip is a picture in web/film/ plus a camera path over one loop of that picture.
   Pictures are swappable: a clip's `art` may be an .svg (drawn scene with its own motion), a .png/.jpg/.webp
   (a still drawing), or an .mp4/.webm (a finished animated clip). See docs/ART.md.
   Camera path: [seconds, x, y, width] in the picture's own 400 x 300 units (height is always width * 3/4).
   Holy moments (keep_still) show one still frame: no camera, no motion. */
(function () {
  'use strict';
  if (/[?&]film=0\b/.test(location.search)) return;      // test switch: use the small gold pictures instead
  const W = 400, H = 300;
  const FILMS = {
    why:            { clips: [{ art: 'altar.svg', P: 12, cam: [[0, 0, 0, 400], [6, 90, 50, 220], [11.4, 0, 0, 400], [12, 0, 0, 400]] }] },
    ready:          { clips: [{ art: 'haikal.svg', P: 12, cam: [[0, 50, 38, 300], [6, 0, 0, 400], [11.4, 50, 38, 300], [12, 50, 38, 300]] }] },
    vespers:        { clips: [{ art: 'incense.svg', P: 10.4, cam: [[0, 0, 0, 400], [3, 60, 20, 250], [5, 60, 20, 250], [7.6, 100, 120, 200], [10, 0, 0, 400], [10.4, 0, 0, 400]] }] },
    matins:         { clips: [{ art: 'incense.svg', P: 10.4, cam: [[0, 100, 120, 200], [3, 0, 0, 400], [5.4, 0, 0, 400], [8, 60, 20, 250], [10, 100, 120, 200], [10.4, 100, 120, 200]] }] },
    hours:          { clips: [{ art: 'back.svg', P: 12, cam: [[0, 100, 90, 200], [6, 0, 0, 400], [9, 0, 0, 400], [11.4, 100, 90, 200], [12, 100, 90, 200]] }] },
    procession:     { clips: [{ art: 'paten.svg', P: 9, cam: [[0, 0, 0, 400], [2, 0, 0, 400], [4, 100, 10, 200], [6.4, 100, 10, 200], [8.6, 0, 0, 400], [9, 0, 0, 400]] }] },
    gift_circle:    { clips: [{ art: 'offering.svg', P: 9, cam: [[0, 110, 108, 180], [3, 50, 45, 300], [6, 0, 0, 400], [8.6, 110, 108, 180], [9, 110, 108, 180]] }] },
    holy:           { clips: [{ art: 'haikal.svg', P: 10, cam: [[0, 0, 0, 400], [5, 50, 38, 300], [9.4, 0, 0, 400], [10, 0, 0, 400]] }] },
    water:          { clips: [
      { art: 'water.svg', P: 9, cam: [[0, 80, 90, 240], [3.4, 80, 90, 240], [4.6, 0, 0, 400], [9, 0, 0, 400]] },
      { art: 'sprinkle.svg', P: 9.6, cam: [[0, 0, 0, 400], [3, 0, 0, 400], [6, 130, 80, 270], [9, 0, 0, 400], [9.6, 0, 0, 400]] }] },
    light:          { clips: [{ art: 'sprinkle.svg', P: 9.6, cam: [[0, 130, 80, 270], [4, 0, 0, 400], [9, 130, 80, 270], [9.6, 130, 80, 270]] }] },
    offering:       { clips: [{ art: 'offering.svg', P: 9, cam: [[0, 0, 0, 400], [2.4, 50, 45, 300], [4.6, 110, 108, 180], [6.3, 110, 108, 180], [8.6, 0, 0, 400], [9, 0, 0, 400]] }] },
    thanksgiving:   { clips: [{ art: 'incense.svg', P: 10.4, cam: [[0, 0, 0, 400], [3, 100, 120, 200], [5, 100, 120, 200], [7.6, 60, 20, 250], [10, 0, 0, 400], [10.4, 0, 0, 400]] }] },
    pauline:        { clips: [{ art: 'reading.svg', P: 12, cam: [[0, 0, 0, 400], [4, 105, 50, 190], [8, 130, 108, 140], [11.4, 0, 0, 400], [12, 0, 0, 400]] }] },
    catholic:       { clips: [{ art: 'reading.svg', P: 12, cam: [[0, 130, 108, 140], [4, 105, 50, 190], [8, 0, 0, 400], [11.4, 130, 108, 140], [12, 130, 108, 140]] }] },
    acts:           { clips: [{ art: 'reading.svg', P: 12, cam: [[0, 0, 0, 400], [5, 120, 30, 160], [8, 120, 30, 160], [11.4, 0, 0, 400], [12, 0, 0, 400]] }] },
    synaxarion:     { clips: [{ art: 'reading.svg', P: 12, cam: [[0, 60, 30, 280], [5, 130, 108, 140], [8, 130, 108, 140], [11.4, 60, 30, 280], [12, 60, 30, 280]] }] },
    trisagion:      { clips: [{ art: 'cymbals.svg', P: 11.2, cam: [[0, 0, 0, 400], [3, 140, 50, 210], [5.6, 176, 127, 120], [7.6, 176, 127, 120], [10.6, 0, 0, 400], [11.2, 0, 0, 400]] }] },
    gospel:         { clips: [{ art: 'gospel.svg', P: 12, hold: 0.5, cam: [[0, 40, 30, 320]] }] },
    sermon:         { clips: [{ art: 'sermon.svg', P: 12.8, cam: [[0, 0, 0, 400], [4.5, 105, 28, 190], [8, 105, 28, 190], [12, 0, 0, 400], [12.8, 0, 0, 400]] }] },
    litanies:       { clips: [{ art: 'back.svg', P: 12, cam: [[0, 0, 0, 400], [5, 80, 30, 240], [8, 80, 30, 240], [11.4, 0, 0, 400], [12, 0, 0, 400]] }] },
    creed:          { clips: [{ art: 'haikal.svg', P: 10, cam: [[0, 0, 0, 400], [5, 50, 38, 300], [9.4, 0, 0, 400], [10, 0, 0, 400]] }] },
    reconciliation: { clips: [{ art: 'altar.svg', P: 12, cam: [[0, 0, 0, 400], [5, 90, 50, 220], [8, 90, 50, 220], [11.4, 0, 0, 400], [12, 0, 0, 400]] }] },
    anaphora:       { clips: [{ art: 'haikal.svg', P: 10, cam: [[0, 0, 0, 400], [2, 0, 0, 400], [4.6, 100, 105, 200], [7, 140, 138, 120], [9.5, 0, 0, 400], [10, 0, 0, 400]] }] },
    institution:    { clips: [{ art: 'vessels.svg', P: 7, hold: 0.5, cam: [[0, 60, 60, 300]] }] },
    epiclesis:      { clips: [{ art: 'altar.svg', P: 12, hold: 0.5, cam: [[0, 70, 40, 260]] }] },
    commemoration:  { clips: [{ art: 'back.svg', P: 12, cam: [[0, 100, 90, 200], [6, 100, 12, 200], [9, 100, 12, 200], [11.4, 100, 90, 200], [12, 100, 90, 200]] }] },
    fraction:       { clips: [{ art: 'fraction.svg', P: 8, cam: [[0, 40, 30, 320], [3, 95, 62, 220], [5, 95, 62, 220], [7.6, 40, 30, 320], [8, 40, 30, 320]] }] },
    confession:     { clips: [{ art: 'amen.svg', P: 6, hold: 0.3, cam: [[0, 90, 18, 220]] }] },
    communion:      { clips: [{ art: 'vessels.svg', P: 7, hold: 0.5, cam: [[0, 190, 100, 200]] }] },
    dismissal:      { clips: [{ art: 'paten.svg', P: 9, cam: [[0, 0, 0, 400], [2, 0, 0, 400], [4, 100, 10, 200], [6.4, 100, 10, 200], [8.6, 0, 0, 400], [9, 0, 0, 400]] }] }
  };
  const cache = {};
  let run = 0, raf = 0;

  function kind(art) { return /\.(mp4|webm)$/i.test(art) ? 'video' : /\.svg$/i.test(art) ? 'svg' : 'img'; }
  function load(art) {
    if (kind(art) !== 'svg') return Promise.resolve(null);
    return cache[art] || (cache[art] = fetch('film/' + art).then(r => { if (!r.ok) throw new Error('film ' + art); return r.text(); })
      .catch(e => { delete cache[art]; throw e; }));
  }
  function ease(t) { return t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function camAt(cam, t) {
    if (cam.length === 1 || t <= cam[0][0]) return cam[0].slice(1);
    for (let i = 1; i < cam.length; i++) {
      if (t <= cam[i][0]) {
        const a = cam[i - 1], b = cam[i], k = ease((t - a[0]) / Math.max(.001, b[0] - a[0]));
        return [a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, a[3] + (b[3] - a[3]) * k];
      }
    }
    return cam[cam.length - 1].slice(1);
  }
  function aim(node, k, v) {           // v = [x, y, width]
    if (k === 'svg') node.setAttribute('viewBox', v[0].toFixed(2) + ' ' + v[1].toFixed(2) + ' ' + v[2].toFixed(2) + ' ' + (v[2] * H / W).toFixed(2));
    else { const s = W / v[2]; node.style.transform = 'scale(' + s.toFixed(4) + ') translate(' + (-v[0] / W * 100).toFixed(3) + '%,' + (-v[1] / H * 100).toFixed(3) + '%)'; }
  }
  function stop() { run++; cancelAnimationFrame(raf); }
  function has(id) { return !!FILMS[id]; }

  function play(box, id, opts) {
    stop();
    const my = run, f = FILMS[id], still = !!(opts && opts.still);
    const calm = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!f) { box.innerHTML = ''; return false; }
    box.innerHTML = '<div class="fm-frame" data-film="' + id + '"></div>';
    const frame = box.firstChild;
    let i = 0;
    function show() {
      const c = f.clips[i], k = kind(c.art);
      load(c.art).then(txt => {
        if (my !== run) return;
        const layer = document.createElement('div');
        layer.className = 'fm-layer';
        let node;
        if (k === 'svg') { layer.innerHTML = txt; node = layer.querySelector('svg'); node.removeAttribute('width'); node.removeAttribute('height'); node.setAttribute('preserveAspectRatio', 'xMidYMid slice'); }
        else if (k === 'video') { node = document.createElement('video'); node.src = 'film/' + c.art; node.muted = true; node.loop = true; node.playsInline = true; node.autoplay = !still; layer.appendChild(node); }
        else { node = document.createElement('img'); node.src = 'film/' + c.art; node.alt = ''; layer.appendChild(node); }
        const old = frame.querySelectorAll('.fm-layer');
        frame.appendChild(layer);
        old.forEach(o => { o.classList.add('out'); setTimeout(() => o.remove(), 700); });
        frame.dataset.clip = c.art;
        if (still || calm) {                                   // one quiet frame
          if (k === 'svg') { try { node.setCurrentTime(c.hold || 0.5); node.pauseAnimations(); } catch (e) {} }
          aim(node, k, still ? camAt(c.cam, 0) : [0, 0, W]);
          frame.dataset.still = '1';
          return;
        }
        if (k === 'svg') { try { node.setCurrentTime(0); } catch (e) {} }
        const t0 = performance.now(), many = f.clips.length > 1;
        (function tick(now) {
          if (my !== run || !layer.isConnected) return;
          const t = (now - t0) / 1000;
          if (many && t >= c.P) { i = (i + 1) % f.clips.length; show(); return; }
          aim(node, k, camAt(c.cam, t % c.P));
          raf = requestAnimationFrame(tick);
        })(t0);
      }).catch(() => { if (my === run) box.innerHTML = ''; });
    }
    show();
    return true;
  }
  function arts() { const s = {}; Object.keys(FILMS).forEach(id => FILMS[id].clips.forEach(c => { s[c.art] = 1; })); return Object.keys(s); }
  window.AgiosFilm = { has: has, play: play, stop: stop, arts: arts, FILMS: FILMS };
})();
