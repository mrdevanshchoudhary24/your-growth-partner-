#!/usr/bin/env python3
"""Premium 'hero object' concept websites (art-directed, brand-campaign style).
Each sample = a fictional business with one AI-rendered hero product (samples/<id>/img/hero.webp).
Every WhatsApp button opens Devansh's WhatsApp with a message naming the demo.
Run: python3 samples/_build_premium.py
"""
import os, html, urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "919636396321"
e = html.escape
def wa(t): return f"https://wa.me/{WA}?text=" + urllib.parse.quote(t)

FONT_FILES = {
  'Cormorant Garamond': [('cormorant-600', 600, 'normal'), ('cormorant-600i', 600, 'italic')],
  'Playfair Display': [('playfair-700', 700, 'normal')], 'Fraunces': [('fraunces-600', 600, 'normal')],
  'Lora': [('lora-600', 600, 'normal')], 'Anton': [('anton-400', 400, 'normal')],
  'Inter': [('inter-400', 400, 'normal'), ('inter-600', 600, 'normal'), ('inter-700', 700, 'normal')],
  'Poppins': [('poppins-400', 400, 'normal'), ('poppins-600', 600, 'normal'), ('poppins-700', 700, 'normal')],
  'DM Sans': [('dmsans-400', 400, 'normal'), ('dmsans-700', 700, 'normal')],
}

