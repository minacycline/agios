/* Agios listener: phrase matcher + sequence tracker.
   Takes heard text (from Whisper) and decides whether the liturgy has moved
   to a new section. One file, used both in the browser and on the church
   computer (Node).

   Rules (BUILD.md, hard rule 3: never guess):
   - Only moves FORWARD, and only a few sections ahead at most.
   - Only moves when confidence is at or above the threshold (start 0.85).
   - Skipping more than one section needs higher confidence.
   - During the sermon it holds steady for a minimum time.
   - If unsure, it stays where it is. Every decision is logged.
   - Optional "locate" mode: until the first match it may land on any section,
     except sections whose words are also said in other places. */

(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.AgiosTracker = factory();
})(typeof self !== 'undefined' ? self : this, function () {

  // Old and new spellings count as the same word.
  const SAME = { thy: 'your', thine: 'your', thee: 'you', thou: 'you', ye: 'you', art: 'are', hast: 'have', unto: 'to', oh: 'o', saviour: 'savior', hallelujah: 'alleluia', alleluja: 'alleluia', halleluja: 'alleluia' };
  // Arabic: the same word can be written several ways (marks, hamza forms, final letters). Make them one form.
  function arabic(s) {
    return s.replace(/[\u064B-\u065F\u0670\u0640]/g, '')            // short-vowel marks and the long stretch line
      .replace(/[\u0622\u0623\u0625\u0671]/g, '\u0627')             // all alef forms -> plain alef
      .replace(/\u0629/g, '\u0647').replace(/\u0649/g, '\u064A')      // final taa -> haa, final alef -> yaa
      .replace(/\u0624/g, '\u0648').replace(/\u0626/g, '\u064A')      // hamza on waw / yaa -> the plain letter
      .replace(/[\u0660-\u0669]/g, d => String(d.charCodeAt(0) - 0x0660));
  }
  function tokens(text) {
    return arabic(String(text).toLowerCase()).replace(/[^a-z0-9'\u0621-\u064A ]+/g, ' ').replace(/'/g, '').split(/\s+/).filter(Boolean).map(w => SAME[w] || w);
  }
  // Whisper sometimes gets one letter wrong ("holly" for "holy"). Long words may differ by one letter.
  function near(a, b) {
    if (a === b) return true;
    if (a.length < 4 || b.length < 4 || Math.abs(a.length - b.length) > 1) return false;
    let i = 0, j = 0, diff = 0;
    while (i < a.length && j < b.length) {
      if (a[i] === b[j]) { i++; j++; continue; }
      if (++diff > 1) return false;
      if (a.length > b.length) i++; else if (b.length > a.length) j++; else { i++; j++; }
    }
    return diff + (a.length - i) + (b.length - j) <= 1;
  }

  // Longest common subsequence length (order kept, small gaps allowed)
  function lcs(a, b) {
    const m = a.length, n = b.length;
    let prev = new Array(n + 1).fill(0), cur = new Array(n + 1).fill(0);
    for (let i = 1; i <= m; i++) {
      for (let j = 1; j <= n; j++) cur[j] = near(a[i - 1], b[j - 1]) ? prev[j - 1] + 1 : Math.max(prev[j], cur[j - 1]);
      [prev, cur] = [cur, prev];
    }
    return prev[n];
  }

  // How well a cue phrase appears somewhere in the recent words: 0..1
  function cueScore(cue, heard) {
    const L = cue.length;
    if (!L || heard.length < Math.min(L, 2)) return 0;
    const span = L + 2; // allow up to two extra words inside the phrase
    let best = 0;
    for (let s = 0; s <= Math.max(0, heard.length - Math.min(L, heard.length)); s++) {
      const r = lcs(cue, heard.slice(s, s + span)) / L;
      if (r > best) best = r;
      if (best === 1) break;
    }
    if (L <= 3 && best < 1) return 0;          // short phrases must match exactly
    const lengthFactor = L >= 4 ? 1 : L === 3 ? 0.9 : 0.88; // short phrases are weaker proof
    return best * lengthFactor;
  }

  function create(opts) {
    const order = opts.order;                  // section ids in liturgy order
    const cues = {};
    for (const id of order) cues[id] = (opts.cues[id] || []).map(tokens).filter(c => c.length >= 2);
    const cfg = Object.assign({
      threshold: 0.85,        // move only at or above this
      skipThreshold: 0.92,    // needed to skip over a section
      maxAhead: 3,            // never look further ahead than this
      windowWords: 90,        // how many recent words are kept (pieces overlap, so words repeat)
      holdSections: { sermon: 180 }, // seconds to hold steady before leaving. Words heard while holding are not kept (a sermon can quote any prayer).
      startIndex: -1,         // -1 = liturgy not started yet
      locate: false,          // true: before the first match, look at EVERY section (joining mid-liturgy)
      farSkip: false,         // true: after that, may also jump over skipped parts to ANY later section it clearly hears
      notForLocating: []      // sections whose words are also said elsewhere; never used to find our place
    }, opts.config || {});

    let index = cfg.startIndex, heard = [], enteredAt = 0, seq = 0;
    const log = [];

    function feed(text, t) {
      t = typeof t === 'number' ? t : Date.now() / 1000;
      heard = heard.concat(tokens(text)).slice(-cfg.windowWords);
      const curId = index >= 0 ? order[index] : null;
      const hold = curId && cfg.holdSections[curId];
      const holding = !!hold && (t - enteredAt) < hold;
      if (holding) heard = [];

      let best = null;
      const locating = cfg.locate && index < 0;
      const ahead = (locating || cfg.farSkip) ? order.length : cfg.maxAhead;
      for (let step = 1; step <= ahead && index + step < order.length; step++) {
        const id = order[index + step];
        if ((locating || step > cfg.maxAhead) && cfg.notForLocating.indexOf(id) >= 0) continue;
        let top = 0, second = 0, topCue = '';
        for (const c of cues[id]) {
          const s = cueScore(c, heard);
          if (s > top) { second = top; top = s; topCue = c.join(' '); } else if (s > second) second = s;
        }
        let conf = top;
        if (top >= 0.7 && second >= 0.7) conf = Math.min(1, top + 0.1); // two phrases agree
        if (!best || conf > best.confidence) best = { id, step, confidence: conf, cue: topCue };
      }

      let decision = 'stay', reason = 'nothing matched';
      if (best && best.confidence > 0) {
        const need = best.step > 1 ? cfg.skipThreshold : cfg.threshold;
        if (holding) reason = 'holding steady in ' + curId;
        else if (best.confidence < need) reason = 'not sure enough (' + best.confidence.toFixed(2) + ' < ' + need + ')';
        else { decision = 'move'; reason = 'heard "' + best.cue + '"'; }
      }
      const entry = { t, text, decision, reason, from: curId, to: decision === 'move' ? best.id : curId,
                      confidence: best ? +best.confidence.toFixed(2) : 0 };
      log.push(entry);
      if (decision === 'move') {
        index += best.step; enteredAt = t; heard = []; seq++;
        return { moved: true, section: best.id, index, seq, confidence: entry.confidence, time: t, reason };
      }
      return { moved: false, section: curId, index, seq, confidence: entry.confidence, time: t, reason };
    }

    // Servant override (manual control always wins)
    function jump(i, t) { index = Math.max(-1, Math.min(order.length - 1, i)); heard = []; enteredAt = typeof t === 'number' ? t : Date.now() / 1000; seq++; return index; }

    return { feed, jump, log, get index() { return index; }, get section() { return index >= 0 ? order[index] : null; } };
  }

  return { create, tokens, cueScore };
});
