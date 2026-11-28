#!/usr/bin/env python3
"""Builds the concept demo websites in samples/<id>/index.html from the data below.
Every demo is a fictional business, clearly labelled "Concept demo". Its WhatsApp buttons
open Devansh's WhatsApp with a message naming the demo, so a visitor who likes it becomes a lead.
Run: python3 samples/_build.py
"""
import os, urllib.parse, html

ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "919636396321"

def wa(text):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(text)

FONTS = {
    'playfair': ('Playfair Display', 'playfair-700', 700), 'poppins4': ('Poppins', 'poppins-400', 400),
    'poppins6': ('Poppins', 'poppins-600', 600), 'poppins7': ('Poppins', 'poppins-700', 700),
    'oswald': ('Oswald', 'oswald-600', 600), 'lora': ('Lora', 'lora-600', 600),
    'dm4': ('DM Sans', 'dmsans-400', 400), 'dm7': ('DM Sans', 'dmsans-700', 700),
    'fraunces': ('Fraunces', 'fraunces-600', 600), 'inter4': ('Inter', 'inter-400', 400), 'inter7': ('Inter', 'inter-700', 700),
}

SITES = [
  dict(id='cafe', name='Brew & Co.', kind='Café', tagline='Café · Bakery', city='Jaipur',
    fonts=['playfair', 'poppins4', 'poppins6'], head='Playfair Display', body='Poppins',
    c=dict(bg='#faf5ee', ink='#2b1d14', muted='#7a6656', brand='#6b3e26', accent='#d9a066', dark='#1e140e', soft='#f1e6d8'),
    hero='full', hero_img='1307698', radius='18px',
    h1='Fresh coffee, baked every morning.', sub='Hand-brewed coffee, warm bakes and a quiet corner to work. Order ahead on WhatsApp and skip the line.',
    cta='Order on WhatsApp', cta2='See the menu', badges=['Open 8 AM – 11 PM', 'Free Wi-Fi', 'Takeaway & delivery'],
    menu_title='Our menu', menu=[('Cappuccino', 'Silky milk, double shot', '₹160'), ('Cold Brew', '16-hour steep, served on ice', '₹190'),
      ('Butter Croissant', 'Baked fresh at 7 AM', '₹120'), ('Avocado Toast', 'Sourdough, chilli flakes, lime', '₹240'),
      ('Paneer Tikka Sandwich', 'Grilled, with mint chutney', '₹210'), ('Chocolate Brownie', 'Warm, with a scoop of ice cream', '₹180')],
    gallery=['302899', '2074130', '1640772', '2253643', '312418', '1640777'],
    feats=[('☕', 'Single-origin beans', 'Roasted in small batches every week.'), ('🥐', 'Baked in-house', 'Croissants and breads out of the oven by 7 AM.'), ('💻', 'Work-friendly', 'Fast Wi-Fi, charging points, quiet tables.')],
    reviews=[('Ananya', 'Best cold brew in town, and the staff remembers your order.'), ('Rohit', 'Perfect spot to work for a few hours. Great croissants.'), ('Meera', 'Ordered on WhatsApp, coffee was ready when I walked in.')],
    hours=[('Mon – Fri', '8:00 AM – 11:00 PM'), ('Sat – Sun', '9:00 AM – 12:00 AM')]),

  dict(id='clinic', name='CareWell Clinic', kind='Clinic', tagline='Dental & Skin Care', city='Jaipur',
    fonts=['dm4', 'dm7'], head='DM Sans', body='DM Sans',
    c=dict(bg='#f6fbff', ink='#0b2a3c', muted='#4f6b7c', brand='#0b6ea8', accent='#19b6a3', dark='#0b2a3c', soft='#e3f2fb'),
    hero='split', hero_img='3845810', radius='16px',
    h1='Book your visit in 30 seconds.', sub='Gentle dental and skin care with clear prices before treatment. Pick a time, send it on WhatsApp, done.',
    cta='Book appointment', cta2='View treatments', badges=['Mon – Sat, 10 AM – 8 PM', 'Walk-ins welcome', 'Digital X-ray'],
    menu_title='Treatments', menu=[('Dental check-up & cleaning', '30 min', '₹600'), ('Tooth-coloured filling', 'Per tooth', '₹1,200'),
      ('Root canal treatment', 'Single sitting available', '₹4,500'), ('Teeth whitening', 'In-clinic session', '₹6,000'),
      ('Acne treatment plan', 'Consult + first session', '₹1,500'), ('Hydra facial', '45 min', '₹2,800')],
    gallery=['4021775', '4386467', '5452201'],
    feats=[('🦷', 'Painless dentistry', 'Modern anaesthesia and gentle hands.'), ('🧾', 'Price before treatment', 'You know the cost before we start.'), ('🧼', 'Sterilised every time', 'Single-use kits, autoclaved tools.')],
    reviews=[('Priya', 'Root canal done in one sitting, no pain at all.'), ('Vikram', 'They told me the full cost upfront. Very honest clinic.'), ('Sana', 'Booking on WhatsApp was so easy, zero waiting.')],
    hours=[('Mon – Sat', '10:00 AM – 8:00 PM'), ('Sunday', 'By appointment')], form=True),

  dict(id='coaching', name='Bright Path Classes', kind='Coaching institute', tagline='Classes 9–12 · JEE · NEET', city='Jaipur',
    fonts=['poppins4', 'poppins6', 'poppins7'], head='Poppins', body='Poppins',
    c=dict(bg='#f7f8ff', ink='#141a3a', muted='#4c5378', brand='#1d2b64', accent='#ffca28', dark='#141a3a', soft='#e8ebff'),
    hero='split', hero_img='5212345', radius='14px',
    h1='New batches start every month.', sub='Small batches, weekly tests and doubt sessions every day. Get the course details on WhatsApp in one tap.',
    cta='Get course details', cta2='See courses', badges=['Max 25 students a batch', 'Weekly tests', 'Daily doubt classes'],
    menu_title='Courses & batches', menu=[('Class 9–10 Foundation', 'Maths + Science · Mon/Wed/Fri 4–6 PM', '₹2,500/mo'),
      ('Class 11–12 PCM', 'Physics, Chemistry, Maths · 5–8 PM', '₹3,500/mo'), ('Class 11–12 PCB', 'Physics, Chemistry, Biology · 5–8 PM', '₹3,500/mo'),
      ('JEE Main crash course', '60 days · Weekend + daily tests', '₹12,000'), ('NEET crash course', '60 days · Daily MCQ practice', '₹12,000'),
      ('Spoken English', 'Weekend batch · 2 hrs', '₹1,500/mo')],
    gallery=['8613089', '5427648', '289737'],
    feats=[('👥', 'Small batches', 'Every student gets attention.'), ('📝', 'Weekly tests', 'Progress report sent to parents on WhatsApp.'), ('❓', 'Daily doubt class', 'No question goes unanswered.')],
    reviews=[('Parent of Class 10 student', 'The weekly report on WhatsApp keeps us updated.'), ('Aman', 'Doubt classes helped me a lot in Physics.'), ('Kavya', 'Teachers explain slowly and clearly.')],
    hours=[('Mon – Sat', '7:00 AM – 9:00 PM'), ('Sunday', 'Tests only')], form=True),

  dict(id='salon', name='Glow Studio', kind='Salon', tagline='Hair · Skin · Bridal', city='Jaipur',
    fonts=['fraunces', 'inter4', 'inter7'], head='Fraunces', body='Inter',
    c=dict(bg='#fff7f5', ink='#2a1a1f', muted='#7d6168', brand='#b04a6b', accent='#e8b4a0', dark='#2a1a1f', soft='#fbe9e5'),
    hero='full', hero_img='853427', radius='24px',
    h1='Look your best, without the wait.', sub='Haircuts, colour, facials and bridal packages by trained stylists. Book your slot on WhatsApp and walk straight in.',
    cta='Book a slot', cta2='See prices', badges=['Open 10 AM – 9 PM', 'Hygienic tools', 'Bridal packages'],
    menu_title='Rate list', menu=[('Haircut & styling (women)', 'Wash + cut + blow-dry', '₹600'), ('Haircut (men)', 'Cut + wash', '₹250'),
      ('Global hair colour', 'Ammonia-free', '₹2,500'), ('Keratin treatment', 'Shoulder length', '₹4,000'),
      ('Clean-up facial', '45 min', '₹900'), ('Bridal makeup', 'HD, with trial', '₹15,000')],
    gallery=['3065171', '3993449', '3992874'],
    feats=[('✂️', 'Trained stylists', 'Certified team, latest techniques.'), ('🧴', 'Branded products', 'Only sealed, branded products.'), ('⏱️', 'On-time slots', 'Your booking time is your time.')],
    reviews=[('Nisha', 'Best keratin I have had, and the price was as told.'), ('Ritika', 'Booked on WhatsApp, no waiting at all.'), ('Pooja', 'My bridal look was exactly what I wanted.')],
    hours=[('All days', '10:00 AM – 9:00 PM')]),

  dict(id='gym', name='Iron Republic', kind='Gym', tagline='Fitness Club', city='Jaipur',
    fonts=['oswald', 'inter4', 'inter7'], head='Oswald', body='Inter',
    c=dict(bg='#0d0f0c', ink='#f2f5ec', muted='#a4ab9a', brand='#c6ff3d', accent='#c6ff3d', dark='#000000', soft='#171a14', on='#0d0f0c'),
    hero='full', hero_img='1954524', radius='10px', darkmode=True,
    h1='STRONGER EVERY WEEK.', sub='Modern equipment, certified trainers and a plan made for you. Claim a free trial day on WhatsApp.',
    cta='Claim free trial', cta2='See plans', badges=['5 AM – 11 PM', 'Certified trainers', 'Diet plan included'],
    menu_title='Membership plans', menu=[('Monthly', 'Full gym access', '₹1,500'), ('Quarterly', 'Full access + diet plan', '₹4,000'),
      ('Half-yearly', 'Full access + diet + body analysis', '₹7,000'), ('Yearly', 'Everything + 4 PT sessions', '₹12,000'),
      ('Personal training', '12 sessions / month', '₹6,000'), ('Couple plan', 'Monthly, two members', '₹2,600')],
    gallery=['1552242', '703012', '841130'],
    feats=[('🏋️', 'Modern equipment', 'Strength, cardio and functional zones.'), ('🥗', 'Diet plan included', 'With quarterly and longer plans.'), ('🕔', 'Open 5 AM – 11 PM', 'Train before or after work.')],
    reviews=[('Arjun', 'Trainers actually correct your form. Lost 8 kg in 4 months.'), ('Sneha', 'Clean, not crowded in the morning, great vibe.'), ('Karan', 'The free trial day convinced me to join.')],
    hours=[('Mon – Sat', '5:00 AM – 11:00 PM'), ('Sunday', '6:00 AM – 12:00 PM')]),

  dict(id='store', name='Daily Fresh Mart', kind='Grocery store', tagline='Grocery · Fruits · Daily needs', city='Jaipur',
    fonts=['lora', 'dm4', 'dm7'], head='Lora', body='DM Sans',
    c=dict(bg='#f7fbf4', ink='#183018', muted='#55705a', brand='#2e7d32', accent='#f9a825', dark='#183018', soft='#e6f2e1'),
    hero='split', hero_img='264636', radius='18px',
    h1='Your daily groceries, delivered in 60 minutes.', sub='Fresh fruits, vegetables and household needs. Send your list on WhatsApp, we pack and deliver.',
    cta='Order on WhatsApp', cta2='See today\'s offers', badges=['Free delivery above ₹499', 'Open 7 AM – 10 PM', 'UPI & cash'],
    menu_title='Today\'s offers', menu=[('Fresh vegetables combo', 'Onion, tomato, potato · 1 kg each', '₹99'), ('Seasonal fruits', 'Per kg, picked daily', 'from ₹60'),
      ('Atta 10 kg', 'Chakki-fresh', '₹420'), ('Cooking oil 1 L', 'Top brands', '₹145'),
      ('Dairy pack', 'Milk, curd, paneer', '₹150'), ('Monthly ration kit', 'Family of 4', '₹2,999')],
    gallery=['3962285', '1884581', '1050244'],
    feats=[('🚚', '60-minute delivery', 'Within 3 km of the store.'), ('🥬', 'Fresh every morning', 'Fruits and vegetables from the mandi daily.'), ('📲', 'Order on WhatsApp', 'Send a list or a photo of it.')],
    reviews=[('Sunita', 'I just send a photo of my list and it arrives in an hour.'), ('Rahul', 'Vegetables are always fresh. Good prices.'), ('Farah', 'Free delivery makes it easy for the whole month.')],
    hours=[('All days', '7:00 AM – 10:00 PM')]),
]
SITES = [s for s in SITES if s['id'] in ('clinic', 'coaching')]  # cafe/salon/gym/store replaced by _build_premium.py

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 01-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 01-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 012.89 6.99c0 5.45-4.43 9.88-9.88 9.88m8.41-18.3A11.81 11.81 0 0012.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.31-1.65a11.88 11.88 0 005.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z"/></svg>'