SITES = [
 dict(id='filter-coffee', brand='Davara & Co.', kind='Filter Coffee House', mark='☕',
  head='Cormorant Garamond', body='Inter', italic=True,
  c=dict(bg='#7a4a2a', band='#3a2112', text='#f6e7cf', accent='#e3aa5c', soft='#f7efe3', ink='#2b1a10', muted='#7b6553', card='#fffaf2'),
  shape='drip', w1='Filter', w2='Coffee',
  intro='Slow-dripped decoction, frothy milk and a brass davara — the way South India has done mornings for generations.',
  stat=('1987', 'Brewing since'), cta='Order on WhatsApp', nav=['The Ritual', 'Menu', 'Visit'],
  marquee=['Fresh decoction every 2 hours', 'Arabica + chicory blend', 'Served in brass', 'Open 6 AM – 10 PM'],
  story_t='A cup that takes its time.', story_p='Every cup starts with beans roasted in-house and a decoction that drips for twenty minutes. Then hot milk, a high pour, and that famous froth. No shortcuts.',
  points=['Beans roasted every week', 'Decoction brewed fresh, never stored', 'Pure milk, no powder'],
  menu_t='The menu', menu=[('Classic Filter Coffee', 'Our signature, served in davara', '₹40', 'alt1'), ('Strong Degree Coffee', 'Extra decoction, less milk', '₹50', 'hero'), ('Jaggery Filter Coffee', 'Sweetened with organic jaggery', '₹60', 'alt2'), ('Coffee Powder 500 g', 'Take the ritual home', '₹320', None)],
  steps=[('Roast', 'Small batches, every week'), ('Grind', 'Fresh, medium-fine'), ('Drip', '20 minutes of decoction'), ('Pour', 'High pour for the froth')],
  quote=('Tastes exactly like my grandmother\'s coffee in Mysore.', 'Lakshmi R.'),
  hours='Open daily · 6 AM – 10 PM', addr='Temple Street, Malleswaram (demo address)'),

 dict(id='mithai', brand='Shree Mithai Bhandar', kind='Sweet Shop', mark='✦',
  head='Playfair Display', body='Poppins', italic=False,
  c=dict(bg='#5c1631', band='#3d0d20', text='#fbe9d0', accent='#e7b96a', soft='#fdf6ec', ink='#3a0f1f', muted='#7f5a64', card='#fffaf3'),
  shape='arch', objw=30, w1='Pure', w2='Mithai',
  intro='Kaju katli with real silver vark, ladoos made in desi ghee, and festival gift boxes packed fresh every morning.',
  stat=('3', 'Generations of halwais'), cta='Order on WhatsApp', nav=['Sweets', 'Gift Boxes', 'Visit'],
  marquee=['Made in pure desi ghee', 'Fresh every morning', 'Festival gift boxes', 'Home delivery in the city'],
  story_t='Made the slow way, since our grandfather.', story_p='We still make every batch by hand — kaju ground fresh, sugar syrup checked by eye, ghee from a dairy we trust. That is why our katli melts and never sticks.',
  points=['100% desi ghee, no vanaspati', 'Real silver vark', 'Custom gift boxes for weddings & Diwali'],
  menu_t='Today\'s sweets', menu=[('Kaju Katli', 'With silver vark', '₹1,100/kg', 'hero'), ('Motichoor Ladoo', 'Desi ghee, saffron', '₹640/kg', None), ('Rasmalai', 'Pack of 6', '₹360', None), ('Diwali Gift Box', '1 kg, 4 sweets', '₹1,450', 'alt1')],
  steps=[('Choose', 'Sweets or a gift box'), ('Message', 'Send your order on WhatsApp'), ('Pack', 'Packed fresh the same day'), ('Deliver', 'Home delivery or pickup')],
  quote=('Our whole wedding order came from here. Every guest asked where the katli was from.', 'The Agarwal family'),
  hours='Open daily · 8 AM – 10 PM', addr='Johari Bazaar (demo address)'),

 dict(id='ghee', brand='Gau Amrit', kind='A2 Bilona Ghee', mark='◈',
  head='Cormorant Garamond', body='DM Sans', italic=True,
  c=dict(bg='#1f3a28', band='#f0b43c', text='#fdf3dc', accent='#f2b33d', soft='#faf5e6', ink='#1c2e20', muted='#5f6b5c', card='#fffdf6'),
  shape='drip', w1='Desi', w2='Ghee',
  intro='Hand-churned A2 bilona ghee from grass-fed desi cows. Golden, grainy and full of aroma — the way it should be.',
  stat=('100%', 'Bilona, no shortcuts'), cta='Order on WhatsApp', nav=['Our Process', 'Shop', 'Contact'],
  marquee=['A2 milk from desi cows', 'Bilona hand-churned', 'Lab-tested purity', 'Ships across India'],
  story_t='30 litres of milk. One litre of ghee.', story_p='We set curd overnight, churn it by hand with a wooden bilona, and slow-cook the butter on a wood fire. It takes time, and you can taste it.',
  points=['Grass-fed Gir cows', 'No preservatives, no colour', 'Glass jars, never plastic'],
  menu_t='Shop', menu=[('A2 Bilona Ghee 500 ml', 'Glass jar', '₹950', 'hero'), ('A2 Bilona Ghee 1 L', 'Glass jar', '₹1,800', 'alt1'), ('Gift Jar 250 ml', 'With wooden spoon', '₹550', 'alt2'), ('Monthly Subscription', '1 L every month', '₹1,700/mo', None)],
  steps=[('Milk', 'From grass-fed Gir cows'), ('Curd', 'Set overnight in clay pots'), ('Churn', 'Bilona, by hand'), ('Cook', 'Slow, on a wood fire')],
  quote=('The smell when you open the jar — that is real ghee.', 'Neha S.'),
  hours='Orders on WhatsApp · 9 AM – 8 PM', addr='Farm outlet, Ajmer Road (demo address)'),

 dict(id='gym', brand='Iron Republic', kind='Fitness Club', mark='▲',
  head='Anton', body='Inter', italic=False, dark=True,
  c=dict(bg='#0b0d0a', band='#c6ff3d', text='#f2f5ec', accent='#c6ff3d', soft='#121510', ink='#f2f5ec', muted='#a2a993', card='#171b14'),
  shape='stripes', objw=35, ordv='Join', w1='LIFT', w2='HARD',
  intro='Strength floor, cardio deck and coaches who actually correct your form. Your first day is on us.',
  stat=('5 AM', 'Doors open'), cta='Claim free trial', nav=['Plans', 'Coaches', 'Visit'],
  marquee=['Free trial day', 'Certified coaches', 'Diet plan included', 'Open 5 AM – 11 PM'],
  story_t='No mirrors-only workouts. Real progress.', story_p='Every member gets a starting assessment, a written plan and a coach who checks in every week. We track your lifts so you can see the numbers go up.',
  points=['Personal plan from day one', 'Strength, cardio & functional zones', 'Monthly body analysis'],
  menu_t='Membership', menu=[('Monthly', 'Full gym access', '₹1,500', None), ('Quarterly', 'Access + diet plan', '₹4,000', 'alt1'), ('Yearly', 'Everything + 4 PT sessions', '₹12,000', 'hero'), ('Personal Training', '12 sessions / month', '₹6,000', None)],
  steps=[('Trial', 'One free day'), ('Assess', 'Body & strength check'), ('Plan', 'Written plan + diet'), ('Track', 'Weekly check-ins')],
  quote=('Coaches here actually care. Down 8 kg and my deadlift doubled.', 'Arjun M.'),
  hours='Mon – Sat 5 AM – 11 PM · Sun 6 AM – 12 PM', addr='Ring Road, near Metro (demo address)'),

 dict(id='salon', brand='Glow Studio', kind='Salon & Skin', mark='❀',
  head='Fraunces', body='Inter', italic=False, light=True,
  c=dict(bg='#f3d6cf', band='#e8b4a0', text='#3a1d24', accent='#b04a6b', soft='#fff6f3', ink='#3a1d24', muted='#80636a', card='#ffffff'),
  shape='petals', ordv='Book', w1='Glow', w2='Ritual',
  intro='Facials, hair and bridal looks by trained stylists — with branded products and on-time slots you book on WhatsApp.',
  stat=('45 min', 'Signature glow facial'), cta='Book a slot', nav=['Services', 'Bridal', 'Visit'],
  marquee=['Branded products only', 'Hygienic, single-use kits', 'Bridal packages', 'Book on WhatsApp'],
  story_t='Skin first. Then everything else.', story_p='Every facial starts with a skin check, so we pick what your skin actually needs. No upselling, no harsh scrubs — just a glow that lasts.',
  points=['Skin check before every facial', 'Certified stylists', 'Your slot, on time'],
  menu_t='Rate list', menu=[('Signature Glow Facial', '45 min, all skin types', '₹1,800', 'hero'), ('Hydra Facial', 'Deep cleanse + hydration', '₹2,800', 'alt1'), ('Haircut & Styling', 'Wash, cut, blow-dry', '₹600', None), ('Bridal Makeup', 'HD, with trial', '₹15,000', None)],
  steps=[('Book', 'Pick a slot on WhatsApp'), ('Consult', 'Skin & hair check'), ('Treat', 'Branded products'), ('Glow', 'Aftercare tips to take home')],
  quote=('My skin has never looked this good before my wedding.', 'Ritika S.'),
  hours='Open daily · 10 AM – 9 PM', addr='C-Scheme (demo address)'),

 dict(id='grocery', brand='Daily Fresh Mart', kind='Grocery & Daily Needs', mark='●',
  head='Lora', body='Poppins', italic=False,
  c=dict(bg='#2f6b3a', band='#255a30', text='#fffbea', accent='#ff7a45', soft='#f5fbef', ink='#1b3a22', muted='#5b6f5e', card='#ffffff'),
  shape='leaf', objw=29, w1='Fresh', w2='Daily',
  intro='Fruits and vegetables from the mandi every morning, plus groceries and daily needs — delivered in 60 minutes.',
  stat=('60 min', 'Home delivery'), cta='Order on WhatsApp', nav=['Offers', 'Categories', 'Delivery'],
  marquee=['Free delivery above ₹499', 'Mandi-fresh every morning', 'UPI & cash on delivery', 'Open 7 AM – 10 PM'],
  story_t='Send your list. We do the rest.', story_p='Type it, photograph it or send a voice note on WhatsApp. We pack it, confirm the bill and deliver to your door within the hour.',
  points=['Order on WhatsApp in any format', 'Fresh produce every morning', 'Monthly ration kits'],
  menu_t='Today\'s offers', menu=[('Vegetable Combo', 'Onion, tomato, potato · 1 kg each', '₹99', 'hero'), ('Seasonal Fruit Basket', '3 kg mixed', '₹249', 'alt1'), ('Atta 10 kg', 'Chakki-fresh', '₹420', None), ('Monthly Ration Kit', 'Family of 4', '₹2,999', None)],
  steps=[('List', 'Send it on WhatsApp'), ('Pack', 'Fresh, checked items'), ('Confirm', 'Bill on WhatsApp'), ('Deliver', 'At your door in 60 min')],
  quote=('I send a photo of my list and it arrives before the kids are back from school.', 'Sunita K.'),
  hours='Open daily · 7 AM – 10 PM', addr='Sector 4 Market (demo address)'),
]

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 01-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 01-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 012.89 6.99c0 5.45-4.43 9.88-9.88 9.88m8.41-18.3A11.81 11.81 0 0012.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.31-1.65a11.88 11.88 0 005.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z"/></svg>'

