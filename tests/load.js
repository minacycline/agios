// Load check for the church link, on this computer only (start the relay first: cd relay && npx wrangler dev --local --port 8797).
// Use: node tests/load.js [devices in one big church] [number of small churches] [devices in each small church]
const BASE = process.env.RELAY || 'http://localhost:8797', WS = BASE.replace(/^http/, 'ws');
const big = +process.argv[2] || 450, small = +process.argv[3] || 40, per = +process.argv[4] || 10;
const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', code = () => Array.from({ length: 6 }, () => ABC[Math.floor(Math.random() * 32)]).join('');
const sleep = ms => new Promise(r => setTimeout(r, ms));
let place = 0;
async function church(n) {
  const c = code(), r = await fetch(BASE + '/room/' + c + '/create', { method: 'POST', headers: { 'CF-Connecting-IP': '10.9.' + (place >> 8) + '.' + (place++ & 255) }, body: JSON.stringify({ pass: '246810' }) });
  if (!r.ok) throw new Error('could not make a church: ' + r.status);
  const kids = []; let open = 0, refused = 0;
  await Promise.all(Array.from({ length: n }, () => new Promise(res => { const w = new WebSocket(WS + '/room/' + c + '/ws'); w.got = []; w.onopen = () => { open++; res(); }; w.onerror = () => { refused++; res(); }; w.onmessage = e => { const m = JSON.parse(e.data); if (m.t === 'state') w.got.push([m.stop, performance.now()]); }; kids.push(w); })));
  const sv = new WebSocket(WS + '/room/' + c + '/ws'); await new Promise(res => { sv.onopen = res; }); sv.send(JSON.stringify({ t: 'auth', code: c, pass: '246810' })); await sleep(300);
  return { c, kids, sv, open, refused };
}
async function tap(ch, stop) {
  const t0 = performance.now(); ch.sv.send(JSON.stringify({ t: 'set', stop })); await sleep(1500);
  const times = ch.kids.filter(w => w.readyState === 1).map(w => (w.got.find(g => g[0] === stop) || [0, NaN])[1] - t0);
  const got = times.filter(t => !isNaN(t)).sort((a, b) => a - b);
  return { reached: got.length, of: times.length, slowestMs: got.length ? Math.round(got[got.length - 1]) : null, middleMs: got.length ? Math.round(got[got.length >> 1]) : null };
}
(async () => {
  const one = await church(big);
  console.log('One big church: asked for ' + big + ' devices, connected ' + one.open + ', refused ' + one.refused + ' (the room limit is 500)');
  for (const stop of [3, 4, 5]) console.log('  servant tap to stop ' + stop + ':', JSON.stringify(await tap(one, stop)));
  const many = []; for (let i = 0; i < small; i++) many.push(await church(per));
  const all = await Promise.all(many.map((ch, i) => tap(ch, 7 + (i % 5))));
  const wrong = many.filter((ch, i) => ch.kids.some(w => w.got.some(g => g[0] > 0 && g[0] !== 7 + (i % 5)))).length;
  console.log(small + ' small churches of ' + per + ' devices, all servants tapping at the same moment: reached ' + all.reduce((a, r) => a + r.reached, 0) + ' of ' + all.reduce((a, r) => a + r.of, 0) + ' devices, slowest ' + Math.max(...all.map(r => r.slowestMs)) + ' ms, churches that got another church\'s stop: ' + wrong);
  process.exit(0);
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
