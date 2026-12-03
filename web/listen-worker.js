// Hearing worker: free Whisper running inside this device's browser.
// Sound never leaves the device. The model files download once, then are kept by the browser.
import { pipeline } from 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2';
let asr = null;
self.postMessage({ type: 'alive' });   // the library itself has arrived
self.onmessage = async e => {
  const m = e.data;
  try {
    if (m.type === 'load') {
      asr = await pipeline('automatic-speech-recognition', m.model, {
        dtype: 'q8',
        progress_callback: p => { if (p.status === 'progress') self.postMessage(/onnx/.test(p.file || '') ? { type: 'progress', pct: Math.round(p.progress || 0) } : { type: 'alive' }); }
      });
      self.postMessage({ type: 'ready' });
    } else if (m.type === 'audio') {
      const t0 = performance.now();
      // A short limit on words per piece: long sung notes can make it loop and stall for many seconds.
      const out = await asr(m.samples, { max_new_tokens: 40 });
      self.postMessage({ type: 'text', text: String(out.text || '').trim(), t: m.t, ms: Math.round(performance.now() - t0) });
    }
  } catch (err) { self.postMessage({ type: 'error', message: String((err && err.message) || err) }); }
};