def shape_svg(s):
    c = s['c']; k = s['shape']
    if k == 'drip':
        # a liquid band across the lower hero with drips hanging down
        return f'''<svg class="shape" viewBox="0 0 1440 420" preserveAspectRatio="none" aria-hidden="true"><path fill="{c['band']}" d="M0 0 H1440 V120 C1400 120 1395 150 1392 210 C1389 262 1356 262 1353 210 C1350 160 1340 120 1290 120 C1230 120 1228 165 1225 300 C1222 360 1180 360 1177 300 C1174 170 1170 120 1110 120 C1050 120 1046 150 1043 190 C1040 232 1008 232 1005 190 C1002 150 995 120 930 120 C860 120 856 170 853 340 C850 400 808 400 805 340 C802 175 798 120 730 120 C670 120 667 150 664 230 C661 286 625 286 622 230 C619 150 612 120 540 120 C480 120 476 160 473 260 C470 320 430 320 427 260 C424 160 418 120 350 120 C290 120 286 140 283 180 C280 220 246 220 243 180 C240 140 232 120 170 120 C110 120 106 170 103 320 C100 380 58 380 55 320 C52 170 46 120 0 120 Z"/></svg>'''
    if k == 'arch':
        arches = ''.join(f'<path d="M{x} 420 V190 a70 70 0 0 1 140 0 V420" fill="none" stroke="{c["accent"]}" stroke-opacity=".22" stroke-width="2"/>' for x in range(-20, 1460, 180))
        return f'<svg class="shape" viewBox="0 0 1440 420" preserveAspectRatio="none" aria-hidden="true"><rect y="300" width="1440" height="120" fill="{c["band"]}"/>{arches}</svg>'
    if k == 'stripes':
        lines = ''.join(f'<path d="M{x} 0 L{x-300} 900" stroke="{c["accent"]}" stroke-opacity=".10" stroke-width="40"/>' for x in range(200, 1900, 160))
        return f'<svg class="shape full" viewBox="0 0 1440 900" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>'
    if k == 'petals':
        return f'<div class="shape full petals" aria-hidden="true"><i></i><i></i><i></i></div>'
    if k == 'leaf':
        return f'<svg class="shape" viewBox="0 0 1440 420" preserveAspectRatio="none" aria-hidden="true"><path fill="{c["band"]}" d="M0 160 C240 60 480 240 720 150 C960 60 1200 230 1440 140 V420 H0 Z"/></svg>'
    return ''

