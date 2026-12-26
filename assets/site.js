const $$ = (s, r = document) => [...r.querySelectorAll(s)], $ = s => document.querySelector(s);
const WA = t => 'https://wa.me/919636396321?text=' + encodeURIComponent('Hi Devansh, ' + t);

// Runs a sample website inside a drawn phone. The screen is 390px wide and scaled to fit.
function run(ph, id, name) {
  const v = ph.querySelector('.ph-v'), f = document.createElement('iframe');
  stop(ph);
  f.src = `/samples/${id}/`; f.title = `${name} sample website`;
  const fit = () => { f.style.transform = `scale(${v.clientWidth / 390})`; };
  f.fit = new ResizeObserver(fit); f.fit.observe(v); f.style.opacity = 0;
  f.addEventListener('load', () => {
    const d = f.contentDocument, st = d.createElement('style');
    st.textContent = '.demo-bar,.demo{display:none!important}html{scrollbar-width:none;scroll-behavior:auto!important}::-webkit-scrollbar{display:none}';
    d.head.append(st); f.style.opacity = 1;
    d.querySelectorAll('a[href^="../"]').forEach(a => { a.target = '_top'; });
  });
  v.append(f); return f;
}
function stop(ph) { const f = ph.querySelector('iframe'); if (f) { f.fit.disconnect(); f.remove(); } }
function skin(ph, top, light) { const s = ph.querySelector('.ph-s'); s.style.setProperty('--top', top); s.classList.toggle('lt', light); }
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Hero: the chosen site runs and scrolls by itself until someone takes over
const stage = $('.stage');
if (stage) {
  const ph = stage.querySelector('.ph'), img = ph.querySelector('img'), tap = $('.tap'), btns = $$('.pick button');
  let cur = btns[0], f, seen = true;
  new IntersectionObserver(e => { seen = e[0].isIntersecting; }).observe(stage);
  const play = () => { f = run(ph, cur.dataset.id, cur.textContent); let y = 0, dir = 1, last = 0, mine = f, wait = 1500;
    if (still) return;
    f.addEventListener('load', () => requestAnimationFrame(function step(t) {
      if (mine !== f || stage.classList.contains('on')) return;
      const dt = Math.min(50, t - (last || t)); last = t;
      if (wait > 0) wait -= dt; else if (seen) { const w = f.contentWindow, max = Math.min(2400, w.document.documentElement.scrollHeight - 790); y += dir * dt * .07; if (y >= max) { y = max; dir = -1; wait = 1200; } if (y <= 0) { y = 0; dir = 1; wait = 1200; } w.scrollTo(0, y); }
      requestAnimationFrame(step);
    })); };
  btns.forEach(b => b.addEventListener('click', () => {
    btns.forEach(x => x.setAttribute('aria-pressed', x === b)); cur = b;
    img.src = `/assets/samples/screens/${b.dataset.id}.webp`; img.alt = `${b.textContent} sample website on a phone`; tap.href = `/samples/${b.dataset.id}/`; skin(ph, b.dataset.top, b.dataset.light === '1');
    stage.classList.remove('on'); tap.hidden = false; play();
  }));
  tap.addEventListener('click', e => { e.preventDefault(); if (innerWidth <= 760) return open(cur.dataset.id, cur.textContent, ph); if (!f) play(); stage.classList.add('on'); tap.hidden = true; });
  addEventListener('load', () => setTimeout(() => f || play(), 1200));
}

// Tap any sample: it opens in a large phone and runs there
let box;
function open(id, name, from) {
  if (!box) {
    box = document.createElement('dialog'); box.className = 'play';
    box.innerHTML = '<div class="hold"></div><div class="side"><h2></h2><p>A sample with a fictional business. Scroll it and tap the buttons.</p><a class="btn wa want" target="_blank" rel="noopener">I want this</a><a class="btn line full">Open full page</a><button type="button" class="x">Close</button></div>';
    document.body.append(box);
    box.querySelector('.x').addEventListener('click', () => box.close());
    box.addEventListener('click', e => { if (e.target === box) box.close(); });
    box.addEventListener('close', () => { stop(box.querySelector('.ph')); document.documentElement.style.overflow = ''; });
  }
  const ph = from.cloneNode(true); ph.querySelectorAll('iframe').forEach(x => x.remove());
  box.querySelector('.hold').replaceChildren(ph);
  box.setAttribute('aria-label', `${name} sample website`); box.querySelector('h2').textContent = name;
  box.querySelector('.want').href = WA(`I want a website like the ${name} sample for my business.`); box.querySelector('.full').href = `/samples/${id}/`;
  document.documentElement.style.overflow = 'hidden'; box.showModal(); run(ph, id, name);
}
$$('[data-open]').forEach(a => a.addEventListener('click', e => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); open(a.dataset.open, a.dataset.name, a.querySelector('.ph')); }));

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

/* "Send your requirement": fill the enquiry form's first words */
document.querySelectorAll('[data-pick]').forEach(a => a.addEventListener('click', () => {
  const f = document.getElementById('enquiry'); if (!f) return;
  f.service.value = a.dataset.pick;
  if (!f.message.value) f.message.value = a.dataset.msg;
}));
