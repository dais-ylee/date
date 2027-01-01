// How his answers and his note leave the garden.
// Which way is used depends on the `send` settings in content.js:
//   accessKey: the letter is emailed to her by Web3Forms, and he only presses one button.
//   email:     his own mail app opens with the letter filled in, addressed to her.
//   neither:   his phone's share sheet opens, or the letter is copied for him to paste.
const SERVICE = 'https://api.web3forms.com/submit';

export function sendWay(settings) {
  const s = settings || {};
  if ((s.accessKey || '').trim()) return 'service';
  if ((s.email || '').trim()) return 'mailto';
  return 'share';
}

// Answers with one of: 'sent', 'mailapp', 'shared', 'copied', 'cancelled', 'manual', 'failed'.
export async function sendLetter(settings, { subject, text, fromName }) {
  const way = sendWay(settings);
  if (way === 'service') {
    try {
      const res = await fetch(SERVICE, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ access_key: settings.accessKey.trim(), subject, from_name: fromName, message: text }),
      });
      const json = await res.json().catch(() => null);
      return res.ok && json && json.success ? 'sent' : 'failed';
    } catch (e) { return 'failed'; }
  }
  if (way === 'mailto') {
    const q = `subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`;
    try { window.location.href = `mailto:${encodeURIComponent(settings.email.trim())}?${q}`; return 'mailapp'; }
    catch (e) { return 'manual'; }
  }
  if (navigator.share) {
    try { await navigator.share({ text }); return 'shared'; }
    catch (e) { if (e && e.name === 'AbortError') return 'cancelled'; }
  }
  try { await navigator.clipboard.writeText(text); return 'copied'; }
  catch (e) { return 'manual'; }
}
