// Release check (BUILD.md, hard rule 2): nothing reaches a child that Abouna has not approved.
// Run: node tools/release_check.js    It fails (exit code 1) if any line is not APPROVED.
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const d = JSON.parse(fs.readFileSync(path.join(root, 'content/sections.json'), 'utf8'));
const extra = JSON.parse(fs.readFileSync(path.join(root, 'content/other_lines.json'), 'utf8'));
const bad = d.sections.filter(s => s.approval !== 'APPROVED').map(s => 'stop ' + s.order + ' ' + s.path_stop + ' (' + s.approval + ')')
  .concat(extra.lines.filter(o => o.approval !== 'APPROVED').map(o => 'other: ' + o.id + ' (' + o.approval + ')'));
const total = d.sections.length + extra.lines.length;
if (bad.length) { console.log('NOT READY FOR RELEASE. ' + bad.length + ' of ' + total + ' are not approved:'); bad.forEach(b => console.log('  - ' + b)); process.exit(1); }
console.log('Ready: all ' + total + ' are APPROVED.');
