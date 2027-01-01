// Magical lofi, played live by the browser: soft chords, a sleepy beat, vinyl crackle and chimes.
// If content.js names a music file, that file plays instead and this only supplies the little sounds.
const midi = (n) => 440 * Math.pow(2, (n - 69) / 12);

const BPM = 72;
const CHORDS = [
  { notes: [53, 57, 60, 64, 67], bass: 41 }, // Fmaj9
  { notes: [52, 55, 59, 62, 67], bass: 40 }, // Em7
  { notes: [50, 53, 57, 60, 64], bass: 38 }, // Dm9
  { notes: [48, 52, 55, 59, 62], bass: 36 }, // Cmaj9
  { notes: [53, 57, 60, 64, 69], bass: 41 }, // Fmaj7 add 6
  { notes: [55, 59, 62, 65, 69], bass: 43 }, // G9
  { notes: [57, 60, 64, 67, 71], bass: 45 }, // Am9
  { notes: [55, 57, 60, 62, 67], bass: 43 }, // Gsus
];
const CHIMES = [72, 74, 76, 79, 81, 84, 86, 88, 91];

export class Music {
  constructor({ file = null, volume = 0.6 } = {}) {
    this.file = file;
    this.volume = volume;
    this.on = true;
    this.started = false;
    this.ctx = null;
  }

  // Must be called from a tap or click, or the browser will refuse to play.
  start() {
    if (this.started) { this.resume(); return; }
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    this.started = true;
    try {
      const ctx = (this.ctx = new AC());
      const out = ctx.createDynamicsCompressor();
      out.threshold.value = -16; out.ratio.value = 3;
      out.connect(ctx.destination);
      this.fx = ctx.createGain(); this.fx.gain.value = 0.9; this.fx.connect(out);        // little sounds
      this.bus = ctx.createGain(); this.bus.gain.value = 0;                               // the music
      const warm = ctx.createBiquadFilter(); warm.type = 'lowpass'; warm.frequency.value = 3400; warm.Q.value = 0.4;
      this.bus.connect(warm); warm.connect(out);

      // an echo that makes the chimes shimmer
      const delay = ctx.createDelay(2); delay.delayTime.value = (60 / BPM) * 0.75;
      const fb = ctx.createGain(); fb.gain.value = 0.42;
      const dl = ctx.createBiquadFilter(); dl.type = 'lowpass'; dl.frequency.value = 2600;
      delay.connect(dl); dl.connect(fb); fb.connect(delay);
      this.echo = ctx.createGain(); this.echo.gain.value = 0.55;
      this.echo.connect(delay); delay.connect(out);

      // slow tape wobble
      const lfo = ctx.createOscillator(); lfo.frequency.value = 0.31;
      this.wobble = ctx.createGain(); this.wobble.gain.value = 6;
      lfo.connect(this.wobble); lfo.start();

      // noise for drums and crackle
      const len = ctx.sampleRate * 2;
      this.noise = ctx.createBuffer(1, len, ctx.sampleRate);
      const d = this.noise.getChannelData(0);
      for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;

      if (this.file) this._startFile(); else this._startSynth();
      this.bus.gain.setTargetAtTime(this.on ? this.volume : 0, ctx.currentTime, 1.2);
      document.addEventListener('visibilitychange', () => {
        if (document.hidden) this.ctx.suspend(); else if (this.started) this.resume();
      });
    } catch (e) {
      console.warn('Music could not start', e);
    }
  }

  resume() {
    if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume().catch(() => {});
    if (this.audio && this.on) this.audio.play().catch(() => {});
  }

  setOn(on) {
    this.on = on;
    if (!this.ctx) return;
    this.bus.gain.setTargetAtTime(on ? this.volume : 0, this.ctx.currentTime, 0.25);
    if (this.audio) { if (on) this.audio.play().catch(() => {}); else this.audio.pause(); }
  }

