// Everything shown on top of the garden: title, speech, pages, invitation.
const $ = (id) => document.getElementById(id);

export class UI {
  constructor(content) {
    this.c = content;
    this.onTick = null;       // small sound when speech advances
    this._lines = null;
    this._actionHandler = null;
    this._toastTimer = 0;

    $('action').addEventListener('click', () => this.pressAction());
    $('dialogue').addEventListener('click', () => this.advance());
    document.title = content.title;
  }

  // true while something is open that should stop him walking
  get busy() {
    return !!this._lines || this._open('page-modal') || this._open('puzzle') || this._open('invite') || this._open('after') || this._open('title');
  }
  _open(id) { return !$(id).classList.contains('hidden'); }
  _show(id) { const e = $(id); e.classList.remove('hidden', 'out'); }
  _hide(id, soft = false) {
    const e = $(id);
    if (!soft) { e.classList.add('hidden'); return; }
    e.classList.add('out');
    setTimeout(() => { e.classList.add('hidden'); e.classList.remove('out'); }, 600);
  }

  // ── title ──
  showTitle({ hasProgress }, onEnter, onRestart) {
    $('title-text').textContent = this.c.title;
    $('title-sub').textContent = this.c.subtitle;
    $('enter-btn').textContent = hasProgress ? 'Continue' : this.c.enterLabel;
    const restart = $('restart-btn');
    restart.classList.toggle('hidden', !hasProgress);
    restart.textContent = 'Start over';
    let armed = false;
    restart.onclick = () => {
      if (!armed) { armed = true; restart.textContent = 'Tap again to erase the answers and start over'; return; }
      onRestart();
    };
    $('enter-btn').onclick = () => { this._hide('title', true); onEnter(); };
    this._show('title');
  }

  // ── HUD ──
  showHud(on = true) { $('hud').classList.toggle('hidden', !on); }
  setPages(found, total) {
    const el = $('pages-count');
    if (el.children.length !== total) {
      el.replaceChildren(...Array.from({ length: total }, () => document.createElement('i')));
    }
    [...el.children].forEach((n, i) => n.classList.toggle('got', i < found));
    el.setAttribute('aria-label', `${found} of ${total} pages found`);
  }
  onMusic(handler) { $('music-btn').addEventListener('click', handler); }
  setMusic(on) { $('music-btn').classList.toggle('off', !on); }

  toast(text, ms = 3600) {
    const el = $('toast');
    el.textContent = text;
    el.classList.remove('hidden');
    el.style.animation = 'none'; void el.offsetWidth; el.style.animation = '';
    clearTimeout(this._toastTimer);
    this._toastTimer = setTimeout(() => el.classList.add('hidden'), ms);
  }

  // ── the one big button ──
  setAction(label, handler) {
    const el = $('action');
    if (!label) {
      if (this._actionHandler) { el.classList.add('hidden'); this._actionHandler = null; this._actionLabel = null; }
      return;
    }
    this._actionHandler = handler;
    if (this._actionLabel !== label) {
      this._actionLabel = label;
      $('action-label').textContent = label;
      el.classList.remove('hidden');
    }
  }
  pressAction() {
    if (this._lines) { this.advance(); return; }
    if (this.busy || !this._actionHandler) return;
    const h = this._actionHandler;
    this.setAction(null);
    h();
  }

  // ── speech ──
  say(name, lines, onDone) {
    this._lines = { name, lines: [...lines], i: 0, onDone };
    this.setAction(null);
    this._renderLine();
    this._show('dialogue');
  }
  _renderLine() {
    const d = this._lines;
    $('dialogue-name').textContent = d.name;
    const el = $('dialogue-text');
    el.textContent = d.lines[d.i];
    el.style.animation = 'none'; void el.offsetWidth; el.style.animation = 'fade .3s steps(3) both';
    this._lineAt = performance.now();
  }
  advance() {
    const d = this._lines;
    if (!d || performance.now() - this._lineAt < 220) return;
    if (this.onTick) this.onTick();
    d.i++;
    if (d.i < d.lines.length) { this._renderLine(); return; }
    this._lines = null;
    this._hide('dialogue');
    if (d.onDone) d.onDone();
  }

