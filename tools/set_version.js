// One place for the version number. Use: node tools/set_version.js 0.21
// Writes it into web/sw.js (offline keeper) and web/index.html (shown in the test report).
const fs = require('fs'), path = require('path'), v = process.argv[2];
if (!/^\d+\.\d+(\.\d+)?$/.test(v || '')) { console.error('Use: node tools/set_version.js 0.21'); process.exit(1); }
const root = path.join(__dirname, '..');
const edit = (f, re, to) => { const p = path.join(root, f), s = fs.readFileSync(p, 'utf8'); if (!re.test(s)) { console.error('Version line not found in ' + f); process.exit(1); } fs.writeFileSync(p, s.replace(re, to)); };
edit('web/sw.js', /const CACHE = 'agios-web-[^']+'/, "const CACHE = 'agios-web-" + v + "'");
edit('web/index.html', /<meta name="build" content="agios-web-[^"]+">/, '<meta name="build" content="agios-web-' + v + '">');
console.log('Version is now agios-web-' + v);
