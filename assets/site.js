const $$ = (s, r = document) => [...r.querySelectorAll(s)], $ = s => document.querySelector(s);
const WA = t => 'https://wa.me/919636396321?text=' + encodeURIComponent('Hi Devansh, ' + t);

// Hero: choose a business, then use its sample website inside the phone (small screens open it full page)
const phone = $('.phone');
if (phone) {
  const img = $('.phone > img'), tap = $('.tap'), btns = $$('.pick button');
  let id = btns[0].dataset.id;
  const load = () => { const f = document.createElement('iframe'); f.src = `/samples/${id}/`; f.title = `${id.replace('-', ' ')} sample website`; phone.append(f); tap.hidden = true; tap.style.display = 'none'; };
  btns.forEach(b => b.addEventListener('click', () => {
    const live = $('.phone iframe'); if (live) live.remove();
    btns.forEach(x => x.setAttribute('aria-pressed', x === b));
    id = b.dataset.id; img.src = `/assets/samples/thumbs/${id}.webp`; img.alt = `${b.textContent} sample website on a phone`; tap.href = `/samples/${id}/`;
    if (live) load();
  }));
  tap.addEventListener('click', e => { if (innerWidth > 960) { e.preventDefault(); load(); } });
}

// One video at a time, and the before/after switch
const vids = $$('video[controls]');
vids.forEach(v => v.addEventListener('play', () => vids.forEach(o => o !== v && o.pause())));
$$('.seg button').forEach(b => b.addEventListener('click', () => {
  if (b.getAttribute('aria-pressed') === 'true') return;
  $$('.seg button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const v = $('#ba'); v.poster = b.dataset.poster; v.src = b.dataset.src; v.play().catch(() => {});
}));

// Enquiry form: saved in Supabase, then offered on WhatsApp
const form = $('#enquiry');
if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(form)), out = $('.out'), btn = $('#enquiry button');
  const wa = WA(`I am ${d.name}. I need: ${d.service}. ${d.message || ''}`.trim());
  const say = (t, l) => { out.textContent = t + ' '; const a = document.createElement('a'); a.href = wa; a.target = '_blank'; a.rel = 'noopener'; a.textContent = l; out.append(a); };
  if (d.website) return;
  btn.disabled = true; btn.textContent = 'Sending…';
  try {
    const r = await fetch(form.dataset.url + '/rest/v1/enquiries', { method: 'POST', headers: { apikey: form.dataset.key, 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify({ name: d.name.trim(), phone: d.phone.trim(), service: d.service, message: (d.message || '').trim() || null, page: location.pathname }) });
    if (!r.ok) throw new Error(r.status);
    form.reset(); say('Enquiry sent. I will message you on WhatsApp.', 'Message me now instead');
  } catch { say('Your enquiry was not sent. Check your internet and try again, or', 'send it on WhatsApp'); }
  btn.disabled = false; btn.textContent = 'Send enquiry';
});
