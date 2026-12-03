# Agios: Time Estimate

Written 2026-12-02 by Claude, before any app code. Updated the same day after Mina decided version 1 is a web app (a link, like his translator app), not a native app. Mina reviews this first.

**Correction:** the first version of this file assumed a native SwiftUI app. Its biggest risk (no Mac to build on), the Apple Developer account and TestFlight steps no longer apply to version 1. They are removed below.

**Update 2026-12-02 (later):** Mina changed the order. The journey screen and the listener now come first, and voice comes last. The hour ranges per phase below are unchanged; only the order changed. Built so far: Start screen, journey screen (draft words), listener logic tested on a pretend transcript only. The repo is public and the app is live at https://minacycline.github.io/agios/ .

**Update 2026-12-02 (end of day), version 0.15.** What exists now: start, pick your guide, journey with road map and stop pictures, on-device listening, practice at home, grown-up area with one PIN (servant controls and Parents' page), end screen, offline support, approval sheet and release check, privacy, servant and iPad guides, draft permission email. I did not track my working hours, so I cannot give a measured number for time spent. What is left, in my judgment: voice (phase 8, waits on Abouna's approval and Mina's choice of voice service), home extras and seasons (phase 9), wheelchair option (part of phase 3), kids test and device tests (phase 10). Phase 7 (relay) is not needed in version 1 because each device listens by itself. The biggest open risk is unchanged: the hearing has only been tested on one public English recording fed in as a file, not with a microphone in a church.

## How to read these numbers

- **Working time** = hours of my own work in chat sessions. These are my judgment, not measurements, so each is a range.
- **Calendar time** = how long a phase really takes, counting waits on Mina, Abouna and the Diocese.
- I only work while a chat session is open. Gaps between sessions add to calendar time.
- Dates are proposals for you to accept or change, not promises.

## 1. Each phase

| # | Phase | My working time | Calendar time | Waits on |
|---|---|---|---|---|
| 1 | Research: liturgy map, structure file, seasons, permission email draft | 6 to 12 h | 3 to 7 days | Mina sends the email; Abouna answers flagged questions |
| 2 | Web app skeleton and design system | 6 to 12 h | about 1 week | Nothing (started 2026-12-02) |
| 3 | Characters: Kiro and Demi, every option, poses, animations | 25 to 50 h | 2 to 4 weeks | Mina approves looks in rounds |
| 4 | Journey screen and servant manual control, including the device link | 15 to 25 h | 1 to 2 weeks | A test at church on the real devices |
| 5 | Kid content: all lines, approval sheet | 10 to 20 h | 2 to 6 weeks | Abouna's approval (the long part) |
| 6 | Listener: Whisper, matcher, sequence tracker, tests | 30 to 60 h | 3 to 8 weeks | 2 or 3 liturgy recordings; listener laptop |
| 7 | Relay: make the device link sturdy (see change 1) | 6 to 12 h | 1 to 2 weeks | Church Wi-Fi tests on a Sunday |
| 8 | Voice: placeholder, then final kid voices | 8 to 16 h | 1 to 3 weeks after approval | Mina picks a voice by ear; approved lines |
| 9 | Home mode: Saturday preview, practice, saints, seasons | 15 to 25 h | 1 to 2 weeks | Abouna approves saints' stories |
| 10 | Polish, accessibility, privacy, kids test | 20 to 35 h | 2 to 4 weeks | One Sunday school session with 3 to 5 kids and parents |
| 11 | Release: publish the link, add to Home Screen on church devices | 2 to 4 h | a few days | Access to the church devices |

## 2. Totals

**First version kids can use in church (manual control, voice off):** phases 1, 2, 3, 4, 5 and 11.
- Working time: about 64 to 123 hours.
- Calendar time: about 5 to 9 weeks from your OK, if sessions follow soon after each other. Abouna's approval is the biggest unknown, and Kiahk and the Nativity feast (January 7) fall inside this window.

**Full version (adds listener, sturdier relay, final voices, home mode, polish):** all 11 phases.
- Working time: about 143 to 271 hours.
- Calendar time: about 3 to 6 months. Rough: most of it is waiting.

## 3. What I need from you, and by when

| Phase | What I need from you | By |
|---|---|---|
| Now | GitHub access so I can push | Dec 4 |
| Later | A hosting choice for the live link (not needed until there is something to open on a device) | before the first church test |
| 1 | Send the Diocese permission email (I draft it). Bring Abouna the flagged research items. | Dec 9 |
| 3 | Look at character rounds and say yes or what to change (about 3 rounds). | as each round arrives |
| 4 | How many church iPads and iPhones, and 30 minutes to test at church. | Dec 20 |
| 5 | Give the approval sheet to Abouna; bring back his answers, plus the sash question and icon use. | Jan 2027 (his pace) |
| 6 | 2 or 3 full St. Basil liturgy recordings from church, and the listener laptop. | early Jan 2027 |
| 7 | A Sunday test on church Wi-Fi. | when phase 7 is ready |
| 8 | Listen to kid voice trials and pick one. Confirm each name's pronunciation. | after Abouna approves lines |
| 10 | Set up one Sunday school test with 3 to 5 kids and parents. | when phase 10 is ready |
| 11 | Access to the church devices to add the app and set up Guided Access. | release week |

## 4. Biggest risks, ranked

1. **The listener may not reach "zero wrong moves" for every part.** Coptic hymns, mixed languages and church sound make some sections hard. Plan: auto-move only on strong signals; any section it cannot do reliably stays manual. The servant screen always works.
2. **Abouna's approval takes longer than planned,** especially in Kiahk and Nativity. Plan: small batches, core sections first.
3. **Church Wi-Fi is weak, and a web app cannot talk to a laptop on local Wi-Fi as easily as a native app** (see change 1). Plan: start with a free Cloudflare server in the middle, which needs internet but is proven in your translator app. If church Wi-Fi drops, each device stays on its current screen and the servant can keep going when it returns.
4. **Web app limits on iPhone and iPad.** Things I expect to work: offline after first open, Home Screen icon, full screen, Guided Access. Things that may not: the soft haptic tap on section change (as far as I know Safari on iPhone does not offer it; I will test and tell you). Stored files can be cleared by iOS if a device runs low on space or the app is not opened for a long time; the app re-downloads them when online.
5. **The Diocese does not answer or says no.** Plan: the app never needs their text; only content/official_text.json waits.
6. **Character art.** The hardest creative part. Plan: one base Kiro and one base Demi first, your yes, then the options.
7. **Screenshots are from a browser, not a real iPhone.** I can make the four-view screenshots here with a desktop browser set to iPhone and iPad sizes. Small differences on real Safari are possible, so a quick check on a real device at each milestone is still needed.
8. **Kid voice service terms or quality.** Plan: read each service's terms before you pay; the built-in device voice is the placeholder.
9. **Gaps between sessions.** Plan: a short status at the top of each phase so any new chat picks up fast.

## 5. Things in the plan I think are wrong, unclear or worth changing

BUILD.md now records your two decisions (web app first; one PIN for servant and parents). These are still open for you:

Note (2026-12-02): Mina said build the app itself first. Nothing in version 1 needs Cloudflare yet. Items 1 and 2 matter only when the servant screen is built (phase 4) and when the app gets a live link.

1. **Device link for the web app.** BUILD.md's first choice (laptop serves the devices over local Wi-Fi, found with Bonjour) is hard for a web app: a secure web page is not allowed to connect to a plain local address, and web pages cannot use Bonjour. I suggest: the Cloudflare server is the first choice for version 1, and a local-only option is tested in phase 7. Servant control needs this link already in phase 4.
2. **Hosting a private repo as a link.** GitHub Pages (what your translator app uses) only works for public repos on a free GitHub account. Options: keep the repo private and host the link on Cloudflare Pages (free, from a private repo), or make the repo public. I recommend Cloudflare Pages.
3. **Speech-matching phrases and copyright.** Build the listener's phrase list from what Whisper hears in your own church recordings instead of the Diocese's text.
4. **One source of truth for approval.** Make approval_sheet.csv from sections.json for Abouna and copy his answers back with a script, so the two never drift.
5. **Animation tool.** Draw Kiro and Demi as web vector art (SVG) built from layers, so skin tone, outfit, hair, glasses and wheelchair swap live from one drawing. No Lottie or Rive needed. The same art can be reused if a native app comes later.
6. **The fractions app has only one fraction so far** (the Standard Basilian Fraction, marked as a sample). The Fraction stop can use one general kid line that fits any fraction.
7. **Coptic parts.** Your recordings will show how many sections are mostly Coptic or sung; those may stay manual. I cannot say how many until I hear them.

Sources: GitHub Docs, "About GitHub's plans" and "GitHub Pages limits" (Pages on free accounts is public repos only); Cloudflare Pages pricing and limits pages (free plan, 500 builds a month). Checked 2026-12-02.
