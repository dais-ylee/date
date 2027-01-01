// Movement: a thumb joystick that appears wherever he touches, plus arrow keys or WASD.
export class Controls {
  constructor(surface, stickEl, knobEl) {
    this.x = 0; this.y = 0;      // -1..1, y is "up the screen"
    this.enabled = false;
    this.onAction = null;
    this.keys = new Set();
    this.pointer = null;
    this.stick = stickEl; this.knob = knobEl;
    const R = 52;

    surface.addEventListener('pointerdown', (e) => {
      if (!this.enabled || this.pointer !== null) return;
      this.pointer = e.pointerId;
      this.ox = e.clientX; this.oy = e.clientY;
      try { surface.setPointerCapture(e.pointerId); } catch (_) {}
      stickEl.style.left = e.clientX + 'px';
      stickEl.style.top = e.clientY + 'px';
      stickEl.classList.add('on');
      knobEl.style.transform = 'translate(-50%, -50%)';
    });
    surface.addEventListener('pointermove', (e) => {
      if (e.pointerId !== this.pointer) return;
      let dx = e.clientX - this.ox, dy = e.clientY - this.oy;
      const d = Math.hypot(dx, dy);
      if (d > R) { dx = (dx / d) * R; dy = (dy / d) * R; }
      this.px = dx / R; this.py = -dy / R;
      knobEl.style.transform = `translate(calc(-50% + ${dx}px), calc(-50% + ${dy}px))`;
    });
    const end = (e) => {
      if (e.pointerId !== this.pointer) return;
      this.pointer = null; this.px = 0; this.py = 0;
      stickEl.classList.remove('on');
    };
    surface.addEventListener('pointerup', end);
    surface.addEventListener('pointercancel', end);
    surface.addEventListener('contextmenu', (e) => e.preventDefault());

    window.addEventListener('keydown', (e) => {
      const tag = (e.target && e.target.tagName) || '';
      if (tag === 'TEXTAREA' || tag === 'INPUT') return;
      const k = e.key.toLowerCase();
      if (['arrowup', 'arrowdown', 'arrowleft', 'arrowright', ' '].includes(k)) e.preventDefault();
      if ((k === 'e' || k === 'enter' || k === ' ') && !e.repeat && this.onAction) this.onAction();
      this.keys.add(k);
    });
    window.addEventListener('keyup', (e) => this.keys.delete(e.key.toLowerCase()));
    window.addEventListener('blur', () => { this.keys.clear(); this.px = 0; this.py = 0; });
    this.px = 0; this.py = 0;
  }

  release() {
    this.pointer = null; this.px = 0; this.py = 0;
    this.stick.classList.remove('on');
  }

  read() {
    if (!this.enabled) { this.x = 0; this.y = 0; return; }
    const k = this.keys;
    let x = this.px, y = this.py;
    if (k.has('arrowleft') || k.has('a')) x -= 1;
    if (k.has('arrowright') || k.has('d')) x += 1;
    if (k.has('arrowup') || k.has('w')) y += 1;
    if (k.has('arrowdown') || k.has('s')) y -= 1;
    const d = Math.hypot(x, y);
    if (d > 1) { x /= d; y /= d; }
    this.x = x; this.y = y;
  }
}
