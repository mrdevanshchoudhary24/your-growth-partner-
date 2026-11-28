# Devansh — Your Growth Partner · Website Building landing page

Static site (HTML + CSS, no build step).

- `index.html` — Website Building landing page (samples, what you get, packages, process, FAQ).
- `samples/<id>/` — 8 concept demo websites: 6 premium "hero object" brand-style sites (filter coffee, mithai, A2 ghee, gym, salon, grocery — built by `_build_premium.py` with AI product renders) + 2 classic sites (clinic, coaching — `_build.py`). Fictional businesses, clearly labelled "Concept demo". Their WhatsApp buttons open Devansh's WhatsApp with a message naming the demo.
- `samples/_build.py` — regenerates the demo sites from data: `python3 samples/_build.py`.
- `agency.html` — previous full-agency page (growth system, reels, ads).
- Photos in samples: Pexels (free licence).

Hosting: GitHub Pages (Settings → Pages → Deploy from branch `main` / root) or Vercel (Framework: Other, no build).