  _startFile() {
    const a = (this.audio = new Audio(this.file));
    a.loop = true;
    a.volume = this.volume;
    a.addEventListener('error', () => { this.audio = null; this._startSynth(); }, { once: true });
    if (this.on) a.play().catch(() => {});
  }

  _startSynth() {
    const ctx = this.ctx;
    // vinyl crackle
    const crackle = ctx.createBuffer(1, ctx.sampleRate * 3, ctx.sampleRate);
    const c = crackle.getChannelData(0);
    for (let i = 0; i < c.length; i++) {
      c[i] = (Math.random() * 2 - 1) * 0.05;
      if (Math.random() < 0.0009) c[i] += (Math.random() * 2 - 1) * 0.9;
    }
    const src = ctx.createBufferSource(); src.buffer = crackle; src.loop = true;
    const hp = ctx.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 900;
    const g = ctx.createGain(); g.gain.value = 0.11;
    src.connect(hp); hp.connect(g); g.connect(this.bus); src.start();

    this.step = 0;
    this.nextTime = ctx.currentTime + 0.15;
    this.timer = setInterval(() => this._schedule(), 60);
  }

  _schedule() {
    const ctx = this.ctx;
    if (ctx.state !== 'running') return;
    const eighth = 60 / BPM / 2;
    if (this.nextTime < ctx.currentTime - 0.5) this.nextTime = ctx.currentTime + 0.05;
    while (this.nextTime < ctx.currentTime + 0.3) {
      this._playStep(this.step, this.nextTime, eighth);
      this.nextTime += eighth;
      this.step++;
    }
  }

  _playStep(step, t0, eighth) {
    const s = step % 8;                       // eighth notes in the bar
    const bar = Math.floor(step / 8);
    const chord = CHORDS[bar % CHORDS.length];
    const swing = s % 2 === 1 ? eighth * 0.22 : 0;
    const t = t0 + swing + (Math.random() - 0.5) * 0.012;

    if (s === 0) {
      chord.notes.forEach((n, i) => this._keys(midi(n), t + i * 0.028, eighth * 7.2, 0.085 - i * 0.006));
      this._bass(midi(chord.bass), t, eighth * 5);
    }
    if (s === 5) chord.notes.slice(2).forEach((n, i) => this._keys(midi(n), t + i * 0.02, eighth * 2.6, 0.045));
    if (s === 6 && bar % 2 === 1) this._bass(midi(chord.bass + 7), t, eighth * 1.6);

    if (s === 0 || s === 4 || (s === 3 && bar % 4 === 3)) this._kick(t);
    if (s === 2 || s === 6) this._snare(t);
    if (Math.random() < 0.88) this._hat(t, s % 2 === 0 ? 0.05 : 0.028);

    if (s % 2 === 0 && Math.random() < 0.22) {
      const n = CHIMES[(Math.random() * CHIMES.length) | 0];
      this._chime(midi(n), t, 0.05, this.bus);
      if (Math.random() < 0.4) this._chime(midi(n + (Math.random() < 0.5 ? 7 : 12)), t + eighth, 0.035, this.bus);
    }
  }

  _env(gain, t, peak, attack, dur) {
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(peak, t + attack);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  }

  _keys(f, t, dur, vel) {
    const ctx = this.ctx;
    const g = ctx.createGain();
    this._env(g, t, vel, 0.012, dur);
    const o1 = ctx.createOscillator(); o1.type = 'sine'; o1.frequency.value = f;
    const o2 = ctx.createOscillator(); o2.type = 'triangle'; o2.frequency.value = f * 1.003;
    const g2 = ctx.createGain(); g2.gain.value = 0.35;
    const bell = ctx.createOscillator(); bell.type = 'sine'; bell.frequency.value = f * 4;
    const gb = ctx.createGain(); this._env(gb, t, 0.16, 0.004, 0.35);
    this.wobble.connect(o1.detune); this.wobble.connect(o2.detune);
    o1.connect(g); o2.connect(g2); g2.connect(g); bell.connect(gb); gb.connect(g);
    g.connect(this.bus);
    for (const o of [o1, o2, bell]) { o.start(t); o.stop(t + dur + 0.05); }
  }

