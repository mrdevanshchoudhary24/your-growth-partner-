"""Builds the main pages. Edit the text here, then run: python3 tools/build.py
Writes index.html, about/, pricing/, website-design/, video-editing/, social-media-marketing/, 404.html, sitemap.xml, robots.txt."""
import hashlib, json, pathlib, re
from html import escape
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://devanshyourgrowthpartner.online'
DB_URL, DB_KEY = 'https://sltivjncmxynrqdgkpfm.supabase.co', 'sb_publishable_VkI-mWNlMsDJpSQGbLMa7w__6o6MaZA'  # publishable: visitors can only add an enquiry
OLD = 'https://devanshyourgrowthpartner.pages.dev/assets/media/'  # before/after clips still live only in the first upload
IG, YT, FB = 'https://www.instagram.com/devansh.yourgrowthpartner/', 'https://www.youtube.com/@DevanshYourGrowthPartner', 'https://www.facebook.com/profile.php?id=61596659611307'
LI = 'https://www.linkedin.com/in/devanshchoudhary24/'
UPDATED = '2026-12-26'
ver = lambda f: f'/assets/{f}?v=' + hashlib.sha256((ROOT / 'assets' / f).read_bytes()).hexdigest()[:8]
wa = lambda t: 'https://wa.me/919636396321?text=' + quote('Hi Devansh, ' + t)
def btn(label, msg, cls='wa'): return f'<a class="btn {cls}" href="{wa(msg)}" target="_blank" rel="noopener"><img src="/assets/logos/whatsapp.svg" alt="" width="23" height="23">{label}</a>'

BIZ = {'@type': 'ProfessionalService', '@id': SITE + '/#business', 'name': 'Devansh | Your Growth Partner', 'alternateName': ['Devansh Your Growth Partner', 'devansh.yourgrowthpartner'], 'url': SITE + '/',
  'logo': SITE + '/assets/img/logo-512.png', 'image': SITE + '/assets/img/share.jpg', 'telephone': '+919636396321', 'priceRange': '₹1,100 to ₹55,000',
  'description': 'Website design, reel and video editing, and social media marketing for businesses across India.',
  'address': {'@type': 'PostalAddress', 'addressLocality': 'Sikar', 'addressRegion': 'Rajasthan', 'addressCountry': 'IN'}, 'areaServed': {'@type': 'Country', 'name': 'India'},
  'founder': {'@type': 'Person', '@id': SITE + '/about/#devansh', 'name': 'Devansh Choudhary', 'url': SITE + '/about/', 'image': SITE + '/assets/img/devansh-choudhary.jpg'}, 'sameAs': [IG, YT, FB],
  'knowsAbout': ['Website design', 'Landing pages', 'Reel editing', 'Video editing', 'Social media marketing', 'Meta ads', 'Google ads', 'Google Business Profile']}

