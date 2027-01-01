// The story, start to finish:
// title → she explains → he gathers six pages and answers each → puzzle → magic → invitation → yes.
import { CONTENT } from './content.js';
import { WORLD, PAGE_SPOTS, WAYPOINTS, PALETTE } from './data.js';
import { buildWorld } from './world.js';
import { createChar } from './chars.js';
import { sendLetter, sendWay } from './send.js';
import { Controls } from './controls.js';
import { Music } from './music.js';
import { UI } from './ui.js';
import { Puzzle } from './puzzle.js';

const SAVE_KEY = 'garden-library-save-v1';
const PAGES = CONTENT.pages.slice(0, PAGE_SPOTS.length);
const TOTAL = PAGES.length;
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

// What is remembered between visits, on his device only.
const fresh = () => ({ collected: [], answers: {}, drafts: {}, puzzleDone: false, saidYes: false, note: '', sent: false, musicOn: true });
let state = fresh();

function loadSaved() {
  try {
    const raw = localStorage.getItem(SAVE_KEY);
    if (raw) return JSON.parse(raw);
  } catch (e) { /* storage can be unavailable; the game still works */ }
  return null;
}
function save() {
  try { localStorage.setItem(SAVE_KEY, JSON.stringify(state)); } catch (e) { /* see above */ }
}
function adopt(saved) {
  if (!saved || typeof saved !== 'object') return;
  const ids = new Set(PAGES.map((p) => p.id));
  state = { ...fresh(), ...saved };
  state.collected = (saved.collected || []).filter((id) => ids.has(id));
  state.answers = saved.answers || {};
  state.drafts = saved.drafts || {};
}

const ui = new UI(CONTENT);
const music = new Music(CONTENT.music);
ui.onTick = () => music.tick();

