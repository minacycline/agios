/* Runs on the sound thread. Collects the microphone sound in small pieces and hands them to the page.
   Nothing is recorded or sent anywhere. */
class AgiosTap extends AudioWorkletProcessor {
  constructor() { super(); this.b = new Float32Array(4096); this.n = 0; }
  process(inputs) {
    const c = inputs[0] && inputs[0][0];
    if (c) for (let i = 0; i < c.length; i++) { this.b[this.n++] = c[i]; if (this.n === 4096) { this.port.postMessage(this.b.slice(0)); this.n = 0; } }
    return true;
  }
}
registerProcessor('agios-tap', AgiosTap);