  _bass(f, t, dur) {
    const ctx = this.ctx;
    const o = ctx.createOscillator(); o.type = 'sine'; o.frequency.value = f;
    const g = ctx.createGain(); this._env(g, t, 0.2, 0.02, dur);
    o.connect(g); g.connect(this.bus); o.start(t); o.stop(t + dur + 0.05);
  }

  _kick(t) {
    const ctx = this.ctx;
    const o = ctx.createOscillator(); o.type = 'sine';
    o.frequency.setValueAtTime(115, t); o.frequency.exponentialRampToValueAtTime(42, t + 0.13);
    const g = ctx.createGain(); this._env(g, t, 0.42, 0.004, 0.26);
    o.connect(g); g.connect(this.bus); o.start(t); o.stop(t + 0.3);
  }

  _noiseHit(t, type, freq, peak, dur) {
    const ctx = this.ctx;
    const src = ctx.createBufferSource(); src.buffer = this.noise;
    const f = ctx.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = 0.8;
    const g = ctx.createGain(); this._env(g, t, peak, 0.002, dur);
    src.connect(f); f.connect(g); g.connect(this.bus);
    src.start(t, Math.random() * 1.5); src.stop(t + dur + 0.02);
  }
  _snare(t) { this._noiseHit(t, 'bandpass', 1700, 0.13, 0.13); }
  _hat(t, v) { this._noiseHit(t, 'highpass', 6500, v, 0.045); }

  _chime(f, t, vel, dest) {
    const ctx = this.ctx;
    const g = ctx.createGain(); this._env(g, t, vel, 0.004, 1.9);
    const o = ctx.createOscillator(); o.type = 'sine'; o.frequency.value = f;
    const o2 = ctx.createOscillator(); o2.type = 'sine'; o2.frequency.value = f * 3.01;
    const g2 = ctx.createGain(); g2.gain.value = 0.18;
    o.connect(g); o2.connect(g2); g2.connect(g);
    g.connect(dest); g.connect(this.echo);
    o.start(t); o2.start(t); o.stop(t + 2); o2.stop(t + 2);
  }

  // ── little sounds the game asks for ──
  pickup(i = 0) {
    if (!this.ctx) return;
    const t = this.ctx.currentTime + 0.02;
    const base = [72, 74, 76, 79, 81, 84][i % 6];
    [0, 4, 7, 12].forEach((d, k) => this._chime(midi(base + d), t + k * 0.09, 0.09, this.fx));
  }
  tick() {
    if (!this.ctx) return;
    this._chime(midi(84), this.ctx.currentTime + 0.01, 0.04, this.fx);
  }
  snap(i = 0) {
    if (!this.ctx) return;
    const t = this.ctx.currentTime + 0.01;
    const n = [76, 79, 81, 84, 86, 88][i % 6];
    this._chime(midi(n), t, 0.1, this.fx);
    this._chime(midi(n + 7), t + 0.07, 0.06, this.fx);
  }
  sparkle() {
    if (!this.ctx) return;
    const t = this.ctx.currentTime + 0.05;
    const run = [60, 64, 67, 72, 76, 79, 84, 88, 91, 96];
    run.forEach((n, k) => this._chime(midi(n), t + k * 0.085, 0.085, this.fx));
    [48, 55, 60, 64, 67, 72].forEach((n) => this._chime(midi(n), t + 0.95, 0.07, this.fx));
  }
  yes() {
    if (!this.ctx) return;
    const t = this.ctx.currentTime + 0.03;
    [72, 76, 79, 84].forEach((n, k) => this._chime(midi(n), t + k * 0.12, 0.09, this.fx));
    [60, 67, 76, 84, 88].forEach((n) => this._chime(midi(n), t + 0.6, 0.075, this.fx));
  }
}
