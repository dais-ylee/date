// The puzzle: the six pages turned over, each carrying a piece of one drawing.
// He drags each piece onto the board; it clicks into place when it is close.
const COLS = 2, ROWS = 3;
const FALLBACK = 'assets/puzzle.png';

function loadImage(src) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = reject;
    img.src = src;
  });
}

export class Puzzle {
  constructor({ imageSrc, onSnap, onDone }) {
    this.area = document.getElementById('puzzle-area');
    this.board = document.getElementById('puzzle-board');
    this.onSnap = onSnap; this.onDone = onDone;
    this.imageSrc = imageSrc;
    this.pieces = [];
    this.url = null;
    this.ratio = 2 / 3;
    this.z = 10;
    this._resize = () => { if (this.pieces.length) this.layout(); };
    window.addEventListener('resize', this._resize);
  }

  async _prepare() {
    if (this.url) return;
    for (const src of [this.imageSrc, FALLBACK]) {
      if (!src) continue;
      try {
        const img = await loadImage(src);
        this.url = src;
        this.ratio = img.naturalWidth / img.naturalHeight;
        return;
      } catch (e) { console.warn('Could not load the puzzle picture ' + src); }
    }
  }

  async open() {
    await this._prepare();
    if (!this.pieces.length) this._build();
    // wait a frame so the overlay has a size to measure
    requestAnimationFrame(() => this.layout());
  }

  _build() {
    this.board.replaceChildren();
    for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
      const slot = document.createElement('div');
      slot.className = 'slot';
      this.board.append(slot);
      const el = document.createElement('div');
      el.className = 'piece';
      el.style.backgroundImage = `url("${this.url}")`;
      const piece = { el, slot, r, c, locked: false, x: 0, y: 0, rot: 0 };
      this.area.append(el);
      this.pieces.push(piece);
      this._drag(piece);
    }
  }

  layout() {
    const A = this.area.getBoundingClientRect();
    const portrait = A.height > A.width * 1.05;
    // leave room beside or below the board for the loose pieces
    let bw, bh;
    if (portrait) { bh = Math.min(A.height * 0.5, (A.width * 0.66) / this.ratio); bw = bh * this.ratio; }
    else { bh = Math.min(A.height * 0.92, (A.width * 0.36) / this.ratio); bw = bh * this.ratio; }
    const bx = (A.width - bw) / 2, by = portrait ? 8 : (A.height - bh) / 2;
    Object.assign(this.board.style, { left: bx + 'px', top: by + 'px', width: bw + 'px', height: bh + 'px' });
    const pw = bw / COLS, ph = bh / ROWS;
    this.geom = { bx, by, bw, bh, pw, ph, A };

    // loose pieces start shuffled in the free space
    const order = this.pieces.map((_, i) => i).sort(() => Math.random() - 0.5);
    const spots = [];
    if (portrait) {
      const top = by + bh + 14, free = Math.max(ph, A.height - top - 6);
      const rows = 2, cols = 3;
      for (let i = 0; i < 6; i++) {
        const cx = (A.width / cols) * ((i % cols) + 0.5), cy = top + (free / rows) * (Math.floor(i / cols) + 0.5);
        spots.push([cx - pw / 2, Math.min(cy - ph / 2, A.height - ph - 4)]);
      }
    } else {
      for (let i = 0; i < 6; i++) {
        const left = i % 2 === 0;
        const cx = left ? bx / 2 : bx + bw + (A.width - bx - bw) / 2;
        const cy = (A.height / 3) * (Math.floor(i / 2) + 0.5);
        spots.push([cx - pw / 2 + (Math.random() - 0.5) * 30, cy - ph / 2]);
      }
    }
    this.pieces.forEach((p, i) => {
      Object.assign(p.slot.style, { left: p.c * pw + 'px', top: p.r * ph + 'px', width: pw + 'px', height: ph + 'px' });
      p.el.style.width = pw + 'px'; p.el.style.height = ph + 'px';
      p.el.style.backgroundSize = `${bw}px ${bh}px`;
      p.el.style.backgroundPosition = `${-p.c * pw}px ${-p.r * ph}px`;
      if (p.locked) { this._place(p, bx + p.c * pw, by + p.r * ph, 0); return; }
      const [sx, sy] = spots[order[i]];
      this._place(p, Math.round(sx + (Math.random() - 0.5) * 10), Math.round(sy + (Math.random() - 0.5) * 10), 0);   // no tilt: turned pixels stop being pixels
    });
  }

  _place(p, x, y, rot = p.rot) {
    p.x = x; p.y = y; p.rot = rot;
    p.el.style.left = x + 'px'; p.el.style.top = y + 'px';
    p.el.style.transform = `rotate(${rot}deg)`;
  }

  _drag(p) {
    const el = p.el;
    let id = null, dx = 0, dy = 0;
    el.addEventListener('pointerdown', (e) => {
      if (p.locked || id !== null) return;
      id = e.pointerId;
      try { el.setPointerCapture(id); } catch (_) {}
      const A = this.area.getBoundingClientRect();
      dx = e.clientX - A.left - p.x; dy = e.clientY - A.top - p.y;
      el.classList.remove('glide');
      el.classList.add('held');
      el.style.zIndex = ++this.z;
      this._place(p, p.x, p.y, 0);
      e.preventDefault();
    });
    el.addEventListener('pointermove', (e) => {
      if (e.pointerId !== id) return;
      const { A, pw, ph } = this.geom;
      const x = Math.min(A.width - pw * 0.4, Math.max(-pw * 0.6, e.clientX - A.left - dx));
      const y = Math.min(A.height - ph * 0.4, Math.max(-ph * 0.6, e.clientY - A.top - dy));
      this._place(p, x, y, 0);
    });
    const end = (e) => {
      if (e.pointerId !== id) return;
      id = null;
      el.classList.remove('held');
      this._drop(p);
    };
    el.addEventListener('pointerup', end);
    el.addEventListener('pointercancel', end);
  }

  _drop(p) {
    const { bx, by, pw, ph } = this.geom;
    const tx = bx + p.c * pw, ty = by + p.r * ph;
    if (Math.hypot(p.x - tx, p.y - ty) < Math.min(pw, ph) * 0.36) this._lock(p);
  }

  _lock(p) {
    const { bx, by, pw, ph } = this.geom;
    p.locked = true;
    p.el.classList.add('glide', 'locked');
    p.el.style.zIndex = 1;
    this._place(p, bx + p.c * pw, by + p.r * ph, 0);
    const n = this.pieces.filter((q) => q.locked).length;
    if (this.onSnap) this.onSnap(n - 1);
    if (n === this.pieces.length) {
      this.board.classList.add('done');
      setTimeout(() => this.onDone && this.onDone(), 1100);
    }
  }

  // used by tests, and handy if he ever gets stuck
  solve() { this.pieces.forEach((p) => { if (!p.locked) this._lock(p); }); }
}
