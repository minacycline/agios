// Run: node listener/test_tracker.js   (pretend transcript only, not real audio)
const T = require('./tracker.js'), fs = require('fs'), path = require('path');
const cues = JSON.parse(fs.readFileSync(path.join(__dirname, 'cues.json'))).cues;
// Only stops with hearing phrases can be heard (the app skips the others, like the getting-ready and thinking stops).
const order = JSON.parse(fs.readFileSync(path.join(__dirname, '../content/sections.json'))).sections.map(s => s.id).filter(id => (cues[id] || []).length);
const demo = JSON.parse(fs.readFileSync(path.join(__dirname, 'demo_transcript.json'))).lines;
const tr = T.create({ order, cues });
const visited = [];
for (const l of demo) { const r = tr.feed(l.text, l.t); if (r.moved) visited.push(r.section); console.log(String(l.t).padStart(5), r.moved ? 'MOVE -> ' + r.section + ' (' + r.confidence + ')' : 'stay   ' + (r.section || '-') + '  [' + r.reason + ']'); }
const ok = JSON.stringify(visited) === JSON.stringify(order);
console.log('\nvisited', visited.length, 'of', order.length, 'in order:', ok);
// Never backward, never more than maxAhead
let prev = -1, wrong = 0; for (const v of visited) { const i = order.indexOf(v); if (i <= prev) wrong++; prev = i; }
console.log('backward moves:', wrong);
// Locate mode: joining in the middle
const nl = JSON.parse(fs.readFileSync(path.join(__dirname, 'cues.json'))).not_for_locating;
const a = T.create({ order, cues, config: { locate: true, notForLocating: nl } });
const r1 = a.feed('our father who art in heaven hallowed be thy name', 0);      // said in many places: must NOT locate
const r2 = a.feed('greet one another with a holy kiss', 10);                     // clear: must locate
const r3 = a.feed('lift up your hearts we have them with the lord', 60);
const locOk = !r1.moved && r2.moved && r2.section === 'reconciliation' && r3.section === 'anaphora';
console.log('locate mode: our father ignored:', !r1.moved, '| found', r2.section, '| then', r3.section);
// Far skip: the priest skips parts; go straight to the part that is clearly heard
const b = T.create({ order, cues, config: { locate: true, farSkip: true, notForLocating: nl } });
b.feed('paul a servant of jesus christ called to be an apostle', 0);
const s1 = b.feed('our father who art in heaven hallowed be thy name', 30);              // far away and said in many places: stay
const s2 = b.feed('stand in the fear of god let us hear the holy gospel', 60);            // skips 4 parts
const s3 = b.feed('take eat of it all of you for this is my body', 900);                  // skips again
const skipOk = !s1.moved && s2.section === 'gospel' && s3.section === 'institution';
console.log('far skip: stayed on our father:', !s1.moved, '| jumped to', s2.section, '| then', s3.section);
// The pretend liturgy must still pass with far skip on
const c2 = T.create({ order, cues, config: { locate: true, farSkip: true, notForLocating: nl } }); const v2 = [];
for (const l of demo) { const r = c2.feed(l.text, l.t); if (r.moved) v2.push(r.section); }
const demoOk = JSON.stringify(v2) === JSON.stringify(order);
console.log('pretend liturgy with far skip on, all 20 in order:', demoOk);
// Small hearing mistakes and old spellings must still match
const f = T.create({ order, cues, config: { locate: true, farSkip: true, notForLocating: nl } });
const f1 = f.feed('great one another with a holly kiss', 0);
const f2 = f.feed('lift up your heart we have them with the lord', 30);
const f3 = f.feed('thank you for watching', 60);                                    // a common Whisper mistake on silence: must stay
const fuzzOk = f1.section === 'reconciliation' && f2.section === 'anaphora' && !f3.moved;
console.log('small mistakes:', f1.section, '|', f2.section, '| stays on nonsense:', !f3.moved);

// Arabic: the tracker reads Arabic words, with different spellings counted as the same
{
  const T = require('./tracker.js'), c = require('./cues.json');
  const order = Object.keys(c.cues), all = {}; for (const k of order) all[k] = c.cues[k].concat(c.cues_ar[k] || []);
  const tr = T.create({ order, cues: all, config: { locate: true, farSkip: true, notForLocating: c.not_for_locating } });
  const a = tr.feed('فَصْلٌ مِنْ أعمال آبائِنا الرُّسُل الأطهار', 1).section;
  const b = tr.feed('قُدّوسُ اللّه قدّوس القوي قدّوس الحيّ الذى لا يموت', 2).section;
  const n = tr.feed('كلام عادي لا علاقة له بالقداس', 3).section;
  const e = tr.feed('Stand in the fear of God. Let us hear the holy gospel', 4).section;
  const ok = a === 'acts' && b === 'trisagion' && n === 'trisagion' && e === 'gospel';
  console.log('arabic: acts, trisagion, stays on other words, then English gospel:', ok, '|', a, b, n, e);
  global.arOk = ok;
}
process.exit(ok && !wrong && locOk && skipOk && demoOk && fuzzOk && global.arOk ? 0 : 1);

