AGIOS FULL BUILD INSTRUCTIONS
======================================
Owner: Mina Yacoub. GitHub: minacycline. Repo: agios.
Church: Coptic Orthodox Church (2026-12-02: Mina said not to name a specific church anywhere).
Read all of this before writing any code.

CHANGES DECIDED BY MINA (these override the text below where they differ)
- 2026-12-25 (0.39): Mina said yes to making the sideways map scroll. When the whole map would draw smaller than 0.78 screen pixels per map unit, it now keeps that size and scrolls up and down (never sideways), opens at the current stop, keeps a tapped stop in view, and fades at the bottom edge. This also covers small upright phones. Upright, a bus stop with more than 6 small stops now takes two rows (bus stops 3 and 4). On a phone held sideways the name, Ride there and Back to the stop share one row. Smallest finger target measured in Chromium: 47x47 px at 844x340 (was 23x23), 47x47 at 375x553 (was 28x37), 48x48 at 390x760. The ride animation still shows the whole map. Tested: tests/easy.py (39 checks, includes a simulated finger swipe). NOT tested: a real iPhone or iPad.
- 2026-12-24 (0.38): the map, two follow-ups Mina said yes to. (1) Tapping a stop on the map now shows its name first ("23. The Holy Spirit Comes") with a gold "Ride there" button beside "Back to the stop"; a second tap on the same stop also rides. This is the same at home and in the servant's Jump. Children still cannot move the journey from the map while the device listens. (2) On an upright phone a bus stop with more than 7 small stops (bus stop 4, ten stops) takes two rows of the road, so no stop is narrow: measured at 390x760 the smallest finger target is 41 px wide and 54 px tall (it was 27 px wide). Measured smaller on short screens because the whole map shrinks to fit: 28x37 px at 375x553 and 23x23 px on a phone held sideways (844x340); the sideways size was not measured before this change. The hint now reads "Tap a stop to see its name". Tested: tests/easy.py (21 checks), tests/flows.py updated for the two-step tap. NOT tested: a real iPhone or iPad.
- 2026-12-24 (0.37): easier ride and kid friendly (Mina chose all eight from a list after Claude walked the app at iPhone size). EASIER RIDE: (1) Next is one wide button with the word Next (it was two 54 px arrows); gold at home, calm navy in church. (2) Faster Next: the whole map ride plays only when the bus reaches a new bus stop or jumps far; one step inside the same bus stop opens at once (measured on the test computer: 0.1 s, it was 2.1 s). (3) "Stop 3 of 30" with one bar per bus stop replaces the 29 tiny dots. (4) The map could already be tapped at home (Claude said it could not: that was wrong); now it says "Tap a stop to ride there" and each stop has a taller finger target (54 px tall; the 10 stops of bus stop 4 are still only 27 px wide on a 390 px phone). KID FRIENDLY: (5) every guide line of 16 words or more was rewritten shorter: longest is now 16 words, average 13.3 (it was up to 22, average 14.9). Claude's wording, DRAFT. (6) A small Stand / Sit / Kneel / Bow picture on the Your turn card, from the "posture" each stop already had. (7) Read to me (speaker button, Practice at home only, never in church): the phone's own free voice reads the line, Look up and Your turn; tap again to stop. It is not a child's voice and differs per device. NOT heard by Claude on any device. (8) New first stop "Why We Come" (Mina's 2026-12-15 idea), so the ride has 30 small stops: Jesus said "this do in remembrance of me" (Luke 22:19, King James) so we keep doing it. Fact check: the sources read say the "keep on doing" sense comes from the verb "do" (present imperative), and that the Greek word for remembrance (anamnesis) means remembrance or memorial and more than thinking back; links are in the stop's sources and a question for Abouna is in the approval sheet. Children see only Bible verses (Did you know: 1 Corinthians 11:26). ALSO: on tall phones the empty room above the picture is used for bigger words (21 px, it was 18); the Did you know button is 40 px tall on phones (it was 30); the "ready heart" stop shows the church front instead of Abouna's back. Tested: tests/easy.py (17 checks) plus all older tests. NOT tested: a real iPhone or iPad, the TV, the real voice. All new words are DRAFT until Abouna approves.
- 2026-12-09 (0.36): the journey is a BUS RIDE with 5 bus stops (Mina: "Perfect"). 1 Getting Ready (ticket = a ready heart, Vespers, Matins, Agpeya hours), 2 The Lamb (choosing the Lamb, around the altar, Thanksgiving, God's Gift Circle), 3 God Speaks (Pauline, Catholic, Acts/Praxis, Synaxarium, Agios, Psalm and Gospel, Sermon), 4 Lift Up Your Hearts (Litanies, Creed, Make Peace, Lift up your hearts, With the Angels, Last Supper, Holy Spirit, Remembering, Fraction, I Believe), 5 Eyes Opened (Communion with Psalm 150, the angel flies up, blessed bread, Run and Tell). 29 small stops in all. content/sections.json has a "stations" list and each stop a "station" number. The map is one road with 5 bus stop signs; the marker is a bus with the guide in the window; bus stop 4 rides through clouds (the road goes up). The journey screen shows "Bus Stop N: name" above the stop name, and the dots are grouped by bus stop. Mina's corrections built in: "We offer unto You from what is Yours" is something we THINK about at the Lamb (said later, after the words of the Last Supper); bread and wine become the Body and Blood; Anaphora = "carrying up"; Make Peace comes before Lift up your hearts; "I believe" is the Confession before Communion; Emmaus: hearts burned on the road (Sermon), eyes opened at the breaking of the bread (Run and Tell); the Lamb is lifted over Abouna's head during the procession (S3), so that moment lives at bus stop 2. Each guide line stands alone (a child who picked one guide sees only that guide's line). "Did you know" may now also be a Bible verse (King James Version, public domain). The hearing only follows stops that have hearing phrases (the getting-ready and thinking stops are reached with Next); "Holy, Holy, Holy" phrases moved to the new With the Angels stop. No stamps or badges (2026-12-03 rule kept). All new words are DRAFT until Abouna approves them; open questions are in the approval sheet.
- 2026-12-02: Version 1 is a web app, not a native app. Mina sends a link (like his church translator app); it opens in Safari or Chrome and can be added to the Home Screen like an app. If Agios succeeds, a native SwiftUI app comes later. Everything else in this plan still applies to the web app.
- 2026-12-02: One PIN opens both the servant screen and the Parents' page.
- 2026-12-02: The repo is public (not private), so the app has a free live link like the translator: https://minacycline.github.io/agios/ . Still never commit passwords, keys or liturgy recordings.
- 2026-12-02: The device itself listens (free Whisper in the browser). When the journey opens it starts listening with no button, goes straight to the part it hears, keeps following, and skips over parts the priest skips. Nobody has to move it by hand; Back and Next stay as the backup. This replaces "no microphone use on the devices" in Section 10 for version 1. Sound is turned into text on the device and is never recorded or sent anywhere.
- 2026-12-03: The guide (Kiro, Demi or both) is picked one time only and kept on the device. "Change my guide" is in the grown-up area. "Reset this device" forgets it. This replaces the old shared iPad rule that forgot it after every Liturgy.
- 2026-12-03: Servant control is the main way to follow the Liturgy (Mina: "servant can control may be best"). Hearing stays as an optional helper. Built as the church link: relay/ (Cloudflare Worker, free plan), web/relay.js, one room per church code so many churches can use it. No accounts. Off until web/config.js has the relay address.
- 2026-12-03: Tests live in tests/ and run by themselves on every change (.github/workflows/check.yml). The version number is set in one place: node tools/set_version.js X.Y
- 2026-12-03: Sunday workflow (Mina chose all five): servant remote screen (web/remote.js), printed door sign with QR, all servants see live counts and each other's taps, a nudge after 15 minutes with no tap, and a one-time "join your church?" question on first open. The servant code replaces the PIN on a servant's device.
- 2026-12-04 (0.34): richer animation (Mina: "so much better", "start with map then zoom"). Opening the journey shows the whole map ("Our journey"), the guide walks to the stop, then the camera zooms into that stop and the stop opens out of it. Every Next does the same: whole map, walk, zoom in. New church backdrop behind the guide: an arch with a lit window, two candles that flicker, slow golden light motes (fewer and slower in church and at holy moments). The stop name pops in and a gold ring blooms where the guide lands. Taps go through the map while it moves. Reduce Motion turns it all off. Tested in tests/fit.py (opening check, all 20 stops still fit on iPhone).
- 2026-12-04 (0.35): the film (Mina: show what is really happening, guides only narrate, great zooming and moving, objects too). Each of the 20 stops now shows a drawn scene (web/film/*.svg) in a 4:3 frame with a camera that zooms and pans (web/film.js: one camera path per stop). The guide is a small narrator in the corner. Holy moments (keep_still) show one still frame with no camera and no motion. The last stop plays three clips in order: paten on the head, water in the hands, sprinkling. The readings (Pauline, Catholic, Acts, Synaxarion) share one picture with different camera moves. The pictures are DRAFTS: Mina said the characters are not good yet and will correct or send his own; any picture can be swapped (svg, png or video) without code, see docs/ART.md. The scenes are made by the scripts kept in tools/art/ (python3 tools/art/export_film.py). No holy figures are drawn; icons are plain gold frames; no halo on the priest. The deacon (not the priest) holds the cross, candle and red veil at the Confession. If a picture cannot load, the old small gold picture shows. ?film=0 turns the film off (used by tests/anim.py). Tested in tests/film.py (10 checks) and tests/fit.py. NOT tested: a real iPhone or iPad, the TV, battery use. Abouna has not approved these pictures.
- 2026-12-03 (0.33): one church mode only (Mina chose to hide the church link). config.js AGIOS_RELAY is empty, so the "Join your church" first-open question, the Servant remote and Join buttons and the church link box are hidden. Nothing deleted: the Cloudflare relay still runs and the code and tests stay; put the address back in config.js to turn it on. Start screen now: Hineni! (church, one iPad on the TV) and Practice at home.
- 2026-12-03 (0.32): TV mode (Mina said yes). Grown-up area > "TV mode": hides the map button and makes the lock invisible (it still opens the PIN from the top left corner). Remembered on the device. Tested in tests/fit.py.
- 2026-12-03 (0.31): simplest church setup (Mina): one iPad mirrored to the TV, the servant taps Back and Next. Voice is off (config.js AGIOS_VOICE = false; ?voice=1 turns it on for testing): Hineni no longer listens or downloads the hearing model, the Start listening button and "Listen for" setting are hidden, church shows Back and Next. The iPad asks to stay awake while the journey is open in church. iPhone fit: smaller sizes when Safari leaves little height (portrait under 760 and 600 px, sideways under 420 px); measured: all 20 stops fit at 375x553, 390x664, 844x340 and 393x852 (tests/fit.py). Not tried: a real iPhone, a real Apple TV.
- 2026-12-03 (0.30): Arabic listening, as a test (Mina sang in English and Arabic and nothing moved). Facts found: the hearing model was English only (whisper-tiny.en) and the matcher threw away every Arabic letter, so Arabic could never work; English cues are only 1 to 10 short phrases per stop. Now: grown-up setting "Listen for": English only (default) or English and Arabic (test). The test uses whisper-base, pieces take turns Arabic then English (the model did not find the language by itself: Arabic came out as English), 8 second pieces, no word loops. Measured on the mini PC with 6 clips of clear read Arabic (FLEURS ar_eg): 59% of heard words right, about 3.9 s of work per 8 s of sound. Not measured: singing, a real church, phones. Arabic cue phrases (58) were written by Claude, not copied from the Diocese, and Mina checked them on 2026-12-03 (all right). The servant remote stays the reliable way in church.
- 2026-12-03 (0.29): moving pictures and a hello (Mina chose "both" and "calm in church"). Each stop shows its object picture larger beside the guide, moving gently (bread bobs, candle flickers, boat sails, globe turns, bread splits, door arrow). Holy moments (Gospel, Institution, Holy Spirit, Confession, Communion) stay still with a soft glow and no sparkles. The guide settles softly on arrival in church, hops at home; a waving guide waves (1 time in church, 3 at home); a short gold sparkle trail follows the walk (3 faint in church, 5 at home). Objects only, no holy figures. Phone setting "reduce motion" turns it all off. Test: tests/anim.py (14 checks, four screen sizes).
- 2026-12-03: "Did you know?" (Mina asked for cool facts): 16 stops have one true fact, each taken from a Southern Diocese page and named in the approval sheet. It opens only when the child taps it. No points, no badges. Stops with no sourced fact show no button (no guessing).
- 2026-12-03: Codes are short on purpose (Mina): church code 4 letters, servant code 4 numbers. The 5-tries lock protects the servant code.
- 2026-12-03: Built to scale to many churches: limit on new church links, old rooms clean themselves up, languages are a list (content/languages.json; add a language = one stops file plus one line), each church or family picks its language. Only English exists so far.
- 2026-12-02: New order of work: journey screen and the listener (hear the liturgy, find the part, move the journey) come first. Voice comes last; no voice for now.

- 2026-12-02: Kiro and Demi keep their current art style (Mina looked at three other styles and chose to keep it). Demi's head covering is drawn as a loose church veil, not a wrap around the face.
- 2026-12-02: The journey is a road map with all 20 stops and a small picture on each. The guide walks along the road to the stop the app hears.
- 2026-12-02 (built by Claude, for Mina to confirm): because each device listens by itself, there is no relay in version 1, so "reset all devices" became "Reset this device". Children cannot move the journey while it listens; grown-ups can, behind the PIN. "Practice at home" walks the path with arrows and no microphone.

STEP 0. BEFORE ANY CODE: WRITE YOUR TIME ESTIMATE
Create ESTIMATE.md and stop. Mina reviews it first. Include:
1. Every phase in Section 12 with an honest estimate in two forms: your own working time (hours), and calendar time (days or weeks) counting waits on Mina, Abouna and the Diocese.
2. The total for a first version kids can use in church, and the total for the full version.
3. What you need from Mina for each phase, and by what date.
4. Your biggest risks, ranked, with what you will do if each happens.
5. Anything in this plan you think is wrong, unclear or a bad idea. Say so plainly. Do not quietly change the plan.
Do not inflate or shrink numbers. If unsure, give a range and say why.

1. WHAT WE ARE BUILDING
Agios is an iPad and iPhone app that walks children ages 7 to 12 through the Coptic Orthodox Divine Liturgy (St. Basil) live, while it is happening.
- A computer in church listens to the liturgy and works out which part is happening now.
- The church iPads and iPhones move to that part on their own.
- Two cartoon guides, Kiro and Demi, walk a path through the liturgy and explain each part in one short, simple sentence, then tell the child what to do ("Stand up", "Make the sign of the cross", "Say: Amen!").
Tagline: "Walk the Divine Liturgy with Kiro and Demi."
Start button: "Hineni! Here I am" (Hebrew for "Here I am", the answer of Samuel, a child who served in the temple).
Parents' page verse: Proverbs 22:6, "Train up a child in the way he should go: and when he is old, he will not depart from it." (King James Version, public domain.)

HARD RULES (never break these)
1. No AI subscriptions while the app runs. Everything kids see and hear is made ahead of time and stored in the app. The only live part is speech recognition (Whisper), which runs free on the church computer.
2. Nothing reaches a child that a priest (Abouna) has not approved. No live AI text, ever.
3. Never guess. If the listener is not sure where the liturgy is, the screen stays where it is. A wrong jump is worse than a late one.
4. No cartoons of Christ, the Theotokos (St. Mary) or any saint. Only Kiro and Demi are cartoons. Holy figures appear only as real icons we have permission to use. If unsure, show no image.
5. Holy Communion is never a reward, checkmark, badge, score or "level complete". No points, streaks, badges or leaderboards anywhere.
6. No personal data on kids. No logins, names, accounts, tracking, analytics or ads.
7. Calm in church. Motion only when the liturgy moves to a new part. Nothing flashes or beeps. No sound unless the voice setting allows it.

2. RESEARCH FIRST: COPTIC ORTHODOX DIOCESE OF THE SOUTHERN UNITED STATES
The liturgy content must come from the Coptic Orthodox Diocese of the Southern United States (suscopts.org). The Diocese publishes official English, Arabic and Coptic liturgy texts in its app Coptic Reader (also at copticreader.org). Contact: copticreader@suscopts.org.

What to research: produce research/LITURGY_MAP.md and content/liturgy_structure.json for the Liturgy of St. Basil, in order:
- Every section from the Offering of the Lamb to the Dismissal, including the Liturgy of the Word (Pauline, Catholic Epistle, Acts, Synaxarion, Psalm, Gospel), the sermon, the Liturgy of the Faithful (Prayer of Reconciliation, Anaphora, Institution, Epiclesis, Commemoration, Fraction, Confession, Communion) and the end.
- For each section: who says it (priest, deacon, people), usual languages, roughly how long it lasts, whether people stand, sit, bow or respond, and the people's key responses.
- Seasonal changes: Great Lent, Holy Fifty Days, Kiahk, Nativity, Theophany, the Apostles' Fast, St. Mary's Fast and feasts.
- Parts that change every Sunday (readings, Synaxarion, Fraction). My fractions app (repo frminashaheid on minacycline) already has fractions; check it.
- Words kids hear often (for example Amen, Kyrie eleison, Agios, Allelujah) with meaning and how to say them.
Record the source of every fact. If sources disagree, record both and flag it for Abouna. Do not pick one.

Copyright (very important): the Diocese's translations are its own work. Do not copy the Diocese's liturgy text into the app or repo without written permission.
- Use the research for the structure (order, who speaks, when to stand) and to write new, original kid explanations in your own words.
- Draft a short, polite permission email from Mina to copticreader@suscopts.org asking to use the official English text (and speech-matching phrases) in a free, non-commercial kids' app for church use. Save it in research/permission_request.md. Do not send it. Mina sends it himself.
- Keep any official text in one separate file (content/official_text.json) to add later once permission arrives. The app must fully work without it.
- Public-domain Bible verses (King James Version) are fine.

Abouna's approval: every kid line goes into content/approval_sheet.csv (section, Kiro line, Demi line, action, status). Status starts as DRAFT. Only APPROVED lines can ship. Build a check that fails a release build if any shipped line is not approved.

3. HOW THE WHOLE SYSTEM WORKS
Church mic or sound board -> listener computer (Whisper + phrase matcher + sequence tracker) -> sends "current section = fraction, confidence 0.93" -> relay (local Wi-Fi first, free Cloudflare Worker as backup) -> iPads and iPhones running Agios, with all content and audio already inside the app.

3.1 Listener (church computer)
- Runs on a normal Mac or Windows laptop. No internet needed for recognition.
- Audio from a USB mic or the sound board.
- Whisper (free, local: whisper.cpp or faster-whisper) turns speech into text. English and Arabic work; Coptic is weak in Whisper, so do not rely on it.
- The matcher compares text with known phrases per section (people's responses and well-known lines are the strongest signals).
- The sequence tracker only allows moves that make sense (the Gospel cannot come before the Pauline). It holds steady during long Coptic hymns and the sermon ("sermon mode").
- It only sends a move above a confidence threshold (start at 0.85, tune with recordings).
- It logs every decision to a local file. No audio is saved unless Mina turns on "test recording" mode.

3.2 Servant control (manual backup, required)
A servant (teacher) screen on one iPad or phone, protected by a 4-digit PIN, with Back, Next and Jump to section buttons that override the listener, an Auto/Manual toggle, and a small confidence dot. Build this BEFORE the listener so the app is usable in church early.

3.3 Relay
- First choice: the listener computer serves the devices directly over church Wi-Fi (local WebSocket, found with Bonjour). Works with no internet.
- Backup: a free Cloudflare Worker with a Durable Object.
- Tiny message: section, sequence number, confidence, time.
- If the connection drops, stay on the current screen and quietly reconnect. Never show errors to kids. A small grey dot is enough; the servant sees details.

3.4 The app
- Web app (installable from a link, works offline once opened) that runs fully on both iPad and iPhone. A native SwiftUI app may come later. Every screen and feature works on both, in church and at home. Design each screen for both sizes; do not stretch the iPad layout onto the iPhone.
- Works fully offline. All text, pictures, animations and audio ship inside the app.
- Uses Guided Access on church iPads so kids stay in the app. Write a one-page setup guide in docs/IPAD_SETUP.md.
- Shared iPad mode: after the liturgy, or 2 minutes on the end screen, the app resets to the start screen and forgets the last child's choices.

4. DESIGN QUALITY: BUILD IT LIKE A SENIOR APPLE DESIGNER AND DEVELOPER
Follow the Apple Human Interface Guidelines closely.
- One idea per screen. One clear main action.
- Short words. Kid lines are one sentence of 10 to 15 words, plus an action of 2 to 5 words. No paragraphs anywhere a child sees.
- Big targets: minimum 60 x 60 points for kids (Apple's minimum is 44; go bigger for small hands).
- Type: SF Pro Rounded. Body text at least 22 pt on iPad. Support Dynamic Type.
- Color: warm and calm, strong contrast (WCAG AA at least), never rely on color alone.
- Layout: every screen works in both vertical and landscape, on every iPad and iPhone size. Turning the device mid-liturgy never loses the child's place. In landscape, use the extra width well (for example the path on one side and the guide's speech bubble on the other). Split View off in church.
- Show Mina as you build: whenever a screen is ready, send screenshots in four views: iPhone vertical, iPhone landscape, iPad vertical, iPad landscape. A screen is not done until Mina has seen all four.
- Haptics: one soft tap on a section change only.
- A "Dim" look for evening and Kiahk services.
- Accessibility: full VoiceOver labels, Reduce Motion, Reduce Transparency, Bold Text, Larger Text, Switch Control.
- No settings maze. Kid settings are one screen. Grown-up settings hide behind a PIN.
- Polish: no loading spinners in front of kids, no layout jumps, no clipped text, no plain system grey screens. Every empty or error state is designed.
Test every screen against: "Would a 7-year-old who cannot read well still know what to do here?"

5. ANIMATION: KID FRIENDLY AND CHURCH CALM
- Soft, rounded, friendly. Gentle low-bounce springs. No fast motion, flashing, shaking or spinning.
- Motion only when the liturgy moves to a new part: Kiro and/or Demi walk to the next stop (about 1.5 to 2 seconds), the speech bubble pops in softly, then everything is still.
- Very subtle idle life only: a blink every few seconds, slow breathing.
- Poses: wave, point, pray (hands together), and a quiet "listen" pose for the Gospel.
- During the Gospel, the Consecration and Communion, animation is as still as possible.
- Reduce Motion on: characters fade from stop to stop instead of walking.
- End screen ("Glory be to God!") may have one gentle celebration (soft light rays). No confetti explosions, no trophies.
- Vector art so it is sharp on every screen. Lottie or Rive is fine if lighter; explain your choice in ESTIMATE.md.

6. THE CHARACTERS: KIRO AND DEMI
Recreate the designs from my design canvas faithfully as vector art.
Kiro (boy):
- Introduces himself once: "Hi! I'm Kyrillos, but everyone calls me Kiro!" Everywhere else he is Kiro.
- Outfits (child picks): Tonia with a big cross (no sash), Tonia with sash, Sunday clothes. No other tonia styles.
- Ask Abouna: the sash (badrashil) is normally for the reader rank and above. Should the sash option stay?
Demi (girl):
- Introduces herself once: "Hi! I'm Demiana, but you can call me Demi!" Everywhere else she is Demi.
- Dresses (child picks): Sunday dress (teal), White dress, Dress with cardigan (burgundy).
- She ALWAYS wears a head covering during the liturgy. Not optional. The child picks the style (Scarf, Gold-trim veil with a solid gold line and no dots, Tied scarf, Scarf with cross) and color (white, cream, light blue, pink).
Both:
- 4 skin tones: light, medium, brown, deep.
- Hair: curly/wavy or straight. Eyes: round or almond (so kids of Asian background see themselves too).
- Options: glasses, and a wheelchair (it moves along the path smoothly, same speed and joy).
- Guide mode: Kiro alone, Demi alone, or both. When both, they take turns, one comment per stop, alternating.

7. SCREENS
1. Start: app name Agios, Kiro and Demi waving, big button "Hineni! Here I am".
2. Pick your guide! (one screen): guide mode, outfit, skin, hair, eyes, glasses, wheelchair, Demi's head covering style and color, voice setting, live preview. Button: "Let's go!"
3. Journey (main, live): the path with a stop for each part of the liturgy and the guide(s) at the current stop; speech bubble with one sentence; "Look up!" line (what to look at now); "Your turn" box (what to do); "Say it with me" (the people's response shown big, with sound-it-out spelling for Coptic words).
4. Sermon: "Abouna is teaching us now. Listen closely!" plus one simple question to think about.
5. End: "Glory be to God!", a short "Today you..." list (listened to the Gospel, said Amen, prayed for others), and one car-ride question to talk about with parents. Communion is never on this list as an achievement.
6. Parents' page (same PIN as the servant screen): what the app does, Proverbs 22:6, privacy promise, home practice tips.
7. Servant screen (PIN): manual control, connection status, reset all devices.
8. Home mode (no listening): Saturday preview of tomorrow's liturgy, practice walking the path at the child's own pace, short saints' stories (text plus voice, no cartoons of saints), and a season view (Kiahk, Lent and so on).

8. VOICE
- AI kid voices, American English, made ahead of time. One for Kiro, one for Demi.
- Not ElevenLabs: its rules ban child-like voices. Test free trials of services that offer kid voices (for example Murf, Typecast, SpeechGen). Mina picks by ear. Before paying, confirm the plan allows use in an app and that files stay usable after cancelling.
- Generate every line once after Abouna approves the words, check each file, store them in the app (M4A, even volume), then cancel the subscription.
- Use sound-it-out spellings so names come out right, kept in content/pronunciation.json: Kiro = "KEE-roh", Demi = "DEH-mee", Kyrillos = "Kee-REE-los", Demiana = "Deh-mee-AH-nah", Agios = "AH-gee-os", Abouna = "AH-boo-nah", Kyrie eleison = "KEE-ree-eh eh-LAY-ee-son". Mina confirms each by listening.
- Until final voices exist, use the free built-in Apple voice as a clearly marked placeholder.
- Voice settings: Off (in church) as the default on church iPads, On with headphones, On (at home). In church mode without headphones, the app plays nothing.

9. CONTENT FORMAT
content/sections.json has one entry per section with these fields: id, order, path_stop, who_speaks, posture, kiro_line, demi_line, look_up, your_turn, say_it_with_me, audio (Kiro and Demi file names), season_variants, approval (starts DRAFT), sources.
Example (DRAFT only, write all real lines fresh):
- kiro_line: "Jesus is talking to us now, so we stand and listen with our hearts."
- demi_line: "These are Jesus' own words, so we stand up straight and listen carefully."
- look_up: "Look at the Gospel book."
- your_turn: "Stand up and listen."

10. PRIVACY AND SAFETY
- No accounts, names, photos, microphone use on the devices, analytics, ads or trackers.
- The listener keeps no audio unless Mina turns on test recording, and test recordings stay on the church computer.
- Follow children's privacy law (COPPA) and Apple's Kids Category rules if it goes on the App Store.
- Write docs/PRIVACY.md in plain words for parents.

11. TESTING
- Recognition: Mina will provide 2 or 3 full St. Basil liturgy recordings from church. Build a test runner that plays a recording through the listener and reports for each section: correct move, late move (how late), wrong move, missed move. Target before church use: zero wrong moves, and moves within 20 seconds for main sections. Report real measured numbers only.
- App: UI tests for every screen, every character setting, Reduce Motion, VoiceOver, largest text, offline, connection loss, both devices and both orientations.
- Kids test: before launch, 3 to 5 children try it at Sunday school with parents present. Watch, do not explain. Fix anything they get stuck on.

12. PHASES (estimate each in ESTIMATE.md)
1. Research: Diocese liturgy map, structure file, seasons, permission email draft.
2. App skeleton and design system.
3. Characters: Kiro and Demi with every option, poses and animations.
4. Journey screen and manual servant control (usable in church by manual control).
5. Kid content: all lines written, approval sheet ready for Abouna.
6. Listener: Whisper, matcher, sequence tracker, tested with recordings.
7. Relay: local Wi-Fi plus Cloudflare backup.
8. Voice: placeholder, then final kid voices after approval.
9. Home mode: Saturday preview, practice, saints' stories, seasons.
10. Polish, accessibility, privacy, kids test.
11. Release: publish the web app link and add it to the Home Screen on church devices (native app and App Store later, only if Mina wants).
Ship in this order so kids can use a manual-control version early.

13. WHAT ONLY MINA CAN GIVE YOU
- An Apple Developer account (only later, if a native app is built).
- Abouna's approval of every kid line, the sash question and icon use.
- The Diocese's permission for official text.
- 2 or 3 liturgy recordings from church.
- The kid voice service choice, after listening to trials.
- Access to the church iPads and the listener laptop.
Ask for these all at once at the start of each phase, not one question at a time.

14. REPOSITORY LAYOUT
agios/
  BUILD.md (this plan)
  ESTIMATE.md (your estimate)
  research/ (Diocese research, sources, permission email draft)
  content/ (sections.json, pronunciation.json, approval_sheet.csv, official_text.json later)
  design/ (character art and design references)
  web/ (the web app, version 1)
  ios/ (later native SwiftUI app, empty for now)
  listener/ (Whisper listener, matcher, sequence tracker, test runner)
  relay/ (local relay and Cloudflare Worker)
  docs/ (IPAD_SETUP.md, PRIVACY.md, SERVANT_GUIDE.md)
Keep the repo private. Short, clear commit messages. Never commit passwords, keys or liturgy recordings.