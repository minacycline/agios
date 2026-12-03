// Builds content/approval_sheet.csv from content/sections.json, so Abouna can review every line a child sees.
// Run: node tools/make_approval_sheet.js
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const d = JSON.parse(fs.readFileSync(path.join(root, 'content/sections.json'), 'utf8'));
const extra = JSON.parse(fs.readFileSync(path.join(root, 'content/other_lines.json'), 'utf8'));
const q = v => '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"';
const rows = [['Number', 'Part', 'Stop name', 'Kiro line', 'Demi line', 'Look up', 'Your turn or Think about', 'Say it with me', 'How to say it', 'Meaning', 'Posture', 'Did you know', 'Did you know source', 'Checked against the Diocese', 'Not in the Diocese pages (please check)', 'Status', "Abouna's notes"]];
for (const s of d.sections) rows.push([s.order, s.id, s.path_stop, s.kiro_line, s.demi_line, s.look_up, s.think_about || s.your_turn,
  s.say_it_with_me ? s.say_it_with_me.text : '', s.say_it_with_me ? s.say_it_with_me.sound : '', s.say_it_with_me ? s.say_it_with_me.meaning : '', s.posture, s.did_you_know ? s.did_you_know.text : '', s.did_you_know ? s.did_you_know.source : '', ((s.checked || {}).confirmed_by_diocese || []).join('; '), ((s.checked || {}).not_in_diocese_pages || []).join('; ') + (s.ask_abouna ? ' QUESTION: ' + s.ask_abouna : ''), s.approval, '']);
rows.push([]); rows.push(['', 'OTHER WORDS ON SCREEN', 'Where', 'Words', '', '', '', '', '', '', '', '', '', '', '', 'Status', "Abouna's notes"]);
for (const o of extra.lines) rows.push(['', o.id, o.where, o.text, '', '', '', '', '', '', '', '', '', '', '', o.approval, '']);
fs.writeFileSync(path.join(root, 'content/approval_sheet.csv'), rows.map(r => r.map(q).join(',')).join('\n') + '\n');
console.log('Wrote content/approval_sheet.csv:', d.sections.length, 'stops and', extra.lines.length, 'other lines');
