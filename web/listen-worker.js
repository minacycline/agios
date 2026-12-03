// Hearing worker: free Whisper running inside this device's browser.
// Sound never leaves the device. The model files download once, then are kept by the browser.
import { pipeline } from 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2';
let asr = null, multi = false, turn = 0;
self.postMessage({ type: 'alive' });   // the library itself has arrived
self.onmessage = async e => {
  const m = e.data;
  try {
    if (m.type === 'load') {
      multi = !!m.multi;
      asr = await pipeline('automatic-speech-recognition', m.model, {
        dtype: 'q8',
        progress_callback: p => { if (p.status === 'progress') self.postMessage(/onnx/.test(p.file || '') ? { type: 'progress', pct: Math.round(p.progress || 0) } : { type: 'alive' }); }
      });
      self.postMessage({ type: 'ready' });
    } else if (m.type === 'audio') {
      const t0 = performance.now();
      // A short limit on words per piece: long sung notes can make it loop and stall for many seconds.
      // English and Arabic: the model does not find the language by itself here (measured 2026-12-03: Arabic came out as English),
      // so the pieces take turns, one heard as Arabic, the next as English. Never translate. Stop word loops ("nahnu nahnu ...").
      const lang = multi ? (turn++ % 2 ? 'english' : 'arabic') : null;
      const out = await asr(m.samples, multi ? { max_new_tokens: 48, language: lang, task: 'transcribe', no_repeat_ngram_size: 3 } : { max_new_tokens: 40 });
      self.postMessage({ type: 'text', text: String(out.text || '').trim(), t: m.t, ms: Math.round(performance.now() - t0) });
    }
  } catch (err) { self.postMessage({ type: 'error', message: String((err && err.message) || err) }); }
};