def page(s):
    c = s['c']; e = html.escape; dark = s.get('darkmode')
    on = c.get('on', '#fff')
    faces = '\n'.join(f'@font-face {{ font-family: "{FONTS[f][0]}"; font-weight: {FONTS[f][2]}; src: url("../_shared/fonts/{FONTS[f][1]}.woff2") format("woff2"); font-display: swap; }}' for f in s['fonts'])
    msg = f"Hi Devansh, I saw the {s['kind']} demo website ({s['name']}). I want a website like this for my business."
    link = wa(msg)
    img = lambda i: f"img/{i}.jpg"
    badges = ''.join(f'<li>{e(b)}</li>' for b in s['badges'])
    if s['hero'] == 'full':
        hero = f'''<section class="hero hero-full" style="--img:url('{img(s['hero_img'])}')"><div class="wrap"><p class="eyebrow">{e(s['tagline'])} · {e(s['city'])}</p>
  <h1>{e(s['h1'])}</h1><p class="sub">{e(s['sub'])}</p>
  <div class="acts"><a class="btn btn-wa" href="{link}" target="_blank" rel="noopener">{WA_SVG}{e(s['cta'])}</a><a class="btn btn-line" href="#menu">{e(s['cta2'])}</a></div>
  <ul class="badges">{badges}</ul></div></section>'''
    else:
        hero = f'''<section class="hero hero-split"><div class="wrap"><div><p class="eyebrow">{e(s['tagline'])} · {e(s['city'])}</p>
  <h1>{e(s['h1'])}</h1><p class="sub">{e(s['sub'])}</p>
  <div class="acts"><a class="btn btn-wa" href="{link}" target="_blank" rel="noopener">{WA_SVG}{e(s['cta'])}</a><a class="btn btn-line" href="#menu">{e(s['cta2'])}</a></div>
  <ul class="badges">{badges}</ul></div><div class="hero-pic"><img src="{img(s['hero_img'])}" alt="" /></div></div></section>'''
    menu = ''.join(f'<div class="mi"><div><b>{e(n)}</b><small>{e(d)}</small></div><span>{e(p)}</span></div>' for n, d, p in s['menu'])
    feats = ''.join(f'<div class="ft"><span class="fi">{ic}</span><b>{e(t)}</b><p>{e(d)}</p></div>' for ic, t, d in s['feats'])
    gal = ''.join(f'<img src="{img(g)}" alt="" loading="lazy" />' for g in s['gallery'])
    revs = ''.join(f'<figure class="rv"><div class="st">★★★★★</div><blockquote>“{e(t)}”</blockquote><figcaption>{e(n)}</figcaption></figure>' for n, t in s['reviews'])
    hours = ''.join(f'<li><span>{e(d)}</span><b>{e(t)}</b></li>' for d, t in s['hours'])
    form = ''
    if s.get('form'):
        form = f'''<form class="bk" data-wa="{WA}" data-demo="{e(s['name'])}"><h3>Send an enquiry</h3>
  <label>Name<input name="n" required autocomplete="name" /></label><label>Phone<input name="p" required inputmode="tel" autocomplete="tel" /></label>
  <label>Preferred day<input name="d" type="date" /></label><button class="btn btn-wa" type="submit">{WA_SVG}Send on WhatsApp</button>
  <small>Demo form: opens WhatsApp with your details.</small></form>'''
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(s['name'])} — concept demo website</title><meta name="robots" content="noindex" />
<meta name="description" content="Concept demo website for a {e(s['kind'].lower())}, made by Devansh — Your Growth Partner. Not a real business." />
<style>
{faces}
:root {{ --bg:{c['bg']}; --ink:{c['ink']}; --muted:{c['muted']}; --brand:{c['brand']}; --accent:{c['accent']}; --dark:{c['dark']}; --soft:{c['soft']}; --on:{on}; --r:{s['radius']};
  --head:"{s['head']}", Georgia, serif; --body:"{s['body']}", system-ui, sans-serif; }}
