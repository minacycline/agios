// Run: node listener/test_tracker.js   (pretend transcript only, not real audio)
const T = require('./tracker.js'), fs = require('fs'), path = require('path');
const order = JSON.parse(fs.readFileSync(path.join(__dirname, '../content/sections.json'))).sections.map(s => s.id);
const cues = JSON.parse(fs.readFileSync(path.join(__dirname, 'cues.json'))).cues;
const demo = JSON.parse(fs.readFileSync(path.join(__dirname, 'demo_transcript.json'))).lines;
const tr = T.create({ order, cues });
const visited = [];
for (const l of demo) { const r = tr.feed(l.text, l.t); if (r.moved) visited.push(r.section); console.log(String(l.t).padStart(5), r.moved ? 'MOVE -> ' + r.section + ' (' + r.confidence + ')' : 'stay   ' + (r.section || '-') + '  [' + r.reason + ']'); }
const ok = JSON.stringify(visited) === JSON.stringify(order);
console.log('\nvisited', visited.length, 'of', order.length, 'in order:', ok);
// Never backward, never more than maxAhead
let prev = -1, wrong = 0; for (const v of visited) { const i = order.indexOf(v); if (i <= prev) wrong++; prev = i; }
console.log('backward moves:', wrong);
process.exit(ok && !wrong ? 0 : 1);
