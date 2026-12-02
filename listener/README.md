# listener

Hears the liturgy and works out which part is happening (BUILD.md Section 3.1).

| File | What it does | Tested? |
|---|---|---|
| tracker.js | Phrase matcher and sequence tracker. Only moves forward, only when sure. | Yes, on a pretend transcript (`node listener/test_tracker.js`) |
| cues.json | Starter phrases per section. To be replaced with phrases heard in real church recordings. | Pretend transcript only |
| demo_transcript.json | Made-up transcript with traps, for testing. Not a real recording. | n/a |
| run.js | Reads heard text, logs every decision, prints moves. | Yes, with piped text |
| listen.py | Microphone to text with free local Whisper. | NOT yet tested on real audio |

Also: the app's "Listen (test)" button (web/listen.js) runs Whisper inside the device's browser and feeds this tracker. Tested 2026-12-02 on desktop Chrome with a public speech clip (about 2 s per 6 s of sound); not yet tested with a real microphone, on an iPhone or iPad, or in church.

Not built yet: test runner for real recordings, sending moves to the devices (relay).