* {{ box-sizing:border-box; margin:0; padding:0; }} html {{ scroll-behavior:smooth; }}
body {{ font-family:var(--body); color:var(--ink); background:var(--bg); -webkit-font-smoothing:antialiased; }}
a {{ color:inherit; text-decoration:none; }} img {{ display:block; max-width:100%; }}
.wrap {{ max-width:1180px; margin:0 auto; padding:0 clamp(18px,4vw,40px); }}
.demo-bar {{ background:#1e261b; color:#ece7dc; font:600 13px/1.4 system-ui,sans-serif; text-align:center; padding:9px 14px; }}
.demo-bar a {{ color:#e2c47c; text-decoration:underline; }}
nav {{ position:sticky; top:0; z-index:10; background:color-mix(in srgb, var(--bg) 88%, transparent); backdrop-filter:blur(10px); border-bottom:1px solid color-mix(in srgb, var(--ink) 8%, transparent); }}
nav .wrap {{ height:68px; display:flex; align-items:center; justify-content:space-between; gap:20px; }}
.logo {{ font:700 24px/1 var(--head); color:var(--brand); letter-spacing:.01em; }} .logo small {{ display:block; font:500 11px/1 var(--body); color:var(--muted); letter-spacing:.12em; text-transform:uppercase; margin-top:5px; }}
.nl {{ display:flex; gap:26px; font-weight:600; font-size:15px; }} .nl a:hover {{ color:var(--brand); }}
.btn {{ display:inline-flex; align-items:center; justify-content:center; gap:10px; min-height:50px; padding:0 24px; border-radius:999px; font-weight:700; font-size:15.5px; transition:transform .18s, box-shadow .18s; border:0; cursor:pointer; font-family:var(--body); }}
.btn:hover {{ transform:translateY(-2px); }} .btn:active {{ transform:scale(.98); }}
.btn svg {{ width:20px; height:20px; }}
.btn-wa {{ background:#25d366; color:#fff; box-shadow:0 10px 24px rgba(37,211,102,.3); }}
.btn-line {{ border:2px solid currentColor; }}
.btn-sm {{ min-height:42px; padding:0 16px; font-size:14px; }}
.eyebrow {{ font-weight:700; font-size:13px; letter-spacing:.14em; text-transform:uppercase; color:var(--accent); }}
h1 {{ font:700 clamp(38px,5.4vw,68px)/1.06 var(--head); margin-top:14px; letter-spacing:-.01em; }}
h2 {{ font:700 clamp(30px,3.4vw,44px)/1.1 var(--head); }}
.sub {{ font-size:clamp(16px,1.3vw,18.5px); line-height:1.6; margin-top:16px; max-width:34em; opacity:.88; }}
.acts {{ display:flex; flex-wrap:wrap; gap:12px; margin-top:28px; }}
.badges {{ list-style:none; display:flex; flex-wrap:wrap; gap:10px; margin-top:26px; }}
.badges li {{ padding:8px 14px; border-radius:999px; font-size:13.5px; font-weight:600; background:color-mix(in srgb, var(--bg) 18%, transparent); border:1px solid color-mix(in srgb, currentColor 25%, transparent); }}
.hero-full {{ position:relative; min-height:min(88vh,760px); display:flex; align-items:center; color:#fff; background:linear-gradient(90deg, rgba(0,0,0,.72), rgba(0,0,0,.25)), var(--img) center/cover; padding:70px 0; }}
.hero-full .btn-line {{ color:#fff; }}
.hero-split {{ padding:56px 0 64px; }} .hero-split .wrap {{ display:grid; grid-template-columns:1.05fr 1fr; gap:48px; align-items:center; }}
.hero-split .btn-line {{ color:var(--brand); }} .hero-split .badges li {{ background:var(--soft); border-color:transparent; color:var(--brand); }}
.hero-pic img {{ width:100%; aspect-ratio:4/3.4; object-fit:cover; border-radius:calc(var(--r) * 1.6); box-shadow:0 30px 60px rgba(0,0,0,.18); }}
section.blk {{ padding:clamp(60px,8vw,100px) 0; }} .alt {{ background:var(--soft); }}
.bh {{ display:flex; justify-content:space-between; align-items:end; gap:20px; margin-bottom:34px; flex-wrap:wrap; }} .bh p {{ color:var(--muted); max-width:30em; line-height:1.6; }}
.feats {{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }}
.ft {{ padding:26px; border-radius:var(--r); background:var(--bg); border:1px solid color-mix(in srgb, var(--ink) 8%, transparent); }}
.alt .ft {{ background:var(--bg); }} .fi {{ font-size:28px; }} .ft b {{ display:block; font-size:18px; margin-top:14px; }} .ft p {{ color:var(--muted); margin-top:6px; line-height:1.55; font-size:15px; }}
.menu {{ display:grid; grid-template-columns:1fr 1fr; gap:6px 40px; }}
.mi {{ display:flex; justify-content:space-between; gap:16px; padding:18px 0; border-bottom:1px dashed color-mix(in srgb, var(--ink) 18%, transparent); }}
.mi b {{ font-size:17px; }} .mi small {{ display:block; color:var(--muted); margin-top:4px; font-size:14px; }} .mi span {{ font:700 19px/1 var(--head); color:var(--brand); white-space:nowrap; }}
.gal {{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }} .gal img {{ width:100%; aspect-ratio:4/3; object-fit:cover; border-radius:var(--r); transition:transform .4s; }} .gal img:hover {{ transform:scale(1.02); }}
.rvs {{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }} .rv {{ padding:26px; border-radius:var(--r); background:var(--bg); }}
.st {{ color:#f5b301; letter-spacing:2px; }} .rv blockquote {{ margin-top:12px; line-height:1.6; font-size:16px; }} .rv figcaption {{ margin-top:14px; font-weight:700; color:var(--muted); font-size:14px; }}
.tag {{ display:inline-block; margin-left:10px; padding:4px 10px; border-radius:999px; background:var(--soft); color:var(--muted); font:600 12px/1.3 var(--body); vertical-align:middle; }}
.visit {{ display:grid; grid-template-columns:1fr 1fr; gap:24px; align-items:stretch; }}
.map {{ position:relative; min-height:300px; border-radius:var(--r); overflow:hidden; background:#e8eaed; }}
.map svg {{ position:absolute; inset:0; width:100%; height:100%; }} .map .pin {{ position:absolute; left:50%; top:46%; width:40px; height:56px; transform:translate(-50%,-100%); }}
.map a {{ position:absolute; left:16px; bottom:16px; background:#fff; color:#1a73e8; font:600 14px/1 Arial,sans-serif; padding:12px 16px; border-radius:10px; box-shadow:0 4px 12px rgba(0,0,0,.2); }}
.info {{ padding:30px; border-radius:var(--r); background:var(--soft); }} .info h3 {{ font:700 26px/1.2 var(--head); }}
.hrs {{ list-style:none; margin-top:18px; }} .hrs li {{ display:flex; justify-content:space-between; padding:12px 0; border-bottom:1px solid color-mix(in srgb, var(--ink) 10%, transparent); }}
.info p {{ margin-top:16px; color:var(--muted); line-height:1.6; }} .info .btn {{ margin-top:22px; }}
.bk {{ display:grid; gap:12px; padding:28px; border-radius:var(--r); background:var(--bg); border:1px solid color-mix(in srgb, var(--ink) 10%, transparent); }}
.bk h3 {{ font:700 24px/1.2 var(--head); }} .bk label {{ display:grid; gap:6px; font-weight:600; font-size:14px; }}
.bk input {{ min-height:48px; padding:0 14px; border-radius:10px; border:1px solid color-mix(in srgb, var(--ink) 20%, transparent); font:inherit; background:#fff; color:#111; }}
.bk small {{ color:var(--muted); }}
footer {{ background:var(--dark); color:#eee; padding:46px 0 30px; }} footer .wrap {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:20px; align-items:center; }}
footer .logo {{ color:#fff; }} .soc {{ display:flex; gap:12px; }} .soc a {{ width:44px; height:44px; border-radius:12px; background:#fff; display:flex; align-items:center; justify-content:center; }}
.soc img {{ width:24px; height:24px; }}
.made {{ width:100%; font-size:13px; opacity:.7; border-top:1px solid rgba(255,255,255,.12); padding-top:18px; }} .made a {{ color:#e2c47c; }}
.float {{ position:fixed; right:18px; bottom:18px; z-index:20; width:58px; height:58px; border-radius:50%; background:#25d366; color:#fff; display:flex; align-items:center; justify-content:center; box-shadow:0 10px 26px rgba(0,0,0,.3); }}
.float svg {{ width:30px; height:30px; }}
{'body {{ background:var(--bg); }} .ft, .rv {{ background:var(--soft); border-color:rgba(255,255,255,.06); }} .alt .ft {{ background:#0d0f0c; }} .alt .rv {{ background:#0d0f0c; }} .mi span {{ color:var(--accent); }} .logo {{ color:var(--accent); }} h1 {{ letter-spacing:.01em; }} .info .btn-line {{ color:var(--accent); }}' if dark else ''}
@media (max-width:860px) {{
  .nl {{ display:none; }} .hero-split .wrap, .visit {{ grid-template-columns:1fr; }} .feats, .rvs {{ grid-template-columns:1fr; }} .menu {{ grid-template-columns:1fr; }} .gal {{ grid-template-columns:1fr 1fr; }}
  .acts .btn {{ flex:1 1 100%; }} .hero-full {{ min-height:auto; padding:80px 0 60px; }}
}}
</style></head>
<body>
<div class="demo-bar">Concept demo website by <a href="../../index.html">Devansh — Your Growth Partner</a> · {e(s['name'])} is not a real business · <a href="{link}" target="_blank" rel="noopener">Get a website like this</a></div>
<nav><div class="wrap"><a class="logo" href="#">{e(s['name'])}<small>{e(s['tagline'])}</small></a>
  <div class="nl"><a href="#menu">{e(s['menu_title'])}</a><a href="#gallery">Gallery</a><a href="#reviews">Reviews</a><a href="#visit">Visit</a></div>
  <a class="btn btn-wa btn-sm" href="{link}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a></div></nav>
<main>
{hero}
<section class="blk"><div class="wrap"><div class="feats">{feats}</div></div></section>
<section class="blk alt" id="menu"><div class="wrap"><div class="bh"><h2>{e(s['menu_title'])}</h2><p>Prices shown are sample prices for this demo.</p></div><div class="menu">{menu}</div></div></section>
<section class="blk" id="gallery"><div class="wrap"><div class="bh"><h2>Gallery</h2></div><div class="gal">{gal}</div></div></section>
<section class="blk alt" id="reviews"><div class="wrap"><div class="bh"><h2>What customers say <span class="tag">sample reviews</span></h2></div><div class="rvs">{revs}</div></div></section>
<section class="blk" id="visit"><div class="wrap visit">
  <div class="map" role="img" aria-label="Map"><svg viewBox="0 0 600 340" preserveAspectRatio="xMidYMid slice"><rect width="600" height="340" fill="#e8eaed"/><rect x="420" y="20" width="150" height="110" rx="14" fill="#c3ecb2"/><rect x="30" y="210" width="170" height="100" rx="14" fill="#c3ecb2"/><path d="M-10 190 L 610 150" stroke="#fff" stroke-width="26"/><path d="M-10 190 L 610 150" stroke="#fde293" stroke-width="12"/><path d="M230 -10 L 270 350" stroke="#fff" stroke-width="20"/><path d="M470 -10 L 440 350" stroke="#fff" stroke-width="16"/></svg>
    <svg class="pin" viewBox="0 0 24 34"><path fill="#EA4335" d="M12 0C5.4 0 0 5.2 0 11.7 0 20.5 12 34 12 34s12-13.5 12-22.3C24 5.2 18.6 0 12 0z"/><circle cx="12" cy="11.7" r="4.4" fill="#A50E0E"/></svg>
    <a href="#visit">Open in Google Maps</a></div>
  {form or f'<div class="info"><h3>Visit us</h3><ul class="hrs">{hours}</ul><p>Main Market Road, {e(s["city"])} (demo address)</p><a class="btn btn-wa" href="{link}" target="_blank" rel="noopener">{WA_SVG}{e(s["cta"])}</a></div>'}
</div>{f'<div class="wrap" style="margin-top:24px"><div class="info"><h3>Timings</h3><ul class="hrs">{hours}</ul><p>Main Market Road, {e(s["city"])} (demo address)</p></div></div>' if form else ''}</section>
</main>
<footer><div class="wrap"><a class="logo" href="#">{e(s['name'])}<small style="color:#bbb">{e(s['tagline'])}</small></a>
  <div class="soc"><a href="#" aria-label="Instagram"><img src="../../assets/logos/instagram.svg" alt="" /></a><a href="#" aria-label="Facebook"><img src="../../assets/logos/facebook.svg" alt="" /></a><a href="#" aria-label="Google"><img src="../../assets/logos/google-g.svg" alt="" /></a><a href="{link}" aria-label="WhatsApp"><img src="../../assets/logos/whatsapp.svg" alt="" /></a></div>
  <p class="made">Concept demo · {e(s['name'])} is a fictional business · Photos: Pexels · Website by <a href="../../index.html">Devansh — Your Growth Partner</a></p></div></footer>
<a class="float" href="{link}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a>
<script>
document.querySelectorAll('form.bk').forEach(f => f.addEventListener('submit', ev => {{ ev.preventDefault();
  const d = new FormData(f); const t = `Hi Devansh, I filled the ${{f.dataset.demo}} demo form. Name: ${{d.get('n')}}, Phone: ${{d.get('p')}}${{d.get('d') ? ', Day: ' + d.get('d') : ''}}. I want a website like this.`;
  window.open('https://wa.me/' + f.dataset.wa + '?text=' + encodeURIComponent(t), '_blank', 'noopener'); }}));
</script>
</body></html>
'''

if __name__ == '__main__':
    for s in SITES:
        d = os.path.join(ROOT, s['id']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(page(s))
        print('built', s['id'])
