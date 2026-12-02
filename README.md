# Agios

**Walk the Divine Liturgy with Kiro and Demi.**

Agios is an iPad and iPhone app for children ages 7 to 12 at St. George Coptic Orthodox Church, Norristown, PA. It follows the Divine Liturgy of St. Basil live in church. Two cartoon guides, Kiro and Demi, walk a path through the liturgy, explain each part in one short sentence, and tell the child what to do.

- Start button: "Hineni! Here I am"
- Every line a child sees or hears is approved by Abouna first.
- No accounts, no tracking, no ads, no live AI text.

## The plan

[BUILD.md](BUILD.md) is the full plan. Read it before writing any code.
[ESTIMATE.md](ESTIMATE.md) is the time estimate.

## Folders

| Folder | What goes there |
|---|---|
| research/ | Diocese liturgy research, sources, permission email draft |
| content/ | sections.json, pronunciation.json, approval_sheet.csv |
| design/ | Character art and design references |
| web/ | The web app, version 1 (link, add to Home Screen) |
| ios/ | Later native SwiftUI app (empty for now) |
| listener/ | Whisper listener, phrase matcher, sequence tracker, test runner |
| relay/ | Local Wi-Fi relay and Cloudflare Worker backup |
| docs/ | iPad setup, privacy, servant guide |

Live test link: https://minacycline.github.io/agios/