def page(s):
    c = s['c']; dark = s.get('dark'); light = s.get('light')
    fonts = []
    for fam in {s['head'], s['body']}:
        for f, w, st in FONT_FILES[fam]:
            fonts.append(f'@font-face {{ font-family: "{fam}"; font-weight: {w}; font-style: {st}; src: url("../_shared/fonts/{f}.woff2") format("woff2"); font-display: swap; }}')
    link = wa(f"Hi Devansh, I saw the {s['kind']} demo website ({s['brand']}). I want a website like this for my business.")
    words_style = 'font-style: italic;' if s.get('italic') else ''
    menu = ''.join(f'''<article class="pc rise"><div class="pc-img">{f'<img src="img/{im}.webp" alt="" loading="lazy" />' if im else f'<span class="pc-mark">{e(s["mark"])}</span>'}</div>
      <div class="pc-b"><h3>{e(n)}</h3><p>{e(d)}</p><div class="pc-f"><b>{e(p)}</b><a href="{link}" target="_blank" rel="noopener">{e(s.get('ordv','Order'))} →</a></div></div></article>''' for n, d, p, im in s['menu'])
    steps = ''.join(f'<li class="rise"><span>0{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(s['steps']))
    points = ''.join(f'<li>{e(p)}</li>' for p in s['points'])
    mq = ' <i>✦</i> '.join(e(m) for m in s['marquee'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(s['brand'])} — {e(s['kind'])} (concept demo)</title><meta name="robots" content="noindex" />
<meta name="description" content="Concept demo website for a {e(s['kind'].lower())}, designed by Devansh — Your Growth Partner. Not a real business." />
<meta name="theme-color" content="{c['bg']}" />
<style>
{chr(10).join(fonts)}
:root {{ --bg:{c['bg']}; --band:{c['band']}; --text:{c['text']}; --accent:{c['accent']}; --soft:{c['soft']}; --ink:{c['ink']}; --muted:{c['muted']}; --card:{c['card']};
  --head:"{s['head']}", Georgia, serif; --body:"{s['body']}", system-ui, sans-serif; --ease:cubic-bezier(.2,.7,.2,1); }}
* {{ box-sizing:border-box; margin:0; padding:0; }} html {{ scroll-behavior:smooth; }}
body {{ font-family:var(--body); color:var(--ink); background:var(--soft); -webkit-font-smoothing:antialiased; overflow-x:hidden; }}
a {{ color:inherit; text-decoration:none; }} img {{ display:block; max-width:100%; }}
.wrap {{ max-width:1240px; margin:0 auto; padding:0 clamp(18px,4vw,48px); }}
.demo {{ position:relative; z-index:30; background:#111; color:#eee; font:500 12.5px/1.4 system-ui,sans-serif; text-align:center; padding:8px 12px; }} .demo a {{ color:#e2c47c; text-decoration:underline; }}
/* hero */
.hero {{ position:relative; min-height:max(640px, calc(100svh - 34px)); background:var(--bg); color:var(--text); overflow:hidden; display:flex; flex-direction:column; }}
.top {{ position:relative; z-index:5; display:flex; align-items:center; justify-content:space-between; gap:20px; padding:22px clamp(18px,4vw,48px); }}
.logo {{ display:flex; align-items:center; gap:10px; font:600 15px/1 var(--body); letter-spacing:.14em; text-transform:uppercase; }}
.logo i {{ font-style:normal; width:34px; height:34px; border-radius:50%; border:1.5px solid currentColor; display:flex; align-items:center; justify-content:center; font-size:15px; letter-spacing:0; }}
.top nav {{ display:flex; gap:34px; font:500 13px/1 var(--body); letter-spacing:.16em; text-transform:uppercase; opacity:.85; }}
.top nav a:hover {{ color:var(--accent); }}
.pill {{ display:inline-flex; align-items:center; gap:9px; min-height:44px; padding:0 20px; border-radius:999px; font:600 14px/1 var(--body); background:#25d366; color:#fff; transition:transform .2s, box-shadow .2s; box-shadow:0 10px 24px rgba(0,0,0,.18); }}
.pill:hover {{ transform:translateY(-2px); }} .pill svg {{ width:19px; height:19px; }}
.stage {{ position:relative; flex:1; display:flex; align-items:center; justify-content:center; }}
.shape {{ position:absolute; left:0; right:0; bottom:0; width:100%; height:46%; z-index:0; }}
.shape.full {{ top:0; height:100%; }}
.petals i {{ position:absolute; border-radius:50%; filter:blur(30px); opacity:.65; }}
.petals i:nth-child(1) {{ width:520px; height:520px; left:-120px; top:-80px; background:#fff; }}
.petals i:nth-child(2) {{ width:460px; height:460px; right:-100px; bottom:-120px; background:{c['band']}; }}
.petals i:nth-child(3) {{ width:300px; height:300px; left:40%; top:20%; background:#ffe9e2; }}
.words {{ position:relative; z-index:2; width:100%; display:flex; justify-content:center; gap:min(33vw,500px); align-items:center; padding:0 clamp(10px,3vw,40px); font:600 clamp(76px,10.6vw,190px)/.9 var(--head); letter-spacing:-.02em; {words_style} pointer-events:none; }}
{'.words { font-weight:400; letter-spacing:.01em; text-transform:uppercase; font-style:normal; } .words span:last-child { color:transparent; -webkit-text-stroke:2px var(--accent); }' if s['shape']=='stripes' else ''}
.obj {{ position:absolute; z-index:3; left:50%; top:50%; width:min({s.get('objw',40)}vw, {s.get('objw',40)*14.5:.0f}px); transform:translate(-50%,-52%); filter:drop-shadow(0 40px 50px rgba(0,0,0,.35)); }}
.obj img {{ width:100%; }}
.foot {{ position:relative; z-index:5; display:grid; grid-template-columns:1fr auto 1fr; align-items:end; gap:24px; padding:0 clamp(18px,4vw,48px) 30px; }}
.foot p {{ max-width:300px; font:400 14.5px/1.6 var(--body); opacity:.9; }}
.stat {{ justify-self:end; text-align:right; }} .stat b {{ display:block; font:600 clamp(40px,4.4vw,64px)/1 var(--head); color:var(--accent); {words_style} }}
.stat span {{ font:500 11.5px/1.4 var(--body); letter-spacing:.18em; text-transform:uppercase; opacity:.8; }}
/* marquee */
.mq {{ background:var(--accent); color:{'#0b0d0a' if dark else c['ink'] if light else c['band'] if s['shape']=='drip' and s['id']=='ghee' else '#1a120c'}; overflow:hidden; white-space:nowrap; }}
.mq div {{ display:inline-block; padding:16px 0; font:600 15px/1 var(--body); letter-spacing:.14em; text-transform:uppercase; animation:mq 32s linear infinite; }}
.mq i {{ font-style:normal; margin:0 22px; opacity:.6; }}
@keyframes mq {{ to {{ transform:translateX(-50%); }} }}
/* sections */
.sec {{ padding:clamp(70px,9vw,120px) 0; }}
.kick {{ font:600 12px/1 var(--body); letter-spacing:.22em; text-transform:uppercase; color:var(--accent); {'filter:brightness(.75);' if light else ''} }}
h2 {{ font:600 clamp(36px,4.6vw,66px)/1.02 var(--head); margin-top:16px; letter-spacing:-.01em; {words_style if s.get('italic') else ''} }}
{'h2 { font-weight:400; text-transform:uppercase; letter-spacing:.01em; }' if s['shape']=='stripes' else ''}
.story {{ display:grid; grid-template-columns:1.1fr .9fr; gap:clamp(30px,6vw,90px); align-items:center; }}
.story p.lead {{ font:400 18px/1.7 var(--body); color:var(--muted); margin-top:20px; max-width:34em; }}
.story ul {{ list-style:none; margin-top:26px; display:grid; gap:12px; }}
.story li {{ display:flex; gap:12px; align-items:center; font:600 15.5px/1.4 var(--body); }}
.story li::before {{ content:""; width:22px; height:22px; border-radius:50%; flex:none; background:var(--accent) url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M6 12l4 4 8-9' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/></svg>") center/14px no-repeat; }}
.story-vis {{ position:relative; aspect-ratio:1; border-radius:50%; background:radial-gradient(circle at 50% 45%, var(--card) 0%, color-mix(in srgb, var(--bg) 22%, var(--soft)) 70%); display:flex; align-items:center; justify-content:center; }}
.story-vis img {{ width:82%; filter:drop-shadow(0 30px 40px rgba(0,0,0,.25)); }}
.products {{ background:color-mix(in srgb, var(--bg) 10%, var(--soft)); }}
.ph {{ display:flex; justify-content:space-between; align-items:end; gap:20px; flex-wrap:wrap; margin-bottom:40px; }}
.ph p {{ color:var(--muted); max-width:28em; line-height:1.6; }}
.grid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:20px; }}
.pc {{ background:var(--card); border-radius:24px; overflow:hidden; box-shadow:0 18px 40px rgba(0,0,0,.08); transition:transform .3s var(--ease), box-shadow .3s; display:flex; flex-direction:column; }}
.pc:hover {{ transform:translateY(-4px); box-shadow:0 26px 50px rgba(0,0,0,.14); }}
.pc-img {{ aspect-ratio:1/.8; display:flex; align-items:center; justify-content:center; background:radial-gradient(circle at 50% 40%, color-mix(in srgb, var(--accent) 22%, var(--card)), var(--card) 70%); padding:18px; }}
.pc-img img {{ max-height:100%; object-fit:contain; transition:transform .5s var(--ease); }} .pc:hover .pc-img img {{ transform:scale(1.05) rotate(-2deg); }}
.pc-mark {{ font-size:64px; color:var(--accent); }}
.pc-b {{ padding:20px 20px 22px; display:flex; flex-direction:column; flex:1; }}
.pc h3 {{ font:600 21px/1.2 var(--head); {words_style if s.get('italic') else ''} }} {'.pc h3 { font-weight:400; text-transform:uppercase; letter-spacing:.02em; }' if s['shape']=='stripes' else ''}
.pc p {{ color:var(--muted); font-size:14px; margin-top:6px; line-height:1.5; }}
.pc-f {{ display:flex; justify-content:space-between; align-items:center; margin-top:auto; padding-top:16px; }} .pc-f b {{ font:700 19px/1 var(--body); }}
.pc-f a {{ font:600 13.5px/1 var(--body); color:var(--accent); {'filter:brightness(.8);' if light else ''} min-height:40px; display:inline-flex; align-items:center; }}
.steps {{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:0; margin-top:46px; border-top:1px solid color-mix(in srgb, var(--ink) 16%, transparent); }}
.steps li {{ padding:28px 24px 0 0; }} .steps span {{ font:600 46px/1 var(--head); color:var(--accent); {words_style} }}
.steps h3 {{ font:600 20px/1.2 var(--body); margin-top:14px; }} .steps p {{ color:var(--muted); margin-top:6px; font-size:14.5px; line-height:1.5; }}
.quote {{ background:var(--bg); color:var(--text); text-align:center; }}
.quote blockquote {{ font:600 clamp(28px,3.6vw,50px)/1.2 var(--head); max-width:900px; margin:18px auto 0; {words_style} }}
.quote cite {{ display:block; margin-top:22px; font:500 13px/1 var(--body); letter-spacing:.18em; text-transform:uppercase; font-style:normal; opacity:.8; }}
.quote .tag {{ display:inline-block; padding:6px 12px; border-radius:999px; border:1px solid currentColor; font:600 11px/1 var(--body); letter-spacing:.14em; text-transform:uppercase; opacity:.7; }}
.visit {{ display:grid; grid-template-columns:1fr 1fr; gap:24px; }}
.vc {{ border-radius:28px; padding:clamp(28px,4vw,48px); background:var(--card); box-shadow:0 18px 40px rgba(0,0,0,.08); }}
.vc h2 {{ margin-top:10px; font-size:clamp(32px,3.6vw,52px); }} .vc p {{ color:var(--muted); margin-top:14px; line-height:1.6; }}
.vc .pill {{ margin-top:26px; min-height:54px; padding:0 26px; font-size:15.5px; }}
.map {{ position:relative; border-radius:28px; overflow:hidden; min-height:320px; background:#e8eaed; }}
.map svg {{ position:absolute; inset:0; width:100%; height:100%; }} .map .pin {{ position:absolute; left:50%; top:48%; width:42px; height:60px; transform:translate(-50%,-100%); }}
.map span {{ position:absolute; left:18px; bottom:18px; background:#fff; color:#1a73e8; font:600 14px/1 Arial,sans-serif; padding:12px 16px; border-radius:10px; box-shadow:0 4px 12px rgba(0,0,0,.2); }}
footer {{ background:var(--bg); color:var(--text); padding:40px 0 28px; }}
footer .wrap {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:18px; align-items:center; }}
footer small {{ width:100%; opacity:.6; font-size:12.5px; border-top:1px solid color-mix(in srgb, var(--text) 18%, transparent); padding-top:16px; }} footer small a {{ color:var(--accent); }}
.soc {{ display:flex; gap:10px; }} .soc a {{ width:44px; height:44px; border-radius:12px; background:#fff; display:flex; align-items:center; justify-content:center; }} .soc img {{ width:22px; height:22px; }}
.float {{ opacity:0; pointer-events:none; transition:opacity .3s; position:fixed; right:18px; bottom:18px; z-index:20; width:58px; height:58px; border-radius:50%; background:#25d366; color:#fff; display:flex; align-items:center; justify-content:center; box-shadow:0 10px 26px rgba(0,0,0,.3); }} .float svg {{ width:30px; height:30px; }}
{'body { background:var(--soft); color:var(--ink); } .products { background:#0e110c; } .vc, .pc { box-shadow:none; border:1px solid rgba(255,255,255,.08); } .map { filter:grayscale(.3) brightness(.85); }' if dark else ''}
/* motion */
@media (prefers-reduced-motion: no-preference) {{
  .obj {{ animation:in 1.2s var(--ease) both .15s; }} .obj img {{ animation:float 6s ease-in-out infinite 1.4s; }}
  .words span {{ animation:wd 1s var(--ease) both; }} .words span:last-child {{ animation-delay:.12s; }}
  .js .rise {{ opacity:0; transform:translateY(26px); }} .js .rise.in {{ opacity:1; transform:none; transition:opacity .8s var(--ease), transform .8s var(--ease); }}
  .shape {{ animation:sh 1.4s var(--ease) both; }}
}}
@keyframes in {{ from {{ opacity:0; transform:translate(-50%,-40%) scale(.85) rotate(-6deg); }} to {{ opacity:1; transform:translate(-50%,-52%); }} }}
@keyframes float {{ 0%,100% {{ transform:translateY(0) rotate(0); }} 50% {{ transform:translateY(-14px) rotate(1.2deg); }} }}
@keyframes wd {{ from {{ opacity:0; transform:translateY(40px); }} to {{ opacity:1; transform:none; }} }}
@keyframes sh {{ from {{ opacity:0; transform:translateY(40px); }} to {{ opacity:1; transform:none; }} }}
@media (max-width:900px) {{
  .top nav {{ display:none; }}
  .stage {{ flex-direction:column; padding:20px 0; min-height:520px; }}
  .words {{ flex-direction:column; gap:min(62vw,360px); font-size:clamp(64px,19vw,120px); text-align:center; }}
  .obj {{ width:min(86vw,460px); }}
  .foot {{ grid-template-columns:1fr; text-align:left; }} .foot .pill {{ justify-self:start; }} .stat {{ justify-self:start; text-align:left; }}
  .story, .visit {{ grid-template-columns:1fr; }} .grid {{ grid-template-columns:1fr 1fr; }} .steps {{ grid-template-columns:1fr 1fr; gap:10px; }}
}}
@media (max-width:520px) {{ .grid {{ grid-template-columns:1fr; }} .logo b {{ display:none; }} }}
</style>
<script>document.documentElement.classList.add('js');</script></head>
<body>
<div class="demo">Concept demo by <a href="../../index.html">Devansh — Your Growth Partner</a> · {e(s['brand'])} is not a real business · <a href="{link}" target="_blank" rel="noopener">Get a website like this</a></div>
<header class="hero">
  <div class="top"><a class="logo" href="#"><i>{e(s['mark'])}</i><b>{e(s['brand'])}</b></a>
    <nav aria-label="Main">{''.join(f'<a href="#{["story","products","visit"][i]}">{e(n)}</a>' for i, n in enumerate(s['nav']))}</nav>
    <a class="pill" href="{link}" target="_blank" rel="noopener">{WA_SVG}{e(s['cta'])}</a></div>
  <div class="stage">{shape_svg(s)}
    <h1 class="words"><span>{e(s['w1'])}</span><span>{e(s['w2'])}</span></h1>
    <div class="obj"><img src="img/hero.webp" alt="{e(s['brand'])} — {e(s['kind'])}" fetchpriority="high" /></div>
  </div>
  <div class="foot"><p>{e(s['intro'])}</p><a class="pill" href="{link}" target="_blank" rel="noopener">{WA_SVG}{e(s['cta'])}</a><div class="stat"><b>{e(s['stat'][0])}</b><span>{e(s['stat'][1])}</span></div></div>
</header>
<div class="mq" aria-hidden="true"><div>{mq} <i>✦</i> {mq} <i>✦</i> </div></div>
<main>
<section class="sec" id="story"><div class="wrap story">
  <div class="rise"><p class="kick">{e(s['nav'][0])}</p><h2>{e(s['story_t'])}</h2><p class="lead">{e(s['story_p'])}</p><ul>{points}</ul></div>
  <div class="story-vis rise"><img src="img/{'alt1' if os.path.exists(os.path.join(ROOT, s['id'], 'img', 'alt1.webp')) else 'hero'}.webp" alt="" loading="lazy" /></div>
</div>
<div class="wrap"><ol class="steps">{steps}</ol></div></section>
<section class="sec products" id="products"><div class="wrap">
  <div class="ph rise"><div><p class="kick">{e(s['nav'][1])}</p><h2>{e(s['menu_t'])}</h2></div><p>Prices in this demo are sample prices. Order anything on WhatsApp.</p></div>
  <div class="grid">{menu}</div></div></section>
<section class="sec quote"><div class="wrap rise"><span class="tag">Sample review</span><blockquote>“{e(s['quote'][0])}”</blockquote><cite>{e(s['quote'][1])}</cite></div></section>
<section class="sec" id="visit"><div class="wrap visit">
  <div class="vc rise"><p class="kick">{e(s['nav'][2])}</p><h2>Come by, or just message us.</h2><p>{e(s['hours'])}<br />{e(s['addr'])}</p><a class="pill" href="{link}" target="_blank" rel="noopener">{WA_SVG}{e(s['cta'])}</a></div>
  <div class="map rise" role="img" aria-label="Map"><svg viewBox="0 0 600 340" preserveAspectRatio="xMidYMid slice"><rect width="600" height="340" fill="#e8eaed"/><rect x="420" y="20" width="150" height="110" rx="14" fill="#c3ecb2"/><rect x="30" y="210" width="170" height="100" rx="14" fill="#c3ecb2"/><path d="M-10 190 L 610 150" stroke="#fff" stroke-width="26"/><path d="M-10 190 L 610 150" stroke="#fde293" stroke-width="12"/><path d="M230 -10 L 270 350" stroke="#fff" stroke-width="20"/><path d="M470 -10 L 440 350" stroke="#fff" stroke-width="16"/></svg>
    <svg class="pin" viewBox="0 0 24 34"><path fill="#EA4335" d="M12 0C5.4 0 0 5.2 0 11.7 0 20.5 12 34 12 34s12-13.5 12-22.3C24 5.2 18.6 0 12 0z"/><circle cx="12" cy="11.7" r="4.4" fill="#A50E0E"/></svg><span>Open in Google Maps</span></div>
</div></section>
</main>
<footer><div class="wrap"><a class="logo" href="#"><i>{e(s['mark'])}</i>{e(s['brand'])}</a>
  <div class="soc"><a href="#" aria-label="Instagram"><img src="../../assets/logos/instagram.svg" alt="" /></a><a href="#" aria-label="Facebook"><img src="../../assets/logos/facebook.svg" alt="" /></a><a href="#" aria-label="Google"><img src="../../assets/logos/google-g.svg" alt="" /></a><a href="{link}" aria-label="WhatsApp"><img src="../../assets/logos/whatsapp.svg" alt="" /></a></div>
  <small>Concept demo · {e(s['brand'])} is a fictional business · Product render made with AI · Website by <a href="../../index.html">Devansh — Your Growth Partner</a></small></div></footer>
<a class="float" href="{link}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a>
<script>
const io = new IntersectionObserver(es => es.forEach(x => {{ if (x.isIntersecting) {{ x.target.classList.add('in'); io.unobserve(x.target); }} }}), {{ threshold: .12 }});
document.querySelectorAll('.rise').forEach(el => io.observe(el));
const fl = document.querySelector('.float'); const tf = () => {{ const on = scrollY > innerHeight * .7; fl.style.opacity = on ? 1 : 0; fl.style.pointerEvents = on ? 'auto' : 'none'; }}; addEventListener('scroll', tf, {{ passive: true }}); tf();
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && matchMedia('(pointer:fine)').matches) {{
  const o = document.querySelector('.obj'); document.querySelector('.hero').addEventListener('mousemove', ev => {{
    const x = (ev.clientX / innerWidth - .5) * 18, y = (ev.clientY / innerHeight - .5) * 12;
    o.style.translate = x + 'px ' + y + 'px'; }});
}}
</script>
</body></html>
'''

if __name__ == '__main__':
    for s in [x for x in SITES if x['id'] != 'gym']:  # gym is hand-built 3D (samples/gym/index.html)
        d = os.path.join(ROOT, s['id']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(page(s)); print('built', s['id'])
