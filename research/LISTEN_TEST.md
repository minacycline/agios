# Listening test log

## 2026-12-02, build 0.8, run by Claude (not in a church)

What was tested: the same hearing code the app uses (Whisper tiny English, in the browser, a 5 second piece every 2 seconds), on the mini PC's Chrome.
Sound used: a public English recording of the St. Basil liturgy, "Unified English Version", Coptic Orthodox Diocese of London, on archive.org (item StBasilLiturgyUnifiedEnglishVer). 15 tracks. Only the first 100 seconds of each track were heard. The sound file was fed in directly. No microphone, no church room, no Arabic or Coptic.

What was measured:
- With the old cue phrases (written from general knowledge): 0 of 15 tracks were recognized. This is likely why it did not work for Mina.
- Spoken words (priest, deacon, people saying the Creed) were heard well. Long sung hymns were mostly not understood.
- Speed: about 1.5 to 1.7 seconds of work per piece on spoken parts. On long sung notes some pieces took about 9 seconds, because the model looped on one sound.

What was changed (build 0.9):
- Cue phrases rewritten from what the model actually heard in the spoken parts (listener/cues.json, version 2).
- A limit on words per piece, so one piece should not stall for many seconds.
- The Our Father was removed as a cue (said in many places). The Fraction is now found by its own opening prayer.

Result with the new cues, same heard text:
- Starting cold inside each part: 8 of the 9 parts that can be found from nothing were found, 0 wrong. Missed: the Confession (it was sung in the first 100 seconds).
- Fed in order as one liturgy: 10 moves, all to the right stop, 0 wrong. The Trisagion and the Confession were missed (sung).
- Time from the start of a track to landing: 2 to 80 seconds (it depends on when the first clear spoken phrase comes).

Limits, plainly:
- The new cues were chosen from this same recording, so these numbers are the best case. A different priest, wording or room will do worse until tested.
- The readings (Pauline, Catholic, Acts, Synaxarion), sermon, long litanies, Communion and dismissal are not in the recording, so their cues are still untested guesses.
- Not tested: a real microphone, a phone or iPad, a church room, Arabic or Coptic (the model is English only).

## 2026-12-02, build 0.9 live, check after the fix (same mini PC, same recording)

- Sung track (Hail to you Mary, first 70 seconds): slowest piece 2.1 seconds (was 9.5), average 1.7 seconds (was 4.3). Nothing recognized, as expected for a sung hymn.
- Commemoration track, cold start: landed on the Commemoration stop at 20 seconds.
- Reconciliation track, cold start: landed on the Prayer of Peace stop at 44 seconds.
- Two files were downloaded to the mini PC by accident during this test (a small Apple lookup text file and the Creed mp3). They can be deleted from Downloads.

## 2026-12-02, build 0.17, whole recording (run by Claude, not in a church)

What was tested: all 15 tracks of the same public recording, from start to end (about 72 minutes), through the app's hearing on the mini PC in Chrome. A 5 second piece was heard every 3 seconds (the live app uses every 2 seconds). The sound file was fed in directly. No microphone, no church room.

A bug this found: with the cues from build 0.9, the Offering track made the app jump to the "I Believe" stop at 144 seconds. The words "One is the Holy Father, one is the Holy Son" are said at the Offering and again before Communion. That cue is removed.

Result with the new cues (version 3), measured on the heard text:
- Fed in order as one liturgy: 11 moves, all to the right stop and in the right order, 0 wrong.
  Offering 6 s, Thanksgiving 33 s, Gospel 39 s, Creed 6 s, Prayer of Peace 42 s, Lift Up Your Hearts 57 s, Words of the Last Supper 6 s (times are seconds from the start of that track). The Holy Spirit Comes was found 339 s into the Institution track, which is where that prayer begins in the recording. Remembering Everyone 21 s, Fraction 12 s, I Believe 309 s into the Confession track (its first minutes are sung).
- Missed: the Trisagion (sung).
- Starting cold inside each part: all 9 parts that can be found from nothing were found, 0 wrong.

Limits, plainly:
- The cues were chosen from this same recording, so this is the best case. It says the logic works and has no wrong jump on this recording. It does not say how it will do with another priest, another translation, a real room or a real microphone.
- The mini PC has no microphone (0 found), so no microphone test can be done on it.
- Not in the recording, so still untested guesses: Pauline, Catholic Epistle, Acts, Synaxarion, sermon, long litanies, Communion, dismissal.
- The heard text of the recording is kept only in that browser on the mini PC. It is not in the repo.

## 2026-12-02, build 0.19, no-internet test (run by Claude)

How: the app's file keeper has a test switch that answers every request only from copies kept on the device, and refuses everything else, as if there were no internet. Run on the live site in Chrome on the mini PC.

Measured with the switch on:
- A request to an outside site was refused (as expected). A made-up app file was refused (as expected).
- The app's own files, the cue phrases and the 20 stops all loaded from the kept copies.
- A fresh hearing part started and understood a 6 second clip of the recording correctly ("The divine, eucharistic liturgy has been celebrated by Christians around the world, since its"). Start plus hearing took 3.3 seconds.
- The kept hearing model was still there after the app updated from 0.17 to 0.19 (an earlier version deleted it on every update).

Also tested in a test browser with the network really switched off: the shared front link opens the app, practice mode loads its 20 stops, the arrows and the map work, and a reload keeps the place. 11 of 11 checks passed.

Not tested: the same on an iPhone or iPad (Safari keeps files in its own way and may clear them if the app is not opened for some weeks).

## 2026-12-02, Arabic check (run by Claude, not in a church)

Why: Mina said the liturgy will be in Coptic, Arabic and English, not only English.

What was tested: short pieces of a public Arabic recording of the St. Basil liturgy on archive.org (item baseely-abdel-maseeh-marcos, one file of about 92 minutes, an older and low quality recording), through free Whisper models in the browser on the mini PC.

Measured:
- Whisper tiny (many languages), told the sound is Arabic: the text was not usable.
- Whisper base (many languages), told the sound is Arabic: about 3.2 seconds of work per piece on the mini PC (the English-only tiny model takes about 1.6). Of 12 pieces, 2 showed words I could recognize ("على كل حال ومن أجل كل حال", and "يا رب ارحم" with mistakes). The rest was not usable.
- Whisper base with no language told: it wrote English words for Arabic sound, so it cannot pick the language by itself in this setup.
- Whisper base on English: understood the Creed well, at about 3.3 seconds per piece.

What this means, plainly:
- Arabic with the free on-device models is weak on this recording. A clearer recording from Mina's own church might do better. That is not tested.
- Coptic is not a language Whisper knows at all.
- The app as built today follows spoken English only. During Arabic, Coptic and long sung parts it stays where it is.
