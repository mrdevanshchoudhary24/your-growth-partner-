// Lightweight helpers for the fast, mobile-first samples (no 3D, no libraries).
export const WA_NUM = '919636396321';
export const wa = text => `https://wa.me/${WA_NUM}?text=${encodeURIComponent(text)}`;
export const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const inr = n => '₹' + Math.round(n).toLocaleString('en-IN');

// every a.wa opens Devansh's WhatsApp with a message naming this demo
export function waLinks(kind, brand) {
  const intro = `Hi Devansh, I saw the ${kind} demo website (${brand}).`;
  const url = wa(`${intro} I want a website like this for my business.`);
  $$('a.wa').forEach(a => { a.href = url; a.target = '_blank'; a.rel = 'noopener'; });
  return (detail) => wa(`${intro} ${detail} I want a website like this for my business.`);
}
export function openWA(url) { window.open(url, '_blank', 'noopener'); }

// .rv elements fade/slide in once when they reach the screen
export function reveal(sel = '.rv') {
  const els = $$(sel);
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(e => e.classList.add('in')); return; }
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
  els.forEach(e => io.observe(e));
}
// [data-count="1200"] counts up when visible
export function counters() {
  const io = new IntersectionObserver(es => es.forEach(x => {
    if (!x.isIntersecting) return; io.unobserve(x.target);
    const el = x.target, to = +el.dataset.count, suf = el.dataset.suf || '', pre = el.dataset.pre || '', t0 = performance.now(), D = reduce ? 1 : 1200;
    const step = t => { const k = Math.min(1, (t - t0) / D), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + Math.round(to * e).toLocaleString('en-IN') + suf; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }), { threshold: .4 });
  $$('[data-count]').forEach(e => io.observe(e));
}
// <details>-free accordion: .acc > button + .acc-b
export function accordion(sel = '.acc') {
  $$(sel).forEach(a => { const b = $('button', a), body = $('.acc-b', a);
    b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', () => { const open = b.getAttribute('aria-expanded') === 'true'; b.setAttribute('aria-expanded', !open); body.style.maxHeight = open ? '0px' : body.scrollHeight + 'px'; }); });
}
// tabs: [role=tablist] buttons with data-tab, panels [data-panel]
export function tabs(root, onChange) {
  const btns = $$('[data-tab]', root);
  const set = id => { btns.forEach(b => b.setAttribute('aria-selected', b.dataset.tab === id)); $$('[data-panel]', root).forEach(p => p.hidden = p.dataset.panel !== id); onChange && onChange(id); };
  btns.forEach(b => b.addEventListener('click', () => set(b.dataset.tab)));
  return set;
}
// small toast at the bottom
let toastT;
export function toast(msg) {
  let t = $('.toast'); if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
  t.textContent = msg; t.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), 1800);
}
// header gets a solid background once you scroll
export function stickyHeader(sel = 'header.top') { const h = $(sel); if (!h) return; const f = () => h.classList.toggle('solid', scrollY > 30); addEventListener('scroll', f, { passive: true }); f(); }
