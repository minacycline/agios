# Agios

**Walk the Divine Liturgy with Kiro and Demi.**

Agios is an iPad and iPhone app for children ages 7 to 12 in the Coptic Orthodox Church. It follows the Divine Liturgy of St. Basil live in church. Two cartoon guides, Kiro and Demi, walk a path through the liturgy, explain each part in one short sentence, and tell the child what to do.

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
| content/ | sections.json, other_lines.json, pronunciation.json, approval_sheet.csv |
| design/ | Character art and design references |
| web/ | The web app, version 1 (link, add to Home Screen) |
| ios/ | Later native SwiftUI app (empty for now) |
| listener/ | Whisper listener, phrase matcher, sequence tracker, test runner |
| relay/ | Local Wi-Fi relay and Cloudflare Worker backup |
| docs/ | iPad setup, privacy, servant guide |
| tools/ | approval sheet builder and release check |

Live test link: https://minacycline.github.io/agios/

## Where things stand (2026-12-02, version 0.19, a test version)

Built: start screen, pick your guide, the journey as a bus ride (5 bus stops, 30 small stops, see BUILD.md 2026-12-09 and 2026-12-24), listening on the device (English, spoken parts), practice at home, a grown-up area behind one PIN (servant controls and Parents' page), a wheelchair option for both guides, a Dim look, end screen, works offline after the first open.

Not built yet: voice, seasonal changes, saints' stories and Saturday preview, the guides' one-time hello lines, shared control of many devices.

Not yet done by people: Abouna's approval of every line (content/approval_sheet.csv), the Diocese's permission (research/permission_request.md is a draft for Mina to send), a test with a real microphone in church, a test on iPhone and iPad.

## Handy commands

- `node listener/test_tracker.js` checks the place-finding logic on a pretend transcript.
- `node tools/make_approval_sheet.js` rebuilds the sheet for Abouna from content/sections.json.
- `node tools/release_check.js` fails until every line is APPROVED.