  // ── a lost page ──
  openPage(page, index, total, draft, { onDraft, onKeep, onLater }) {
    $('page-num').textContent = `Page ${index + 1} of ${total}`;
    $('page-note').textContent = page.note;
    $('page-sign').textContent = this.c.herName ? `${this.c.herName}` : '';
    $('page-question').textContent = page.question;
    const ta = $('page-answer');
    ta.value = draft || '';
    ta.placeholder = page.placeholder || '';
    const keep = $('page-keep');
    const sync = () => { keep.disabled = ta.value.trim().length === 0; };
    sync();
    ta.oninput = () => { sync(); onDraft(ta.value); };
    keep.onclick = () => {
      const v = ta.value.trim();
      if (!v) return;
      ta.blur();
      this._hide('page-modal');
      onKeep(v);
    };
    $('page-later').onclick = () => { ta.blur(); this._hide('page-modal'); onLater(); };
    this._show('page-modal');
  }

  // ── the bright moment between the puzzle and the bloom ──
  flash(midway, after) {
    const f = $('flash');
    f.classList.add('on');
    setTimeout(() => {
      midway();
      setTimeout(() => { f.classList.remove('on'); if (after) setTimeout(after, 700); }, 450);
    }, 750);
  }

  // ── the invitation ──
  showInvite(onYes) {
    const v = this.c.invitation;
    $('invite-greeting').textContent = this.c.hisName ? `${v.greeting}, ${this.c.hisName}` : v.greeting;
    $('invite-heading').textContent = v.heading;
    $('invite-body').textContent = v.body;
    $('invite-sign').textContent = v.signature || this.c.herName || '';
    const yes = $('invite-yes');
    yes.textContent = v.yesLabel;
    yes.onclick = () => { this._hide('invite', true); onYes(); };
    this._show('invite');
  }

  // The card after "yes": he can add a note, then send everything to her.
  //   note: what he wrote before, if he comes back      onNote(text): keep his note as he types
  //   letter(): the whole letter as text                send(): sends it, answers with how it went
  //   sent: it has already gone                         onSent(), onStay(): what happens next
  showAfter({ note, sent, onNote, letter, send, onSent, onStay }) {
    const a = this.c.afterYes;
    const sendBtn = $('after-send'), status = $('after-status'), box = $('after-text'), ta = $('after-note'), write = $('after-write'), fly = $('after-letter');
    $('after-heading').textContent = a.heading;
    $('after-body').textContent = sent ? a.sent : a.body;
    $('after-note-label').textContent = a.noteLabel;
    ta.placeholder = a.notePlaceholder || '';
    ta.value = note || '';
    ta.oninput = () => onNote(ta.value);
    // while he writes, the card sits at the top of the screen, clear of the phone's keyboard
    const after = $('after');
    after.classList.remove('typing');
    ta.onfocus = () => after.classList.add('typing');
    sendBtn.textContent = a.sendLabel;
    sendBtn.disabled = false;
    status.textContent = '';
    box.classList.add('hidden');
    fly.classList.remove('fly');
    write.classList.toggle('hidden', !!sent);
    sendBtn.classList.toggle('hidden', !!sent);
    const showBox = () => { box.value = letter(); box.classList.remove('hidden'); };
    sendBtn.onclick = async () => {
      ta.blur();
      sendBtn.disabled = true;
      status.textContent = a.sending;
      const how = await send();
      sendBtn.disabled = false;
      after.classList.remove('typing');
      if (how === 'sent') {
        write.classList.add('hidden'); sendBtn.classList.add('hidden'); box.classList.add('hidden');
        const r = sendBtn.closest('.parchment').getBoundingClientRect();          // the letter lifts off from the top of the card
        fly.style.left = `${r.left + r.width / 2}px`; fly.style.top = `${r.top}px`;
        fly.classList.remove('fly'); void fly.offsetWidth; fly.classList.add('fly');
        $('after-body').textContent = a.sent;
        status.textContent = '';
        onSent();
      } else if (how === 'mailapp') { status.textContent = a.mailApp; showBox(); onSent(); }
      else if (how === 'shared') { status.textContent = a.shared; onSent(); }
      else if (how === 'copied') { status.textContent = a.copied; onSent(); }
      else if (how === 'cancelled') { status.textContent = ''; }
      else { status.textContent = how === 'failed' ? a.failed : a.manual; showBox(); if (how === 'manual') { box.focus(); box.select(); } }
    };
    $('after-stay').textContent = a.stayLabel;
    $('after-stay').onclick = () => { ta.blur(); after.classList.remove('typing'); this._hide('after', true); onStay(); };
    this._show('after');
  }

  fail() { this._hide('title'); this._show('nogl'); }
}
