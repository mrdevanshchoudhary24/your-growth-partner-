# Devansh | Your Growth Partner — website

Live: https://devanshyourgrowthpartner.online (Cloudflare Pages)

- Main pages are made by `tools/build.py`. Change text there, then run `python3 tools/build.py`.
- Look and behaviour: `assets/site.css`, `assets/site.js`.
- Sample websites: `samples/` (list in `samples/index.html`).
- Enquiry form saves to Supabase, project `devansh-growth-partner`, table `enquiries`. Visitors can only add; read them in the Supabase dashboard.
- `_headers`: caching, and noindex for single samples (they are fictional businesses).
- The before/after clips are loaded from devanshyourgrowthpartner.pages.dev. Do not delete that Cloudflare project until they are copied here.
- Cloudflare settings: no build command, output folder `/`.
- Admin page: `/admin/` (files in `admin/`). Needs the owner's login; `/admin/?demo` shows made-up data and saves nothing. Its tables and access rules are in `supabase/2026-12-25-admin.sql`: only users listed in the `admins` table can read or change anything.
- Prices: Devansh changes them in `/admin/`, Prices tab (table `prices`). `functions/_middleware.js` puts them into the pages in `_routes.json` using `tpl/`, which `tools/build.py` writes. In `tools/build.py` write a price as `₹[[reel]]`; keys and fallback amounts are in `admin/prices.json`.
