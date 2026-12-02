// Agios listener, deciding part. Reads heard text (one JSON line each:
// {"t": seconds, "text": "..."}) and prints where the liturgy is.
//   python listen.py | node run.js
// Every decision is written to listener/logs/ (text only, never audio).
// Sending the position to the kids' devices comes with the relay (not built yet).
const T = require('./tracker.js'), fs = require('fs'), path = require('path'), readline = require('readline');
const order = JSON.parse(fs.readFileSync(path.join(__dirname, '../content/sections.json'))).sections.map(s => s.id);
const cues = JSON.parse(fs.readFileSync(path.join(__dirname, 'cues.json'))).cues;
const tr = T.create({ order, cues });
fs.mkdirSync(path.join(__dirname, 'logs'), { recursive: true });
const log = fs.createWriteStream(path.join(__dirname, 'logs', 'decisions-' + new Date().toISOString().slice(0, 10) + '.log'), { flags: 'a' });
readline.createInterface({ input: process.stdin }).on('line', line => {
  let m; try { m = JSON.parse(line); } catch (e) { return; }
  const r = tr.feed(m.text, m.t);
  log.write(JSON.stringify(Object.assign({ heard: m.text }, r)) + '\n');
  if (r.moved) console.log(JSON.stringify({ section: r.section, seq: r.seq, confidence: r.confidence, time: r.time }));
});
