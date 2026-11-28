// Shared plumbing for the 3D concept samples: smooth scroll, renderer, helpers.
// Each sample builds its own scene, layout and scroll story on top of this.
import * as THREE from './vendor/three.module.min.js';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';
export { THREE };

export const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const mobile = innerWidth < 900;
export const fine = matchMedia('(pointer: fine)').matches;
const gsap = window.gsap, ScrollTrigger = window.ScrollTrigger;
gsap.registerPlugin(ScrollTrigger);

export function waLinks(kind, brand) {
  const url = 'https://wa.me/919636396321?text=' + encodeURIComponent(`Hi Devansh, I saw the ${kind} demo website (${brand}). I want a website like this for my business.`);
  document.querySelectorAll('a.wa').forEach(a => { a.href = url; a.target = '_blank'; a.rel = 'noopener'; });
  return url;
}
export function waTo(text) { return 'https://wa.me/919636396321?text=' + encodeURIComponent(text); }

export let lenis = null;
export function smooth(lerp = 0.09) {
  if (reduce) return null;
  lenis = new window.Lenis({ lerp, smoothWheel: true });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
  document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    const t = a.getAttribute('href'); if (t.length > 1) { e.preventDefault(); lenis.scrollTo(t, { duration: 1.6 }); }
  }));
  return lenis;
}

// wraps each word of .split headings so they can rise in
export function splitWords(sel = '.split') {
  document.querySelectorAll(sel).forEach(el => {
    el.innerHTML = el.innerHTML.split(/(<br\s*\/?>)/).map(part => part.startsWith('<br') ? part :
      part.replace(/(<em>)?([^<\s]+)(<\/em>)?/g, (m, a, w, b) => `<span class="w"><span>${a || ''}${w}${b || ''}</span></span>`)).join('');
    gsap.from(el.querySelectorAll('.w > span'), { yPercent: 115, rotate: 4, duration: 1.1, stagger: .06, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });
}
export function splitChars(el) { el.innerHTML = [...el.textContent].map(c => c === ' ' ? ' ' : `<span class="ch">${c}</span>`).join(''); return el.querySelectorAll('.ch'); }

export function makeStage(canvas, { exposure = 1, fov = 32, z = 10, envBlur = 0.04, alpha = true } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha });
  renderer.setPixelRatio(Math.min(devicePixelRatio, mobile ? 1.5 : 2));
  renderer.setSize(innerWidth, innerHeight);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = exposure;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(fov, innerWidth / innerHeight, 0.1, 100);
  camera.position.set(0, 0, z);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(renderer), envBlur).texture;
  addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); });
  const fns = []; let last = performance.now();
  const loop = now => { const dt = Math.min((now - last) / 1000, .05); last = now; fns.forEach(f => f(dt, now / 1000)); renderer.render(scene, camera); requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
  return { renderer, scene, camera, onFrame: f => fns.push(f) };
}

// soft radial texture, stops = [[0,'rgba(..)'],[1,'rgba(..)']]
export function radial(stops, size = 128) {
  const c = document.createElement('canvas'); c.width = c.height = size; const x = c.getContext('2d');
  const g = x.createRadialGradient(size / 2, size / 2, 0, size / 2, size / 2, size / 2);
  stops.forEach(([o, col]) => g.addColorStop(o, col)); x.fillStyle = g; x.fillRect(0, 0, size, size);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
export function canvasTex(w, h, draw, repeat) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
  return t;
}
// lathe from [[radius, y], ...]
export function lathe(points, seg = 96) { return new THREE.LatheGeometry(points.map(([r, y]) => new THREE.Vector2(r, y)), seg); }

export const mouse = { x: 0, y: 0, sx: 0, sy: 0 };
addEventListener('pointermove', e => { mouse.x = e.clientX / innerWidth - .5; mouse.y = e.clientY / innerHeight - .5; });
gsap.ticker.add(() => { mouse.sx += (mouse.x - mouse.sx) * .06; mouse.sy += (mouse.y - mouse.sy) * .06; });

export function cursor(sel = '.cursor', hover = 'a, button, .hov') {
  const cur = document.querySelector(sel); if (!cur || !fine || reduce) return;
  const qx = gsap.quickTo(cur, 'x', { duration: .35, ease: 'power3' }), qy = gsap.quickTo(cur, 'y', { duration: .35, ease: 'power3' });
  addEventListener('pointermove', e => { qx(e.clientX); qy(e.clientY); });
  document.querySelectorAll(hover).forEach(el => { el.addEventListener('mouseenter', () => cur.classList.add('big')); el.addEventListener('mouseleave', () => cur.classList.remove('big')); });
}
export function magnetic(sel = '.mag') {
  if (!fine || reduce) return;
  document.querySelectorAll(sel).forEach(b => {
    b.addEventListener('mousemove', e => { const r = b.getBoundingClientRect(); gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .3, y: (e.clientY - r.top - r.height / 2) * .4, duration: .4 }); });
    b.addEventListener('mouseleave', () => gsap.to(b, { x: 0, y: 0, duration: .7, ease: 'elastic.out(1,.4)' }));
  });
}
export function tilt(sel, max = 12) {
  if (!fine || reduce) return;
  document.querySelectorAll(sel).forEach(c => {
    c.addEventListener('mousemove', e => { const r = c.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      c.style.setProperty('--mx', px * 100 + '%'); c.style.setProperty('--my', py * 100 + '%');
      gsap.to(c, { rotateY: (px - .5) * max, rotateX: (.5 - py) * max, duration: .5 }); });
    c.addEventListener('mouseleave', () => gsap.to(c, { rotateY: 0, rotateX: 0, duration: .9, ease: 'elastic.out(1,.5)' }));
  });
}
export function floatButton(sel = '.float') {
  const fl = document.querySelector(sel); if (!fl) return;
  ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => fl.classList.toggle('on', s.scroll() > innerHeight * .8) });
}
export function counters(sel = '[data-c]') {
  document.querySelectorAll(sel).forEach(b => {
    const n = +b.dataset.c, suf = b.dataset.s || '', pre = b.dataset.p || '';
    ScrollTrigger.create({ trigger: b, start: 'top 88%', once: true, onEnter: () => gsap.to({ v: 0 }, { v: n, duration: 1.6, ease: 'power3.out', onUpdate() { b.textContent = pre + Math.round(this.targets()[0].v).toLocaleString('en-IN') + suf; } }) });
  });
}
// run once the page is ready (or after a fallback timeout)
export function ready(fn) { let done = false; const go = () => { if (!done) { done = true; fn(); } }; addEventListener('load', go); setTimeout(go, 2600); if (document.readyState === 'complete') go(); }