async function start(hotData) {
  adopt(hotData && Object.keys(hotData).length ? hotData : loadSaved());
  window.claude?.hot?.snapshot?.(() => state);

  const canvas = document.getElementById('scene');
  const ctx = canvas.getContext('2d');
  let world;
  try { world = await buildWorld(); } catch (e) { console.error(e); ui.fail(); return; }

  const him = createChar('him', world.spr);
  const her = createChar('her', world.spr);
  [him.x, him.y] = WORLD.start;
  [her.x, her.y] = WORLD.herStart;
  him.facing = 'back';

  const pages = world.pages;
  pages.forEach((page, i) => { page.data = PAGES[i]; page.collected = state.collected.includes(PAGES[i].id); });

  const controls = new Controls(canvas, document.getElementById('stick'), document.getElementById('knob'));
  controls.onAction = () => ui.pressAction();

  // ── the screen: big square pixels, always a whole number of real pixels each ──
  let vw = 160, vh = 280, portrait = true;
  function resize() {
    const w = window.innerWidth, h = window.innerHeight, dpr = window.devicePixelRatio || 1;
    portrait = h > w;
    const across = portrait ? 150 : 190;                       // about how many game pixels fit the short side
    let real = Math.max(1, Math.round((Math.min(w, h) * dpr) / across));
    while ((w * dpr) / real > WORLD.w || (h * dpr) / real > WORLD.h) real++;      // never show past the edge of the garden
    const scale = real / dpr;
    vw = Math.ceil(w / scale); vh = Math.ceil(h / scale);
    canvas.width = vw; canvas.height = vh;
    canvas.style.width = vw * scale + 'px'; canvas.style.height = vh * scale + 'px';
    ctx.imageSmoothingEnabled = false;
  }
  window.addEventListener('resize', resize);
  resize();

  // ── the flow of the story ──
  let phase = 'title';
  const found = () => state.collected.length;
  const allFound = () => found() >= TOTAL;
  const herName = CONTENT.herName || 'Her';
  const [LX, LY] = WORLD.lectern, [GX, GY] = WORLD.gramophone, [MX, MY] = WORLD.mailbox;
  let herLine = 0;
  let makeRoom = false;   // true while the invitation or the card after it needs space on screen
  const herAI = { mode: 'wait', tx: her.x, ty: her.y, pause: 1.5 };
  const timeline = [];
  let clock = 0;
  const at = (delay, fn) => timeline.push({ t: clock + delay, fn });
  const cam = { x: 0, y: 0, mode: 'title', snap: true };

  ui.setPages(found(), TOTAL);
  ui.setMusic(state.musicOn);
  music.on = state.musicOn;
  world.musicPlaying = false;
  ui.onMusic(() => toggleMusic());
  function toggleMusic() {
    state.musicOn = !state.musicOn;
    music.start();
    music.setOn(state.musicOn);
    ui.setMusic(state.musicOn);
    world.musicPlaying = state.musicOn;
    save();
  }

  const puzzle = new Puzzle({
    imageSrc: CONTENT.puzzle.image,
    onSnap: (i) => music.snap(i),
    onDone: () => finishPuzzle(),
  });
  document.getElementById('puzzle-title').textContent = CONTENT.puzzle.title;
  document.getElementById('puzzle-caption').textContent = CONTENT.puzzle.caption;
  document.getElementById('puzzle-close').onclick = () => { document.getElementById('puzzle').classList.add('hidden'); };

  const hasProgress = found() > 0 || state.puzzleDone;
  ui.showTitle({ hasProgress }, enter, () => {
    state = fresh();
    save();
    try { localStorage.removeItem(SAVE_KEY); } catch (e) { /* fine */ }
    location.reload();
  });

  function enter() {
    music.start();
    music.setOn(state.musicOn);
    world.musicPlaying = state.musicOn;
    ui.showHud(true);
    cam.mode = 'follow';
    controls.enabled = true;
    if (state.saidYes) {
      world.setBloomed();
      phase = 'free';
      herAI.mode = 'wander';
    } else if (state.puzzleDone) {
      ui.showHud(false);
      world.setBloomed();
      poseTogether();
      cam.mode = 'stage';
      makeRoom = true;
      phase = 'invite';
      at(1.6, () => ui.showInvite(sayYes));
    } else if (found() > 0) {
      phase = 'explore';
      herAI.mode = 'wander';
      world.setLecternGlow(allFound() ? 1 : 0);
      ui.toast(allFound() ? 'Bring the pages to the big book under the tree.' : 'Welcome back. The pages are still waiting.');
    } else {
      phase = 'intro';
      her.setEmote('wave');
      at(1.1, () => ui.say(herName, CONTENT.intro, () => {
        her.setEmote('idle');
        phase = 'explore';
        herAI.mode = 'wander';
        herAI.pause = 2.5;
        ui.toast('Drag anywhere to walk. Look for the glowing pages.', 5200);
      }));
    }
  }

  function openPage(page) {
    controls.release();
    ui.openPage(page.data, found(), TOTAL, state.drafts[page.data.id] ?? state.answers[page.data.id], {
      onDraft: (v) => { state.drafts[page.data.id] = v; save(); },
      onLater: () => {},
      onKeep: (answer) => {
        state.answers[page.data.id] = answer;
        delete state.drafts[page.data.id];
        if (!state.collected.includes(page.data.id)) state.collected.push(page.data.id);
        save();
        page.collected = true;
        music.pickup(found() - 1);
        world.burst(page.x, page.y - 8, 46, 46);
        ui.setPages(found(), TOTAL);
        if (allFound()) {
          world.setLecternGlow(1);
          at(0.9, () => ui.say(herName, [CONTENT.herAllFound]));
        } else {
          ui.toast(`${found()} of ${TOTAL} pages found`, 2400);
        }
      },
    });
  }

  function talkToHer() {
    controls.release();
    herAI.mode = 'talk';
    let lines;
    if (phase === 'free') lines = [CONTENT.herAfterYes];
    else if (allFound()) lines = [CONTENT.herAllFound];
    else {
      // point him at the nearest page he has not found yet
      const left = pages.filter((p) => !p.collected);
      left.sort((a, b) => Math.hypot(a.x - him.x, a.y - him.y) - Math.hypot(b.x - him.x, b.y - him.y));
      lines = [CONTENT.herLines[herLine++ % CONTENT.herLines.length], left[0].data.hint];
    }
    ui.say(herName, lines, () => { herAI.mode = 'wander'; herAI.pause = 1.2; });
  }

  function openPuzzle() {
    controls.release();
    document.getElementById('puzzle').classList.remove('hidden');
    puzzle.open();
  }

  // the two of them side by side in front of the big book
  function poseTogether() {
    him.x = LX - 17; him.y = LY + 16; her.x = LX + 17; her.y = LY + 16;
    him.facing = her.facing = 'front';
    herAI.mode = 'pose';
  }

  function finishPuzzle() {
    state.puzzleDone = true;
    save();
    phase = 'magic';
    controls.enabled = false;
    controls.release();
    ui.setAction(null);
    music.sparkle();
    ui.flash(() => {
      // while the screen is bright: close the puzzle and set the stage
      document.getElementById('puzzle').classList.add('hidden');
      ui.showHud(false);
      poseTogether();
      world.setLecternGlow(1);
      cam.mode = 'stage';
      cam.snap = true;
    }, () => {
      world.bloom();
      world.burst(LX, LY - 20, 150, 90);
      at(0.5, () => { him.setEmote('cheer'); her.setEmote('cheer'); });
      at(0.9, () => world.burst(LX, LY - 20, 90, 60));
      for (let i = 0; i < 10; i++) at(1.4 + i * 0.42, () => world.heart(LX, LY - 14));
      at(2.4, () => world.burst(LX, LY - 34, 70, 50));
      at(4.7, () => { makeRoom = true; });
      at(5.4, () => { him.setEmote('idle'); her.setEmote('idle'); world.setLecternGlow(0.35); });
      at(6.2, () => { phase = 'invite'; ui.showInvite(sayYes); });
    });
  }

  function sayYes() {
    state.saidYes = true;
    save();
    phase = 'yes';
    music.yes();
    him.setEmote('cheer'); her.setEmote('cheer');
    world.burst(LX, LY - 24, 170, 90);
    for (let i = 0; i < 14; i++) at(0.15 + i * 0.22, () => world.heart(LX, LY - 10));
    at(3.6, () => { him.setEmote('idle'); her.setEmote('idle'); openAfter(); });
  }

  // The last card: his own note, and the button that sends everything to her.
  function openAfter() {
    const roaming = phase === 'free';
    if (roaming) ui.showHud(false);
    ui.showAfter({
      note: state.note,
      sent: state.sent,
      onNote: (v) => { state.note = v; save(); },
      letter: letterText,
      send: () => sendLetter(CONTENT.send, { subject: CONTENT.send && CONTENT.send.subject ? CONTENT.send.subject : 'A letter from the Garden Library', text: letterText(), fromName: CONTENT.hisName || 'The Garden Library' }),
      onSent: () => {
        state.sent = true; save();
        him.setEmote('cheer'); her.setEmote('cheer');
        for (let i = 0; i < 8; i++) at(0.1 + i * 0.2, () => world.heart((him.x + her.x) / 2, Math.min(him.y, her.y) - 12));
        at(2.4, () => { him.setEmote('idle'); her.setEmote('idle'); });
      },
      onStay: () => {
        phase = 'free';
        cam.mode = 'follow';
        makeRoom = false;
        controls.enabled = true;
        herAI.mode = 'wander';
        if (!roaming) herAI.pause = 2;
        ui.showHud(true);
        world.setLecternGlow(0);
        if (!state.sent) ui.toast(CONTENT.afterYes.later, 5200);
      },
    });
  }

  function letterText() {
    const lines = [CONTENT.afterYes.shareIntro, ''];
    PAGES.forEach((p, i) => { lines.push(`${i + 1}. ${p.question}`, state.answers[p.id] || '(no answer)', ''); });
    const note = (state.note || '').trim();
    if (note) lines.push(CONTENT.afterYes.noteIntro, note, '');
    return lines.join('\n').trim();
  }

  // ── what is close enough to use ──
  function nearest() {
    let best = null, bestD = 1e9;
    const far = (x, y) => Math.hypot(x - him.x, y - him.y);
    const offer = (d, reach, label, fn) => { if (d < reach && d < bestD) { bestD = d; best = { label, fn }; } };
    if (phase === 'explore') {
      for (const page of pages) {
        if (!page.collected) offer(far(page.x, page.y), 20, 'Read the page', () => openPage(page));
      }
      const dl = far(LX, LY + 6);
      if (allFound()) offer(dl - 5, 26, 'Place the pages', openPuzzle);
      else offer(dl, 24, 'Look at the book', () => ui.say(herName, [CONTENT.lecternNotReady]));
    }
    offer(far(her.x, her.y) + 3, 26, `Talk to ${herName}`, talkToHer);
    offer(far(GX, GY + 4) + 2, 26, state.musicOn ? 'Pause the music' : 'Play the music', toggleMusic);
    // the red mailbox by the gate: empty before the invitation, and the place to post his letter after it
    if (phase === 'free') offer(far(MX, MY - 4), 22, state.sent ? 'Look in the mailbox' : 'Post your letter', openAfter);
    else offer(far(MX, MY - 4), 20, 'Look in the mailbox', () => ui.say(herName, [CONTENT.mailboxEmpty]));
    return best;
  }

  // ── walking, and not walking through things ──
  const B = WORLD.bounds;
  function blocked(x, y, pad = 4) {
    if (x < B[0] || x > B[2] || y < B[1] || y > B[3]) return true;
    for (const s of world.solids) if (x + pad > s[0] && x - pad < s[2] && y > s[1] && y - 3 < s[3]) return true;
    return false;
  }
  function step(c, dx, dy) {
    let moved = false;
    if (dx && !blocked(c.x + dx, c.y)) { c.x += dx; moved = true; }
    if (dy && !blocked(c.x, c.y + dy)) { c.y += dy; moved = true; }
    return moved;
  }

  function updateHim(dt) {
    controls.enabled = (phase === 'explore' || phase === 'free') && !ui.busy;
    controls.read();
    const push = Math.hypot(controls.x, controls.y);
    if (push <= 0.12) return false;
    const speed = 62 * Math.min(1, push * 1.15);
    const ox = him.x, oy = him.y;
    step(him, (controls.x / push) * speed * dt, (-controls.y / push) * speed * dt);
    // do not walk through her
    const dx = him.x - her.x, dy = him.y - her.y, d = Math.hypot(dx, dy * 1.6);
    if (d < 11 && d > 0.001) { const k = 11 / d; const nx = her.x + dx * k, ny = her.y + dy * k; if (!blocked(nx, ny)) { him.x = nx; him.y = ny; } else { him.x = ox; him.y = oy; } }
    him.face(controls.x, -controls.y);
    return true;
  }

  function updateHer(dt) {
    const dx = him.x - her.x, dy = him.y - her.y, near = Math.hypot(dx, dy) < 40;
    if (herAI.mode === 'pose') return false;
    if (herAI.mode === 'wait' || herAI.mode === 'talk' || (herAI.mode === 'wander' && near)) { her.face(dx, dy); return false; }
    if (herAI.pause > 0) { herAI.pause -= dt; return false; }
    const tx = herAI.tx - her.x, ty = herAI.ty - her.y, d = Math.hypot(tx, ty);
    const pick = () => { const w = WAYPOINTS[(Math.random() * WAYPOINTS.length) | 0]; herAI.tx = w[0]; herAI.ty = w[1]; herAI.pause = 1.5 + Math.random() * 3.5; };
    if (d < 3) { pick(); return false; }
    if (!step(her, (tx / d) * 26 * dt, (ty / d) * 26 * dt)) { pick(); return false; }
    her.face(tx, ty);
    return true;
  }

  // ── where the screen looks ──
  function updateCamera(dt, t) {
    let cx, cy, rate = 5;
    if (cam.mode === 'title') {
      cx = LX + Math.sin(t * 0.12) * 18; cy = portrait ? vh / 2 : 112; rate = 1.2;
    } else if (cam.mode === 'stage') {
      cx = LX; cy = LY - 6; rate = 1.6;
      if (makeRoom) {
        // a card is up, or about to be. On a tall screen it sits at the bottom, so the two of them
        // move into the upper part. On a wide screen it sits on the right, so they move left.
        if (portrait) cy = LY + 16 + vh * 0.12; else cx = LX + vw * 0.21;
      }
    } else {
      cx = him.x; cy = him.y - 18;
    }
    const fit = (want, view, size) => (view >= size ? (size - view) / 2 : clamp(want - view / 2, 0, size - view));
    const wx = fit(cx, vw, WORLD.w), wy = fit(cy, vh, WORLD.h);
    const k = cam.snap ? 1 : 1 - Math.exp(-dt * rate);
    cam.x += (wx - cam.x) * k; cam.y += (wy - cam.y) * k;
    cam.snap = false;
  }

  // ── the loop ──
  let last = performance.now();
  function frame(now) {
    requestAnimationFrame(frame);
    const dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    clock += dt;
    for (let i = timeline.length - 1; i >= 0; i--) {
      if (timeline[i].t <= clock) { const e = timeline.splice(i, 1)[0]; e.fn(); }
    }
    him.update(dt, updateHim(dt));
    her.update(dt, updateHer(dt));
    world.update(dt, clock);
    if (phase === 'explore' || phase === 'free') {
      if (ui.busy) ui.setAction(null);
      else { const n = nearest(); ui.setAction(n ? n.label : null, n ? n.fn : null); }
    }
    updateCamera(dt, clock);
    ctx.fillStyle = PALETTE.B;
    ctx.fillRect(0, 0, vw, vh);
    world.draw(ctx, cam, vw, vh, clock, [him, her]);
  }
  requestAnimationFrame(frame);

  // handy while building and testing; harmless otherwise
  window.__game = {
    get state() { return state; }, get phase() { return phase; }, get view() { return { vw, vh, cam }; },
    him, her, world, pages, puzzle, ui, music, content: CONTENT,
    teleport: (x, y) => { him.x = x; him.y = y; },
    press: () => ui.pressAction(),
  };
}

// Inside Claude the page can be refreshed under him, so hand the state across; anywhere else just start.
if (window.claude?.hot?.ready) window.claude.hot.ready((data) => start(data));
else start(window.claude?.hot?.data ?? null);
