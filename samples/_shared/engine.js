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
// phones: the address bar showing/hiding must not trigger a full recalculation
ScrollTrigger.config({ ignoreMobileResize: true });

export function waLinks(kind, brand) {
  const url = 'https://wa.me/919636396321?text=' + encodeURIComponent(`Hi Devansh, I saw the ${kind} demo website (${brand}). I want a website like this for my business.`);
  document.querySelectorAll('a.wa').forEach(a => { a.href = url; a.target = '_blank'; a.rel = 'noopener'; });
  return url;
}
export function waTo(text) { return 'https://wa.me/919636396321?text=' + encodeURIComponent(text); }

export let lenis = null;
export function smooth(lerp = 0.09) {
  if (reduce || !fine) return null;   // touch devices: native scrolling is the smoothest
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
  // quality: phones start at 1x pixels, desktops up to 1.75x; adapts to the device's real speed
  const maxDpr = Math.min(devicePixelRatio, mobile ? 1.25 : 1.75), minDpr = mobile ? .6 : .8;
  let dpr = mobile ? Math.min(1, maxDpr) : maxDpr;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: !mobile, alpha, powerPreference: 'high-performance' });
  renderer.setPixelRatio(dpr);
  let W = innerWidth, H = mobile ? Math.max(innerHeight, screen.height || 0) : innerHeight;   // phones: size once to the tallest viewport so the URL bar never forces a resize
  renderer.setSize(W, H, false); canvas.style.height = mobile ? H + 'px' : '100%';
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = exposure;
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.debug.checkShaderErrors = false;
  const scene = new THREE.Scene();
  let VH = innerHeight;   // the framing height; on phones the canvas extends below it
  const camera = new THREE.PerspectiveCamera(fov, W / VH, 0.1, 100);
  camera.position.set(0, 0, z);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(renderer), envBlur).texture; pmrem.dispose();
  const fit = () => { camera.aspect = W / VH; if (mobile) camera.setViewOffset(W, VH, 0, 0, W, H); camera.updateProjectionMatrix(); };
  fit();
  addEventListener('resize', () => {
    if (mobile && innerWidth === W) return;            // height-only change = URL bar, ignore
    W = innerWidth; VH = innerHeight; H = mobile ? Math.max(innerHeight, screen.height || 0) : innerHeight;
    renderer.setSize(W, H, false); canvas.style.height = mobile ? H + 'px' : '100%'; fit();
  });
  // pause while a solid section covers the screen ([data-cover]) or the site says nothing is on screen
  let covers = 0, idleFn = null, idleDrawn = false;
  document.querySelectorAll('[data-cover]').forEach(el => ScrollTrigger.create({ trigger: el, start: 'top top', end: 'bottom bottom', onToggle: s => { covers += s.isActive ? 1 : -1; } }));
  const fns = []; let last = performance.now(), first = true, acc = 0, n = 0, calm = 0;
  const loop = now => {
    requestAnimationFrame(loop);
    const dt = Math.min((now - last) / 1000, .05), raw = now - last; last = now;
    if (document.hidden) return;
    if (first) {   // compile every shader and upload every texture up front, so nothing stutters mid-scroll
      first = false; scene.traverse(o => { const ms = Array.isArray(o.material) ? o.material : o.material ? [o.material] : [];
        ms.forEach(m => ['map', 'bumpMap', 'alphaMap'].forEach(k => m[k] && renderer.initTexture(m[k]))); });
      renderer.compile(scene, camera);
      // draw once with culling off so every program is linked now, not when an object first scrolls into view
      const culled = []; scene.traverse(o => { if (o.frustumCulled) { culled.push(o); o.frustumCulled = false; } });
      renderer.render(scene, camera); culled.forEach(o => o.frustumCulled = true);
    }
    const idle = covers > 0 || (idleFn && idleFn());
    if (idle && idleDrawn) return;
    fns.forEach(f => f(dt, now / 1000));
    renderer.render(scene, camera); idleDrawn = idle;
    // adaptive resolution: drop pixels when frames are slow, add them back when there is headroom
    acc += raw; n++;
    if (acc > 1000) { const avg = acc / n; acc = 0; n = 0;
      calm = avg < 12 ? calm + 1 : 0;      // only add pixels back after 3 smooth seconds in a row
      const next = avg > 24 ? Math.max(minDpr, dpr * .8) : calm >= 3 ? Math.min(maxDpr, dpr * 1.1) : dpr;
      if (next > dpr) calm = 0;
      if (Math.abs(next - dpr) > .04) { dpr = next; renderer.setPixelRatio(dpr); renderer.setSize(W, H, false); canvas.style.height = mobile ? H + 'px' : '100%'; } }
  };
  requestAnimationFrame(loop);
  return { renderer, scene, camera, onFrame: f => fns.push(f), idleWhen: f => { idleFn = f; } };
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
export function lathe(points, seg = mobile ? 48 : 96) { return new THREE.LatheGeometry(points.map(([r, y]) => new THREE.Vector2(r, y)), seg); }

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
  let on = false; ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => { const v = s.scroll() > innerHeight * .8; if (v !== on) { on = v; fl.classList.toggle('on', v); } } });
}
export function counters(sel = '[data-c]') {
  document.querySelectorAll(sel).forEach(b => {
    const n = +b.dataset.c, suf = b.dataset.s || '', pre = b.dataset.p || '';
    ScrollTrigger.create({ trigger: b, start: 'top 88%', once: true, onEnter: () => gsap.to({ v: 0 }, { v: n, duration: 1.6, ease: 'power3.out', onUpdate() { b.textContent = pre + Math.round(this.targets()[0].v).toLocaleString('en-IN') + suf; } }) });
  });
}
// run once the page is ready (or after a fallback timeout)
export function ready(fn) { let done = false; const go = () => { if (!done) { done = true; fn(); } }; addEventListener('load', go); setTimeout(go, 2600); if (document.readyState === 'complete') go(); }
