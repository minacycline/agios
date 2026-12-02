"""Agios listener, hearing part. Runs on the church computer.

Listens to the microphone (or sound board), turns speech into text with
free, local Whisper (faster-whisper), and prints one JSON line per chunk.
The tracker (run.js) reads those lines and decides where the liturgy is.

    pip install faster-whisper sounddevice numpy
    python listen.py | node run.js

No audio is saved. NOT YET TESTED on a real microphone or a real liturgy.
"""
import json, sys, time, queue
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

RATE, CHUNK_SECONDS = 16000, 6
MODEL = sys.argv[1] if len(sys.argv) > 1 else "small"   # bigger = better hearing, slower

def main():
    model = WhisperModel(MODEL, device="auto", compute_type="int8")
    q = queue.Queue()
    def on_audio(indata, frames, t, status):
        q.put(indata[:, 0].copy())
    start = time.time()
    with sd.InputStream(samplerate=RATE, channels=1, dtype="float32", callback=on_audio):
        buf = np.zeros(0, dtype=np.float32)
        while True:
            buf = np.concatenate([buf, q.get()])
            if len(buf) < RATE * CHUNK_SECONDS:
                continue
            chunk, buf = buf, buf[-RATE:]            # keep 1 second of overlap
            segments, _ = model.transcribe(chunk, language="en", vad_filter=True, beam_size=1)
            text = " ".join(s.text.strip() for s in segments).strip()
            if text:
                print(json.dumps({"t": round(time.time() - start, 1), "text": text}), flush=True)

if __name__ == "__main__":
    main()
