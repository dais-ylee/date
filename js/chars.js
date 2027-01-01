// The two characters: a pale tan sprout (him) and a white daisy with round glasses (her).
// Their drawings are in art/tokens.py and end up on assets/sprites.png.
import { ATLAS, PALETTE } from './data.js';
import { ellipse } from './world.js';

export function createChar(who, spr) {
  const c = {
    who, x: 0, y: 0, facing: 'front', moving: false, emote: 'idle', t: Math.random() * 3,
    setEmote(e) { if (c.emote !== e) { c.emote = e; c.t = 0; } },
    face(dx, dy) {
      if (Math.abs(dx) < 0.01 && Math.abs(dy) < 0.01) return;
      c.facing = Math.abs(dx) > Math.abs(dy) * 1.2 ? (dx < 0 ? 'left' : 'right') : (dy < 0 ? 'back' : 'front');
    },
    update(dt, moving) { c.t += dt; c.moving = moving; },
    draw(ctx) {
      const jump = c.emote === 'cheer' ? Math.round(Math.abs(Math.sin(c.t * 6.5)) * 7) : 0;
      ellipse(ctx, c.x, c.y, jump ? 5 : 6, 2, PALETTE.J);
      let name;
      if (c.emote === 'cheer') name = `${who}_cheer_${Math.floor(c.t * 6) % 2}`;
      else if (c.emote === 'wave') name = `${who}_wave_${Math.floor(c.t * 5) % 2}`;
      else if (c.moving) name = `${who}_${c.facing}_walk_${Math.floor(c.t * 8) % 4}`;
      else name = `${who}_${c.facing}_idle_${Math.floor(c.t * 1.8) % 2}`;
      if (!ATLAS[name]) name = `${who}_front_idle_0`;
      spr(ctx, name, c.x, c.y - jump);
    },
  };
  return c;
}
