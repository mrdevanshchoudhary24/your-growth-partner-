# Devansh — Your Growth Partner · Website Building landing page

Static site (HTML + CSS, no build step).

- `index.html` — Website Building landing page (samples, what you get, packages, process, FAQ).
- `samples/<id>/` — 8 concept demo websites. 6 are hand-built scroll-driven 3D sites (Three.js + GSAP ScrollTrigger + Lenis, all 3D modelled in code, no video credits): `gym`, `filter-coffee`, `mithai`, `ghee`, `salon`, `grocery`. Shared code: `samples/_shared/engine.js`, `samples/_shared/base.css`, libraries in `samples/_shared/vendor/`. 2 classic sites (`clinic`, `coaching`) come from `samples/_build.py`. All are fictional businesses, clearly labelled "Concept demo"; every WhatsApp button opens Devansh's WhatsApp with a message naming the demo. The 3D pages use ES modules, so open them through a web server (GitHub Pages / `python3 -m http.server`), not by double-clicking the file.
- `samples/_build.py` — regenerates the demo sites from data: `python3 samples/_build.py`.
- `agency.html` — previous full-agency page (growth system, reels, ads).
- Photos in samples: Pexels (free licence).

Hosting: GitHub Pages (Settings → Pages → Deploy from branch `main` / root) or Vercel (Framework: Other, no build).
