// The garden itself: the ground, everything standing on it, the leaves overhead,
// and the small moving things (lost pages, sparkles, petals, hearts, butterflies).
import { WORLD, ATLAS, OBJECTS, FLOWERS, BLOSSOMS, SOLIDS, LIGHTS, PAGE_SPOTS, PALETTE } from './data.js';

const load = (src) => new Promise((ok, fail) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => fail(new Error('Could not load ' + src)); i.src = src; });
const C = PALETTE;                                    // the shared colours, by letter
const GLOW = [C.f, C.e, C.Y, C.h, C.f];

export function ellipse(ctx, cx, cy, rx, ry, color) { // a filled oval made of whole pixels
  ctx.fillStyle = color;
  cx = Math.round(cx); cy = Math.round(cy);
  for (let y = -ry; y <= ry; y++) {
    const half = Math.floor(rx * Math.sqrt(Math.max(0, 1 - (y * y) / ((ry + 0.5) * (ry + 0.5)))));
    ctx.fillRect(cx - half, cy + y, half * 2 + 1, 1);
  }
}

export async function buildWorld() {
  const [sheet, ground, top] = await Promise.all([load('assets/sprites.png'), load('assets/ground.png'), load('assets/top.png')]);
  const spr = (ctx, name, x, y) => {
    const a = ATLAS[name]; if (!a) return;
    ctx.drawImage(sheet, a[0], a[1], a[2], a[3], Math.round(x) - a[4], Math.round(y) - a[5], a[2], a[3]);
  };

  const statics = OBJECTS.map(([name, x, y, lift]) => ({ y, draw: (ctx) => spr(ctx, name, x, y - lift) }));
  const flowers = FLOWERS.map(([kind, x, y, late]) => ({ kind, x, y, late: !!late, openAt: Infinity, open: false }));
  const blossoms = BLOSSOMS.map(([name, x, y]) => ({ name, x, y, at: Infinity }));
  const pages = PAGE_SPOTS.map(([x, y], index) => ({ x, y, index, collected: false, data: null }));
  const particles = [];
  const motes = Array.from({ length: 26 }, (_, i) => ({ x: Math.random() * WORLD.w, y: 90 + Math.random() * (WORLD.h - 90), s: Math.random() * 6.28, v: 2 + Math.random() * 3 }));
  const flies = [[120, 210], [250, 240], [80, 330], [300, 350], [200, 280], [150, 180]].map(([x, y], i) => ({ cx: x, cy: y, s: i * 1.7 }));
  let clock = 0, bloomed = false, bloomAt = Infinity, lecternGlow = 0, noteIn = 0, petalIn = 0;
  const [LX, LY] = WORLD.lectern, [GX, GY] = WORLD.gramophone;

  const add = (p) => { if (particles.length < 700) particles.push({ age: 0, g: 0, drag: 0, top: true, ...p }); };

  const world = {
    size: WORLD, solids: SOLIDS, pages, spr,
    musicPlaying: false,
    bloomed: () => bloomed,
    setLecternGlow(v) { lecternGlow = v; },

    // a puff of sparkles, for picking up a page and for the big moment
    burst(x, y, count = 40, speed = 40) {
      for (let i = 0; i < count; i++) {
        const a = Math.random() * 6.283, s = speed * (0.25 + Math.random() * 0.75);
        add({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s * 0.8 - speed * 0.25, g: 26, drag: 1.6, life: 0.6 + Math.random() * 0.9,
              color: GLOW[i % GLOW.length], sprite: i % 7 === 0 ? 'spark2' : i % 19 === 0 ? 'spark1' : null });
      }
    },
    heart(x, y) {
      add({ x: x + (Math.random() - 0.5) * 26, y, vx: (Math.random() - 0.5) * 8, vy: -16 - Math.random() * 10, life: 1.9, sprite: Math.random() < 0.6 ? 'heart' : 'heart_sml', sway: Math.random() * 6 });
    },

    // the garden opens: a wave of flowers spreading out from the big book, then blossom in the leaves
    bloom() {
      if (bloomed) return;
      bloomed = true; bloomAt = clock;
      for (const f of flowers) f.openAt = clock + Math.hypot(f.x - LX, f.y - LY) / 95 + Math.random() * 0.5 + (f.late ? 0.5 : 0);
      for (const b of blossoms) b.at = clock + 0.6 + Math.hypot(b.x - LX, b.y - 40) / 110 + Math.random() * 0.8;
    },
    setBloomed() {
      bloomed = true; bloomAt = -100;
      for (const f of flowers) { f.openAt = -1; f.open = true; }
      for (const b of blossoms) b.at = -1;
    },

    update(dt, t) {
      clock = t;
      for (const f of flowers) {
        if (!f.open && t >= f.openAt) {
          f.open = true; f.pop = t;
          add({ x: f.x, y: f.y - 8, vx: 0, vy: -10, life: 0.45, sprite: 'spark2', top: false });
        }
      }
      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i];
        p.age += dt;
        if (p.age >= p.life) { particles.splice(i, 1); continue; }
        p.vy += p.g * dt;
        if (p.drag) { const k = Math.max(0, 1 - p.drag * dt); p.vx *= k; p.vy *= k; }
        p.x += p.vx * dt + (p.sway !== undefined ? Math.sin(p.age * 4 + p.sway) * 10 * dt : 0);
        p.y += p.vy * dt;
      }
      // a sparkle now and then around each waiting page, and above the book when it is ready
      for (const pg of pages) {
        if (!pg.collected && Math.random() < dt * 2.2) add({ x: pg.x + (Math.random() - 0.5) * 18, y: pg.y - 4 - Math.random() * 16, vx: 0, vy: -7, life: 0.7, sprite: Math.random() < 0.5 ? 'spark2' : 'spark3', top: false });
      }
      if (lecternGlow > 0 && Math.random() < dt * 9 * lecternGlow) {
        add({ x: LX + (Math.random() - 0.5) * 22, y: LY - 22 - Math.random() * 6, vx: (Math.random() - 0.5) * 6, vy: -14 - Math.random() * 10, life: 1.1, sprite: Math.random() < 0.4 ? 'spark1' : 'spark2' });
      }
      if (world.musicPlaying) {
        noteIn -= dt;
        if (noteIn <= 0) { noteIn = 0.9 + Math.random() * 0.6; add({ x: GX + 3, y: GY - 30, vx: 4, vy: -11, life: 1.8, sprite: 'note', sway: Math.random() * 6 }); }
      }
      if (bloomed) {                                   // petals keep drifting down after the bloom
        petalIn -= dt;
        const busy = t - bloomAt < 9;
        if (petalIn <= 0 && t - bloomAt > 0.8) {
          petalIn = busy ? 0.05 : 0.45;
          add({ x: Math.random() * WORLD.w, y: 40 + Math.random() * 40, vx: 6 + Math.random() * 6, vy: 12 + Math.random() * 10, life: 7 + Math.random() * 6, sprite: Math.random() < 0.7 ? 'petal' : 'petal2', sway: Math.random() * 6 });
        }
      }
    },

    // cam is the top-left corner of what is on screen, in game pixels. actors are the two characters.
    draw(ctx, cam, vw, vh, t, actors) {
      const ox = Math.round(cam.x), oy = Math.round(cam.y);
      ctx.save();
      ctx.translate(-ox, -oy);
      ctx.drawImage(ground, 0, 0);

      // pools of light under the pages that are still waiting
      for (const pg of pages) {
        if (pg.collected) continue;
        const big = Math.sin(t * 2.4 + pg.index) > 0 ? 1 : 0;
        ctx.globalAlpha = 0.5; ellipse(ctx, pg.x, pg.y, 11 + big, 5, C.I);
        ctx.globalAlpha = 0.7; ellipse(ctx, pg.x, pg.y, 6 + big, 3, C.f);
        ctx.globalAlpha = 1;
      }
      if (lecternGlow > 0) {
        const big = Math.sin(t * 3) > 0 ? 1 : 0;
        ctx.globalAlpha = 0.45 * lecternGlow; ellipse(ctx, LX, LY + 1, 20 + big * 2, 7, C.f); ctx.globalAlpha = 1;
      }

      // everything that stands up, drawn from the back of the garden to the front
      const list = statics.slice();
      for (const f of flowers) {
        if (f.late && !f.open) continue;
        const up = f.open && t - f.pop < 0.14 ? 2 : 0;
        list.push({ y: f.y, draw: (c) => spr(c, f.open ? f.kind : f.kind + '_bud', f.x, f.y - up) });
      }
      for (const pg of pages) {
        if (pg.collected) continue;
        const lift = 6 + Math.round(Math.sin(t * 2.2 + pg.index * 1.3) * 1.6);
        list.push({ y: pg.y, draw: (c) => { ellipse(c, pg.x, pg.y, 3, 1, C.J); spr(c, 'page', pg.x, pg.y - lift); } });
      }
      for (const a of actors) list.push(a);
      list.sort((a, b) => a.y - b.y);
      for (const o of list) {
        if (o.x !== undefined && (o.x < ox - 60 || o.x > ox + vw + 60)) continue;
        o.draw(ctx);
      }
      if (lecternGlow > 0.5 && Math.sin(t * 5) > 0) spr(ctx, 'spark1', LX - 9, LY - 24);

      for (const p of particles) if (!p.top) drawParticle(ctx, p);
      if (bloomed) {
        flies.forEach((f, i) => {
          if (t - bloomAt < 1.5 + i * 0.4) return;
          const x = f.cx + Math.sin(t * 0.5 + f.s) * 34 + Math.sin(t * 1.7 + f.s) * 8, y = f.cy + Math.cos(t * 0.37 + f.s) * 22 + Math.sin(t * 2.3 + f.s) * 5;
          spr(ctx, Math.sin(t * 14 + f.s) > 0 ? 'fly1' : 'fly2', x, y - 14);
        });
      }

      ctx.drawImage(top, 0, 0);
      for (const b of blossoms) if (t >= b.at) spr(ctx, b.name, b.x, b.y);

      // lantern light that flickers a little
      for (let i = 0; i < LIGHTS.length; i++) {
        const [x, y] = LIGHTS[i], r = 6 + (Math.sin(t * 5 + i * 2.1) > 0.2 ? 1 : 0);
        ctx.globalAlpha = 0.16; ellipse(ctx, x, y, r, r, C.f); ctx.globalAlpha = 0.14; ellipse(ctx, x, y, r - 3, r - 3, C.Y); ctx.globalAlpha = 1;
      }
      // specks of light floating in the warm air
      ctx.fillStyle = C.f;
      for (const m of motes) {
        const x = (m.x + Math.sin(t * 0.3 + m.s) * 10 + t * m.v) % WORLD.w, y = m.y + Math.sin(t * 0.5 + m.s * 2) * 6;
        if (Math.sin(t * 1.3 + m.s * 3) > -0.3) ctx.fillRect(Math.round(x), Math.round(y), 1, 1);
      }
      for (const p of particles) if (p.top) drawParticle(ctx, p);
      ctx.restore();
    },
  };

  function drawParticle(ctx, p) {
    const left = 1 - p.age / p.life;
    if (left < 0.25 && Math.floor(p.age * 20) % 2) return;       // blink out instead of fading, to stay crisp
    if (p.sprite) spr(ctx, p.sprite, p.x, p.y);
    else { ctx.fillStyle = p.color; ctx.fillRect(Math.round(p.x), Math.round(p.y), 1, 1); }
  }
  return world;
}