def page(path, title, desc, body, cur='', schema=(), index=True):
    url = SITE + path
    graph = [BIZ, {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'en-IN', 'about': {'@id': SITE + '/#business'}}, *schema]
    ld = f'<link rel="canonical" href="{url}">\n<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>' if index else '<meta name="robots" content="noindex">'
    nav = ''.join(f'<a class="l" href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in [('/website-design/', 'Websites'), ('/video-editing/', 'Video editing'), ('/social-media-marketing/', 'Social media'), ('/samples/', 'Samples'), ('/pricing/', 'Prices'), ('/about/', 'About')])
    html = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Devansh | Your Growth Partner"><meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/img/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1e261b">
<link rel="icon" href="/assets/img/logo-512.png">
<link rel="preload" href="/assets/fonts/dmserif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver('phone.css')}">
<link rel="stylesheet" href="{ver('site.css')}">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/img/logo.png" alt="" width="44" height="44"><div><b>Devansh</b><span>Your Growth Partner</span></div></a>
  {nav}{btn('WhatsApp', 'I saw your website. I want to grow my business.')}
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div><p class="big">Devansh</p><p>Your Growth Partner. Based in Sikar, Rajasthan, working with businesses across India.</p></div>
  <div><b>Services</b><a href="/website-design/">Website design</a><a href="/video-editing/">Reel and video editing</a><a href="/social-media-marketing/">Social media marketing</a><a href="/samples/">Sample websites</a><a href="/pricing/">Prices</a><a href="/about/">About Devansh Choudhary</a></div>
  <div><b>Find me</b><a href="{wa('I saw your website.')}" target="_blank" rel="noopener">WhatsApp 96363 96321</a><a href="{IG}" target="_blank" rel="me noopener">Instagram</a><a href="{YT}" target="_blank" rel="me noopener">YouTube</a><a href="{FB}" target="_blank" rel="me noopener">Facebook</a><a href="{LI}" target="_blank" rel="me noopener">LinkedIn</a></div>
  <p class="legal"><a href="/terms/">Terms and conditions</a><a href="/refund-policy/">Refund policy</a><a href="/privacy-policy/">Privacy policy</a></p>
</div></footer>
<script src="{ver('site.js')}" defer></script>
</body>
</html>
'''
    f = ROOT / path.lstrip('/')
    f = f / 'index.html' if path.endswith('/') else f
    f.parent.mkdir(exist_ok=True); f.write_text(html)

def faq(items, title='Questions people ask first'):
    h = f'<section class="band"><div class="wrap qa"><h2>{title}</h2><div>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div></div></section>'
    return h, {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in items]}

def enquiry(pick):
    opts = ''.join(f'<option{" selected" if o == pick else ""}>{o}</option>' for o in ['Website', 'Video editing', 'Social media and ads', 'Not sure yet'])
    return f'''<section class="band olive dark-form ask" id="enquiry-form"><div class="wrap">
  <div><h2>Tell me about your business</h2><p class="sub">Say what you do and where your customers come from today. I will tell you what I would fix first, and what it costs.</p>{btn('Message me on WhatsApp', 'I saw your website. Here is my business:')}</div>
  <form id="enquiry" data-url="{DB_URL}" data-key="{DB_KEY}">
    <label>Your name<input name="name" required minlength="2" maxlength="80" autocomplete="name"></label>
    <label>WhatsApp number<input name="phone" required type="tel" inputmode="tel" pattern="[0-9+ \\(\\)\\-]{{10,18}}" title="Enter a 10-digit phone number" autocomplete="tel"></label>
    <label class="w">What do you need?<select name="service">{opts}</select></label>
    <label class="w">About your business (optional)<textarea name="message" maxlength="900"></textarea></label>
    <label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
    <button class="btn w" type="submit">Send enquiry</button>
    <p class="out w" role="status"></p><small class="w">I use your details only to reply to you and do your work. <a href="/privacy-policy/">Privacy policy</a></small>
  </form>
</div></section>'''

def plans(items, ask):
    """Three price cards: who it is for, price, button, then what is in it. tag is the small label on the coloured part."""
    out = ''
    for (n, p, per, yes, no), (who, unit, tag) in zip(items, CARD[ask]):
        lead = ''.join(f'<p class="lead">{x}, plus:</p>' for x in yes if x.startswith('Everything in'))
        li = ''.join(f'<li>{x}</li>' for x in yes if not x.startswith('Everything in')) + ''.join(f'<li class="no">Not included: {x}</li>' for x in no)
        was = ''
        if n in WAS:
            old, new = WAS[n]
            assert p == f'₹{new:,}'
            was = f'<p class="was"><s><span class="sr">Regular price </span>₹{old:,}</s><b>{(old - new) * 100 // old}% off</b></p>'
        out += f'<div class="plan"><div class="hd"><span class="tag">{tag}</span><h3 class="big">{n}</h3><p class="who">{who}</p>{was}<p class="big amt">{p}</p><p class="per">{unit}</p><a class="btn" href="{wa(f"I want to know about {ask}: {n}.")}" target="_blank" rel="noopener"><img src="/assets/logos/whatsapp.svg" alt="">Ask on WhatsApp</a></div><div class="in">{lead}<ul>{li}</ul></div></div>'
    return f'<div class="plans">{out}</div>'

def service(name, desc, path, offers):
    return [{'@type': 'Service', 'name': name, 'description': desc, 'url': SITE + path, 'provider': {'@id': SITE + '/#business'}, 'areaServed': {'@type': 'Country', 'name': 'India'},
             'offers': [{'@type': 'Offer', 'name': n, 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': lo, 'maxPrice': hi, 'priceCurrency': 'INR'}} for n, lo, hi in offers]},
            {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': name, 'item': SITE + path}]}]

TOPS = json.loads((ROOT / 'tools/screens.json').read_text())  # colour behind the phone's clock for each sample
CLOCK = '<div class="ph-t" aria-hidden="true"><b>9:41</b><svg viewBox="0 0 78 14" fill="currentColor"><rect x="0" y="9" width="3.4" height="5" rx="1"/><rect x="5" y="6.4" width="3.4" height="7.6" rx="1"/><rect x="10" y="3.4" width="3.4" height="10.6" rx="1"/><rect x="15" y="0" width="3.4" height="14" rx="1"/><path d="M34 2.6c3.300 0 6.300 1.300 8.500 3.400l1.500-1.600A14.500 14.500 0 0034 .4c-3.900 0-7.400 1.500-10 4l1.500 1.600A12.300 12.300 0 0134 2.600zm0 4.400c2.100 0 4 .8 5.400 2.100l1.500-1.600A10 10 0 0034 4.800a10 10 0 00-6.900 2.700l1.500 1.600A7.800 7.800 0 0134 7zm0 4.200c-.9 0-1.700.3-2.300.9L34 14l2.300-1.900c-.6-.6-1.400-.9-2.300-.9z"/><rect x="50.600" y=".6" width="23" height="12.800" rx="3.800" fill="none" stroke="currentColor" stroke-opacity=".5" stroke-width="1.200"/><rect x="52.400" y="2.400" width="19.400" height="9.200" rx="2.300"/><path d="M75.200 4.800v4.400c.9-.4 1.500-1.200 1.500-2.200s-.6-1.800-1.500-2.200z" opacity=".5"/></svg></div>'
KEYS = '<i class="ph-k"></i>' * 4
def phone(inner, top='#000', light=False, cls=''): return f'<div class="ph{cls}"><div class="ph-b">{KEYS}</div><div class="ph-s{" lt" if light else ""}" style="--top:{top}">{CLOCK}<div class="ph-v">{inner}</div></div></div>'
def site_phone(i, alt='', lazy=True): return phone(f'<img src="/assets/samples/screens/{i}.webp" alt="{alt}" width="585" height="1185"{" loading=lazy" if lazy else ""}>', *TOPS[i])
def reel_phone(f, alt): return phone(f'<img src="/assets/media/{f}.jpg" alt="{alt}" width="540" height="960">', cls=' reel')
SITES = [('school', 'School', 'Admissions, fees and bus routes'), ('coaching', 'Coaching', 'Courses, scholarship and demo class'), ('general-store', 'Shop', 'Cart and orders on WhatsApp'), ('electronics', 'Showroom', 'Products and EMI calculator'), ('homestay', 'Homestay', 'Rooms, live price and booking'), ('company', 'Office', 'Services and consultation booking'), ('filter-coffee', 'Café', '3D scroll story and menu'), ('gym', 'Gym', '3D design and free trial')]
def sites(ids): return '<div class="sites">' + ''.join(f'<a class="site" href="/samples/{i}/" data-open="{i}" data-name="{n}">{site_phone(i, n + " sample website on a phone")}<h3>{n}</h3><p>{p}</p></a>' for i, n, p in SITES if i in ids) + '</div>'
def video(f, title, text): return '<div>' + phone(f'<video controls playsinline preload="none" src="/assets/media/{f}.mp4" poster="/assets/media/{f}.jpg" aria-label="{title}"></video>', cls=' reel') + f'<h3>{title}</h3><p>{text}</p></div>'
VIDS = f'''<div class="vids">
  <div>{phone(f'<video id="ba" controls playsinline preload="none" src="{OLD}edit-after.mp4" poster="{OLD}edit-after.jpg" aria-label="Talking video, before and after editing"></video>', cls=' reel')}
    <div class="seg" role="group" aria-label="Compare the edit">''' + ''.join(f'<button type="button" aria-pressed="{p}" data-src="{OLD}edit-{k}.mp4" data-poster="{OLD}edit-{k}.jpg">{k.title()}</button>' for k, p in [('before', 'false'), ('after', 'true')]) + f'''</div>
    <h3>Talking video edit</h3><p>Shot on a phone, then given bold captions, a new frame and drawings.</p></div>
  {video('reel-what', 'Service reel', 'Everything a business offers, in 33 seconds.')}
  {video('reel-who', 'Brand intro reel', 'Who the business is and the problem it solves.')}
</div>'''

SOCIAL = ''.join(f'<a href="{u}" target="_blank" rel="me noopener"><img src="/assets/logos/{i}.svg" alt="">{n}</a>' for u, i, n in [(LI, 'linkedin', 'LinkedIn'), (IG, 'instagram', 'Instagram'), (YT, 'youtube', 'YouTube'), (FB, 'facebook', 'Facebook')])
# ---------- packages: the service pages and /pricing/ both read these ----------
CARD = {  # who each package is for, how it is paid, label. Reel savings are against single reels at 1,100 each.
  'websites': [('For one service or a new business', 'one time', 'Live in 5 to 7 days'), ('For shops, schools and offices', 'one time', 'Live in 10 to 14 days'), ('For selling your products online', 'one time', 'Live in 3 to 4 weeks')],
  'video editing': [('8 reels a month, two a week', 'a month', 'Save ₹1,300'), ('15 reels a month, one every other day', 'a month', 'Save ₹3,500'), ('30 reels a month, one every day', 'a month', 'Save ₹9,000')],
  'social media packages': [('For getting your business online', 'a month', '8 reels'), ('For getting leads from ads', 'a month', '12 reels + Meta ads'), ('For handing over all your marketing', 'a month', 'Reels, ads + website')]}
WEB = [('Landing page', '₹10,000', '', ['One page with your services and products', 'Reviews and photo gallery', 'WhatsApp button and Google Map', 'Links to your social accounts'], ['admin panel, extra pages']),
  ('Business website', '₹18,000', '', ['Everything in the landing page', '4 to 6 pages', 'Enquiry form your customers fill in', 'Admin panel with every enquiry, your visitors, and where they came from', 'Basic SEO and Google Search Console setup'], ['editing it yourself, online payments']),
  ('E-commerce store', '₹30,000', '', ['Everything in the business website', 'Products, cart and checkout', 'Online payments and cash on delivery', 'Add products, prices, photos and offers yourself', 'Order list with Excel export', 'Alert for every new order', '3 months of support'], ['payment gateway fees'])]
WAS = {'Landing page': (14000, 10000), 'Business website': (25000, 18000), 'E-commerce store': (42000, 30000)}  # regular price, founding client price
OFFER = 'These are founding client prices, for my first clients. After that, the regular price applies.'
CUSTOM = f'''<div class="custom"><div><h3 class="big">Need something different?</h3><p>Booking, admissions, member login or anything else. Tell me what the website should do, and I will send you a fixed price.</p></div><a class="btn" href="#enquiry-form" data-pick="Website" data-msg="I need a custom website. It should: ">Send your requirement</a></div>
<div class="custom care"><div><h3 class="big">Website maintenance</h3><p>For websites with an admin panel. Covers bug fixes, getting the site working again if it stops, and small design fixes.</p><p class="not">Not included: new pages and design changes you ask for. These are priced separately.</p></div><p class="big fee">₹6,000<span>a year</span></p></div>'''
VID = [('Basic', '₹7,500', '8 reels a month', ['Captions and music', 'Basic motion graphics', 'Cover image', '48-hour delivery'], ['script, shooting']),
  ('Standard', '₹13,000', '15 reels a month', ['Captions and music', 'Basic motion graphics', 'Cover image', '48-hour delivery'], ['script, shooting']),
  ('Pro', '₹24,000', '30 reels a month', ['Everything in Standard', 'Advanced motion graphics', '2 AI ad videos'], ['script, shooting'])]
SOC = [('Starter', '₹15,000', 'a month', ['8 reels, edited, captioned and posted', 'Instagram and Facebook profile setup', 'Google Business Profile setup', 'WhatsApp Business setup', 'Monthly report'], ['landing page, ads']),
  ('Growth', '₹35,000', 'a month', ['12 reels, edited, captioned and posted', 'Everything in Starter', 'Meta ads, for budgets up to ₹30,000', 'One landing page', 'Lead form connected to WhatsApp', 'Weekly lead report'], ['full website, Google ads']),
  ('Full system', '₹55,000', 'a month', ['16 to 20 reels a month', 'Meta and Google ads', 'Full website, 4 to 6 pages', 'Lead sheet with WhatsApp follow-up', '2 AI ad videos a month', 'I shoot 3 days a month (Rajasthan)', 'Monthly report and strategy call'], [])]
# ---------- home ----------
q, qs = faq([
  ('How long does a website take?', 'A landing page takes 5 to 7 days, a business website 10 to 14 days, and an e-commerce store 3 to 4 weeks. The clock starts when I have your photos, prices and details.'),
  ('Do you work with businesses outside Rajasthan?', 'Yes. Websites, editing, social media and ads are all done online, for businesses anywhere in India. On-site shoots are only in Rajasthan. Everyone else gets a shoot guide.'),
  ('Who owns the website, domain and ad account?', 'You do. The domain is registered in your name and the ad account stays yours.'),
  ('Is there a contract?', 'We both sign an agreement before work starts. Monthly work has no lock-in, and each month is paid in full in advance.'),
  ('Is the ad budget included in the price?', 'No. You pay Meta or Google directly for ads, so you always see where that money goes.')])
home = f'''<section class="hero olive"><div class="wrap">
  <div><h1>Be the business they find on their phone</h1>
    <p class="sub">I design your website, edit your reels and run your social media and ads, so customers find you and message you on WhatsApp.</p>
    <div class="acts">{btn('Message me on WhatsApp', 'I saw your website. I want to grow my business.')}<a class="btn line" href="/pricing/">See prices</a></div></div>
  <div class="try">
    <div class="pick"><p>Pick a business, try its website</p><div>{''.join(f'<button type="button" data-id="{i}" data-top="{TOPS[i][0]}" data-light="{int(TOPS[i][1])}" aria-pressed="{"true" if k == 0 else "false"}">{n}</button>' for k, (i, n, _) in enumerate(SITES[:6]))}</div></div>
    <div class="stage">{site_phone('school', 'School sample website on a phone', False)}<a class="tap" href="/samples/school/">Use this website</a></div>
  </div>
</div></section>

<section class="band" id="services"><div class="wrap">
  <h2>What I do, and what it costs</h2>
  <div class="svc">
    <a href="/website-design/"><h3 class="big">Website design</h3><p>A fast site that works on phones, with your prices, map and WhatsApp button.</p><p class="cost">from<b>₹10,000</b>one time</p></a>
    <a href="/video-editing/"><h3 class="big">Reel and video editing</h3><p>Send your clip. Get it back in 48 hours with captions, music, graphics and a cover.</p><p class="cost">from<b>₹1,100</b>a reel</p></a>
    <a href="/social-media-marketing/"><h3 class="big">Social media and ads</h3><p>Reels, posting, Google profile and Meta ads, handled every month.</p><p class="cost">from<b>₹15,000</b>a month</p></a>
  </div>
  <p class="also">I also make AI ad videos, set up Google Business Profiles, and build WhatsApp follow-up systems so no enquiry is forgotten.</p>
  <a class="btn line" href="/pricing/">See all prices</a>
</div></section>

<section class="band gold"><div class="wrap">
  <h2>From first message to live website</h2>
  <ol class="steps">
    <li><span class="when">Day 0</span><p class="big">We talk on WhatsApp</p><p>You explain your business. I tell you which package fits.</p></li>
    <li><span class="when">Day 1 to 2</span><p class="big">You send the details</p><p>Logo, photos and prices. No photos yet? I show you how to take them.</p></li>
    <li><span class="when">Day 3 to 6</span><p class="big">I build it</p><p>You get a preview link and open it on your own phone.</p></li>
    <li><span class="when">Day 5 to 7</span><p class="big">It goes live</p><p>One round of corrections, then it opens on your domain.</p></li>
  </ol>
  <p class="terms" style="color:inherit">These are the days for a landing page. Bigger websites take longer.</p>
</div></section>

<section class="band" id="websites"><div class="wrap">
  <h2>Open one and use it like a customer</h2><p class="sub">Tap a phone and the website runs inside it. Add to cart, check a fee, book a slot. I designed these to show what is possible, so the businesses in them are fictional.</p>
  {sites([s[0] for s in SITES])}
  <a class="btn line" href="/samples/">See all 13 samples</a>
</div></section>

<section class="band dark" id="videos"><div class="wrap"><h2>Now watch the video work</h2><p class="sub">Best with the sound on.</p>{VIDS}</div></section>

<section class="band olive me intro" id="about"><div class="wrap"><div><h2>I'm Devansh Choudhary</h2><p class="sub">Founder of Devansh — Your Growth Partner, a marketing agency in Sikar, Rajasthan. I help businesses find the right customers through strategy, ads, reels and websites.</p><div class="social">{SOCIAL}</div><a class="btn line" href="/about/">Know more about Devansh Choudhary</a></div>
  <img class="pic" src="/assets/img/devansh-choudhary.jpg" alt="Devansh Choudhary, founder of Devansh — Your Growth Partner" width="800" height="800" loading="lazy"></div></section>
{q}
{enquiry('Not sure yet')}'''
page('/', 'Devansh | Website Design, Video Editing & Social Media Agency', 'Website design from ₹10,000, reel editing from ₹1,100 and monthly social media marketing for businesses across India. Try 13 sample websites, then message Devansh on WhatsApp.', home, '/',
     [{'@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': 'Devansh | Your Growth Partner', 'publisher': {'@id': SITE + '/#business'}}, qs])

def top(crumb, h1, text, msg, visual):
    return f'<section class="top olive"><div class="wrap"><div><h1>{h1}</h1><p class="sub">{text}</p>{btn("Ask on WhatsApp", msg)}</div><div class="pair">{visual}</div></div></section>'

# ---------- website design ----------
q, qs = faq([
  ('How much does a website cost?', 'A one-page landing website is ₹10,000. A 4 to 6 page business website with an enquiry form and admin panel is ₹18,000. An e-commerce store is ₹30,000. For anything else, send your requirement and I will give you a fixed price.'),
  ('Are there yearly charges?', 'You pay for your own domain every year. Maintenance for a website with an admin panel is ₹6,000 a year. It covers bug fixes, getting the site working again if it stops, and small design fixes. New pages and design changes you ask for are priced separately.'),
  ('Can I change prices and photos myself?', 'Yes, with the e-commerce store. With the other two, you send me the change and I make it for a small charge.'),
  ('What do you need from me to start?', 'Your logo, 8 to 15 photos, your services and prices, address and timings, WhatsApp number and social links.'),
  ('Can I get changes after delivery?', 'One round of corrections is included. Send them all together and they are done the same day. Later changes are charged separately.'),
  ('Do you give refunds?', 'No, there is no refund on website work. That is why we agree on the plan and content before I start.')])
body = top('Website design', 'Website design for businesses that want enquiries', 'Your customers open your site on a phone, see your prices and photos, and message you on WhatsApp. Landing pages are live in 5 to 7 days.', 'I want a website for my business.', site_phone('coaching', 'Coaching institute sample website', False) + site_phone('electronics', 'Showroom sample website', False)) + f'''
<section class="band" id="prices"><div class="wrap"><h2>Three sizes of website</h2><p class="sub">One-time prices. The domain is bought in your name. {OFFER}</p>
{plans(WEB, 'websites')}{CUSTOM}
<p class="allp"><a href="/pricing/">See prices for all services</a></p>
</div></section>
<section class="band gold"><div class="wrap"><h2>Try the ones I have designed</h2><p class="sub" style="color:inherit">Tap a phone and use the website inside it. The businesses are fictional.</p>{sites(['school', 'coaching', 'general-store', 'homestay'])}<a class="btn line" href="/samples/">See all 13 samples</a></div></section>
{q}{enquiry('Website')}'''
d = 'Website design for shops, schools, coaching institutes, showrooms and offices in India. Landing pages from ₹10,000, live in 5 to 7 days, with WhatsApp and Google Map built in.'
page('/website-design/', 'Website Design from ₹10,000 | Devansh, Your Growth Partner', d, body, '/website-design/', service('Website design', d, '/website-design/', [('Landing page', 10000, 10000), ('Business website', 18000, 18000), ('E-commerce store', 30000, 30000)]) + [qs])

# ---------- video editing ----------
q, qs = faq([
  ('How much does it cost to edit one reel?', 'A single reel of 30 to 60 seconds is ₹1,100. Monthly packs bring that down to ₹800 to ₹940 a reel.'),
  ('How do I send my video?', 'Shoot it on your phone and share the original file through a Google Drive link. Files sent as normal WhatsApp videos lose quality.'),
  ('How fast do I get it back?', 'Within 48 hours of getting your clip.'),
  ('Do you write the script?', 'Yes, for ₹200 a reel. Shooting is not part of an editing package.'),
  ('What if I want changes?', 'One round of corrections is included. Send them all together and they are done the same day. After that, each change is charged separately. There is no refund on editing work.')])
body = top('Video editing', 'Reel and video editing in 48 hours', 'You shoot on your phone. I add the captions, music, graphics and cover, and send back a reel that is ready to post.', 'I want my reels edited.', reel_phone('reel-what', 'Service reel cover') + reel_phone('reel-who', 'Brand intro reel cover')) + f'''
<section class="band dark"><div class="wrap"><h2>See the edit</h2><p class="sub">Switch between before and after on the first one.</p>{VIDS}</div></section>
<section class="band" id="prices"><div class="wrap"><h2>One reel or a full month</h2><p class="sub">Every reel is 30 to 60 seconds. A single reel is ₹1,100.</p>
{plans(VID, 'video editing')}
<p class="allp"><a href="/pricing/">See prices for all services</a></p>
</div></section>
{q}{enquiry('Video editing')}'''
d = 'Reel and video editing for creators and businesses in India. ₹1,100 a reel or monthly packs from ₹7,500, with captions, music, graphics and a cover, delivered in 48 hours.'
page('/video-editing/', 'Reel & Video Editing from ₹1,100 | Devansh, Your Growth Partner', d, body, '/video-editing/', service('Reel and video editing', d, '/video-editing/', [('Single reel', 1100, 1100), ('Basic, 8 reels a month', 7500, 7500), ('Standard, 15 reels a month', 13000, 13000), ('Pro, 30 reels a month', 24000, 24000)]) + [qs])

# ---------- social media ----------
q, qs = faq([
  ('What does the results guarantee mean?', 'We agree a target in writing before we start, such as a number of leads in 90 days. If it is missed, I keep working for free until it is met. You need to spend the agreed ad budget and reply to leads on time. Ad spend is not refunded.'),
  ('Is the ad budget included?', 'No. You pay Meta or Google directly, from your own ad account.'),
  ('Is there a lock-in?', 'No. It runs month to month, and each month is paid in full in advance.'),
  ('Who shoots the videos?', 'In Starter and Growth, you shoot and I guide you. In Full System, I shoot 3 days a month. On-site shoots are only in Rajasthan.'),
  ('Which platforms do you handle?', 'Instagram, Facebook, Google Business Profile and WhatsApp Business. Full System adds Google ads.')])
body = top('Social media marketing', 'Social media marketing that ends in a WhatsApp message', 'Reels, posting, your Google profile and ads, planned together and handled every month by one person.', 'I want help with social media and ads.', reel_phone('reel-how', 'Reel cover made for social media') + reel_phone('reel-who', 'Brand intro reel cover')) + f'''
<section class="band" id="prices"><div class="wrap"><h2>Monthly packages</h2><p class="sub">Ad spend is separate. You pay it directly to Meta or Google.</p>
{plans(SOC, 'social media packages')}
<p class="allp"><a href="/pricing/">See prices for all services</a></p>
</div></section>
<section class="band gold"><div class="wrap"><h2>If we miss the target, I keep working free</h2><p class="sub" style="color:inherit">We write the target down before starting. If it is not met, I continue without charging until it is. You keep the ad budget running and reply to leads on time.</p></div></section>
{q}{enquiry('Social media and ads')}'''
d = 'Social media marketing for businesses in India: reels, posting, Google Business Profile, Meta and Google ads. Monthly packages from ₹15,000 with no lock-in and a written target.'
page('/social-media-marketing/', 'Social Media Marketing from ₹15,000 a Month | Devansh', d, body, '/social-media-marketing/', service('Social media marketing', d, '/social-media-marketing/', [('Starter', 15000, 15000), ('Growth', 35000, 35000), ('Full system', 55000, 55000)]) + [qs])

# ---------- prices ----------
body = f'''<section class="top dark prices"><div class="wrap"><div><h1>Prices</h1><p class="sub">Three services, three packages each. All nine are on this page.</p>
  <div class="jump"><a href="#website">Websites</a><a href="#video">Video editing</a><a href="#social">Social media</a></div></div></div></section>
<section class="band dark pr" id="website"><div class="wrap"><h2>Website design</h2><p class="sub">One-time prices. The domain is bought in your name. {OFFER}</p>{plans(WEB, 'websites')}{CUSTOM}
<p class="allp"><a href="/website-design/">More about website design</a></p></div></section>
<section class="band dark pr" id="video"><div class="wrap"><h2>Reel and video editing</h2><p class="sub">Monthly packs. Every reel is 30 to 60 seconds. A single reel is ₹1,100, and the saving on each pack is against that price.</p>{plans(VID, 'video editing')}
<p class="allp"><a href="/video-editing/">More about video editing</a></p></div></section>
<section class="band dark pr" id="social"><div class="wrap"><h2>Social media and ads</h2><p class="sub">Monthly packages. Ad spend is separate, and you pay it directly to Meta or Google.</p>{plans(SOC, 'social media packages')}
<p class="allp"><a href="/social-media-marketing/">More about social media marketing</a></p></div></section>
<section class="band dark pr fine"><div class="wrap"><p>Full payment is due before work starts, and there are no refunds. If I miss a promised result, I keep working for free until it is met. <a href="/terms/">Read the terms</a> and the <a href="/refund-policy/">refund policy</a>.</p></div></section>
{enquiry('Not sure yet')}'''
page('/pricing/', 'Prices for Websites, Reel Editing & Social Media | Devansh', 'All prices in one place: websites from ₹10,000, reel editing from ₹1,100 a reel, and social media and ads from ₹15,000 a month.', body, '/pricing/', [])

# ---------- about ----------
body = f'''<section class="top olive me"><div class="wrap"><div><h1>I'm Devansh Choudhary</h1><p class="sub">Founder of Devansh — Your Growth Partner, a marketing agency in Sikar, Rajasthan. I help businesses find the right customers through strategy, ads, reels and websites.</p><div class="social">{SOCIAL}</div></div>
  <img class="pic" src="/assets/img/devansh-choudhary.jpg" alt="Devansh Choudhary, founder of Devansh — Your Growth Partner, Sikar" width="800" height="800"></div></section>

<section class="band"><div class="wrap story"><h2>Views don't run a business. Customers do.</h2><div>
  <p>Many social media agencies work to bring you views. I started this one in November 2026 to bring you the right customers.</p>
  <p>I kept seeing two kinds of businesses. Some had a good product or service, but no idea how to reach the people who would buy it. Others tried to sell to everyone, so their message landed with no one.</p>
  <p>Neither of them needs more posts first. They need to know who their customer is, and then a clear way to reach that person. That is the work I do.</p></div></div></section>

<section class="band dark"><div class="wrap"><h2>How I work with a business</h2><ol class="steps">
  <li><p class="big">Understand</p><p>What you sell, who buys it today, and how they found you.</p></li>
  <li><p class="big">Find the problem</p><p>Where enquiries stop: the offer, the website, the content or the follow-up.</p></li>
  <li><p class="big">Pick the customer</p><p>We decide who your ideal customer is, so you stop selling to everyone.</p></li>
  <li><p class="big">Build the fix</p><p>Ads, reels, a website or WhatsApp follow-up. Only the parts you need.</p></li></ol></div></section>

<section class="band"><div class="wrap story"><h2>What I'm building now</h2><div>
  <h3>Annadata Fresh Mart, Co-Founder</h3><p>A fresh vegetable delivery business in Sikar. I built <a href="https://annadatafreshmart.com/" target="_blank" rel="noopener">its website</a>, and an app on Google Play is the next step. I handle its marketing too, so I deal with the same questions you do: who is the customer, and why should they order?</p>
  <h3>Devansh — Your Growth Partner, Founder</h3><p>My agency for <a href="/website-design/">websites</a>, <a href="/video-editing/">reel editing</a> and <a href="/social-media-marketing/">social media and ads</a>. You message me, and I do the work.</p></div></div></section>
{enquiry('Not sure yet')}'''
d = 'Devansh Choudhary is the founder of Devansh — Your Growth Partner, a social media marketing and website agency in Sikar, Rajasthan, and co-founder of Annadata Fresh Mart.'
page('/about/', 'Devansh Choudhary | Founder, Devansh — Your Growth Partner', d, body, '/about/', [
  {'@type': 'ProfilePage', '@id': SITE + '/about/#profile', 'url': SITE + '/about/', 'dateModified': UPDATED, 'mainEntity': {'@id': SITE + '/about/#devansh'}},
  {'@type': 'Person', '@id': SITE + '/about/#devansh', 'name': 'Devansh Choudhary', 'url': SITE + '/about/', 'image': SITE + '/assets/img/devansh-choudhary.jpg', 'description': d,
   'jobTitle': 'Founder', 'worksFor': [{'@id': SITE + '/#business'}, {'@type': 'Organization', 'name': 'Annadata Fresh Mart', 'url': 'https://annadatafreshmart.com/'}],
   'homeLocation': {'@type': 'Place', 'name': 'Sikar, Rajasthan, India'}, 'knowsAbout': ['Social media marketing', 'Marketing strategy', 'Meta ads', 'Reel editing', 'Website design'], 'sameAs': [LI, IG, YT, FB]}])

# ---------- policies ----------
POL = [('/terms/', 'Terms and conditions'), ('/refund-policy/', 'Refund policy'), ('/privacy-policy/', 'Privacy policy')]
PROMISE = '''<div class="promise"><h2>If I miss what I promised, I keep working for free</h2><p>When I promise a delivery or a result, I put it in writing before we start. If I do not deliver it on time, or you do not get the result I promised, I keep working without charging you until you do.</p></div>'''
CCPA = 'https://ccpa.doca.gov.in/files/'
LAW_ACT = ('Consumer Protection Act, 2019', 'The main law on consumer rights, misleading ads, complaints and refunds.', 'https://consumeraffairs.gov.in/public/upload/files/CP%20Act%202019_1732700731.pdf', 'Read the Act')
LAWS_ADS = [LAW_ACT,
  ('Misleading Advertisements Guidelines, 2022', 'Claims must be true and provable. It covers bait offers, free offers, disclaimers, and the duties of advertising agencies.', CCPA + 'CCPA_Notification.pdf', 'Read the guidelines'),
  ('Dark Patterns Guidelines, 2023', 'No false urgency, hidden charges, or ads made to look like something else.', CCPA + 'The%20Guidelines%20for%20Prevention%20and%20Regulation%20of%20Dark%20Patterns,%202023_1732707717.pdf', 'Read the guidelines'),
  ('Influencer and endorsement rules', 'Paid promotions must say so clearly, with words such as advertisement, sponsored or paid promotion.', 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=1892527', 'Read the release'),
  ('IT Rules, 2021, updated February 2026', 'AI-made video, audio and images that look real must be clearly labelled.', 'https://www.meity.gov.in/static/uploads/2026/04/93820275c4f00a64fd82884731b6dec4.pdf', 'Read the rules'),
  ('Coaching Sector Guidelines, 2024', 'For coaching institutes: no false claims about selections, results or job guarantees.', CCPA + 'Guidelines%20for%20Prevention%20of%20Misleading%20Advertisement%20in%20Coaching%20Sector,%202024.pdf', 'Read the guidelines'),
  ('Drugs and Magic Remedies Act, 1954', 'For health businesses: limits on ads that claim to treat or cure certain diseases.', 'https://indiacode.gov.in/search?query=Drugs%20and%20Magic%20Remedies', 'Find it on India Code'),
  ('Meta Advertising Standards', 'Not a government law. These are the rules every Facebook and Instagram ad is checked against.', 'https://transparency.meta.com/en-gb/policies/ad-standards/', 'Read the standards')]
LAWS_REFUND = [LAW_ACT,
  ('National Consumer Helpline', 'The government helpline. Call 1915, from 8 am to 8 pm, or register a complaint online.', 'https://consumerhelpline.gov.in/', 'Open the helpline'),
  ('e-Jagriti', 'The government portal for filing a case with a consumer commission online.', 'https://e-jagriti.gov.in/', 'File a case')]
LAWS_PRIVACY = [('Digital Personal Data Protection Act, 2023', 'The law on how personal data may be collected and used in India.', 'https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf', 'Read the Act'),
  ('Data Protection Rules, 2025', 'The rules under that Act. Most duties on businesses apply from May 2027.', 'https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf', 'Read the rules')]
def laws(items): return '<div class="laws">' + ''.join(f'<a href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{d}</span><em>{go}</em></a>' for n, d, u, go in items) + '</div>'
def policy(path, h1, intro, glance, lead, parts, desc):
    def block(b):
        if isinstance(b, list): return '<ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul>'
        return b if b.startswith('<div') else f'<p>{b}</p>'
    parts = parts + [('Contact', ['Devansh Choudhary, Devansh — Your Growth Partner, Sikar, Rajasthan, India.', '<div>' + btn('WhatsApp 96363 96321', 'I have a question about your ' + h1.lower() + '.') + '</div>'])]
    tabs = ''.join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{n.split()[0]}</a>' for u, n in POL)
    toc = ''.join(f'<li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(parts, 1))
    secs = ''.join(f'<section id="s{i}"><span class="n">{i}</span><div><h2>{h}</h2>{"".join(block(b) for b in blocks)}</div></section>' for i, (h, blocks) in enumerate(parts, 1))
    body = f'''<section class="top dark doc"><div class="wrap"><div><nav class="jump" aria-label="Policies">{tabs}</nav><h1>{h1}</h1><p class="sub">{intro}</p><p class="upd">Last updated 26 December 2026</p>
<div class="glance">{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in glance)}</div></div></div></section>
<section class="band docs"><div class="wrap"><aside><b>On this page</b><ol>{toc}</ol></aside><div class="text">{lead}{secs}</div></div></section>'''
    page(path, f'{h1} | Devansh, Your Growth Partner', desc, body, path, [])

policy('/terms/', 'Terms and conditions', 'These terms apply when you hire Devansh — Your Growth Partner for a website, video editing, Meta ad videos, or social media and ads.',
  [('100% payment', 'before the work starts'), ('Signed agreement', 'with the work, price, date and promised result'), ('Free work', 'until a promised result is met')], PROMISE, [
  ('Our agreement', ['Before I start, we both sign a written agreement. It lists the work, the price, the delivery date and any result I promise. That written version is what counts. A price we have agreed does not change later for the same work.']),
  ('Payment', ['You pay 100% of the price before I start. Monthly packages are paid in full before each month begins. There is no lock-in, so you can stop at the end of any month.', 'Your domain, ad spend on Meta or Google, and payment gateway fees are not part of my price. You pay them directly.']),
  ('What the free work promise needs', ['The free work continues until the written promise is met. Some of it depends on you, so please:', ['Send your logo, photos, details and approvals on time.', 'Keep the agreed ad budget running.', 'Reply to your leads on time.'], 'If one of these is late, the delivery date moves by the same number of days.']),
  ('Delivery and changes', ['Delivery days start when I have your payment and everything I need from you. One round of corrections is included with websites and video editing. Send them all together. Later changes, new pages and new designs are priced separately.']),
  ('Meta ad videos: who is responsible', ['Every ad makes a claim, and someone must stand behind it. Between you and me, it works like this:',
    '<div class="duo"><div><h3>You give me the offer or script</h3><p>I make the video ad the way you want it. You are fully responsible for the information in it. The offer, price and claims must be true, not misleading, and you must be able to prove them.</p></div><div><h3>I write the script and offer</h3><p>I am fully responsible that what I write is not misleading. I write from the facts you give me, and you are responsible for those facts. You approve the offer before the ad runs, and you honour it with your customers.</p></div></div>',
    'I will not make an ad that I know is false. The law can also hold a business and its agency responsible, whatever we agree between us.']),
  ('Rules every ad must follow', [['Claims are true, and there is proof for them.', 'Prices, discounts and last dates are real.', 'Conditions of an offer are easy to see.', 'Free means the customer does not pay for it in another way.', 'Paid promotions are marked as ads.', 'AI-made video or voice that looks or sounds real is labelled.', 'Health and coaching ads do not promise cures, selections or jobs.']]),
  ('Laws and official rules', ['Open any of these to read the original.', laws(LAWS_ADS)]),
  ('Who owns what', ['Your website is yours. The domain is registered in your name, and your ad account stays yours.']),
  ('Your content', ['Please send only photos, videos, music and text that you have the right to use. You are responsible for the facts, prices and offers you ask me to publish about your business.']),
  ('Sample websites', ['The businesses in the sample websites are fictional. The samples show what I can build.']),
  ('Law', ['Indian law applies to these terms. Nothing here takes away a right the law gives you.'])],
  'Terms for hiring Devansh, Your Growth Partner: payment, signed agreement, delivery, who is responsible for Meta ad claims, and links to Indian advertising laws.')

policy('/refund-policy/', 'Refund policy', 'I do not give refunds. I stay and deliver the result I promised in writing.',
  [('No refunds', 'as written in our signed agreement'), ('Free work', 'until you have the promised result'), ('Your legal rights', 'stay with you, always')], PROMISE, [
  ('No refunds', ['I do not give refunds on websites, video editing, ad videos, or social media and ads. We both sign an agreement before work starts, and it says this clearly.', 'In place of a refund, I keep working without charging you until you have the result I promised in writing.']),
  ('Your right to complain and claim a refund', ['If you do not get what I promised, you have every right to complain and to claim a refund under Indian consumer law. My policy and our agreement do not take that right away.', 'Under the Consumer Protection Act, 2019, a consumer commission can order a business to return what the customer paid. If a commission orders me to pay a refund, I pay it. Whether the Act covers your purchase can depend on your case, for example if you bought the service for a commercial purpose.', laws(LAWS_REFUND)]),
  ('If something is wrong', ['Message me on WhatsApp with your name, the work and what went wrong, so I can start fixing it. You do not have to do this before you complain to the helpline or a commission.']),
  ('Money paid to others', ['Money paid to Meta, Google, a domain company or a payment gateway goes to them, not to me.']),
  ('Paid twice by mistake', ['If you pay twice for the same work, I return the extra payment.'])],
  'Refund policy of Devansh, Your Growth Partner: no refunds, free work until the promised result is met, and your rights under the Consumer Protection Act, 2019.')

policy('/privacy-policy/', 'Privacy policy', 'What this website collects, why, and how to have it deleted.',
  [('Only what you send', 'your name, number and message'), ('Never sold', 'or given to advertisers'), ('Deleted', 'when you ask')], '', [
  ('What I collect', ['When you send the enquiry form, I get:', ['Your name', 'Your WhatsApp number', 'The service you picked', 'Your message, if you write one', 'The page you sent it from'], 'If you message me on WhatsApp, I also have that chat and the number you used.']),
  ('Why I use it', ['To reply to you, tell you what the work would cost, and do the work if you hire me. I do not sell your details or give them to advertisers.']),
  ('Where it is kept', ['Enquiries are saved in Supabase, a database service. The website is hosted on Cloudflare, which handles technical details such as your IP address to load the site and keep it safe, and may count visits. WhatsApp chats are handled by WhatsApp. These companies may store data outside India.']),
  ('Your customers', ['If I run your website or ads, I may see your customers\' enquiries. I use them only for your work.']),
  ('How long I keep it', ['I keep your enquiry only as long as I need it to reply to you or work with you, or until you ask me to delete it.']),
  ('Your choices', ['You can ask me to show, correct or delete your details, or to stop messaging you. Send a WhatsApp message from the same number. If you are not happy with my answer, you can use the complaint options that Indian data protection law gives you.', laws(LAWS_PRIVACY)]),
  ('Links to other sites', ['Instagram, YouTube, Facebook, LinkedIn and WhatsApp have their own privacy policies.'])],
  'Privacy policy of Devansh, Your Growth Partner: what the enquiry form collects, why, where it is kept, and how to have it deleted.')

page('/404.html', 'Page not found | Devansh', 'This page does not exist.', '<section class="top olive"><div class="wrap"><div><h1>This page does not exist</h1><p class="sub">The link may be old. Start from the home page or open the sample websites.</p><div class="acts"><a class="btn line" href="/">Go to home page</a><a class="btn line" href="/samples/">Open samples</a></div></div></div></section>', index=False)

urls = ['/', '/website-design/', '/video-editing/', '/social-media-marketing/', '/samples/', '/pricing/', '/about/', '/terms/', '/refund-policy/', '/privacy-policy/']
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n' for u in urls) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
