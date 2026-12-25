"""Builds the main pages. Edit the text here, then run: python3 tools/build.py
Writes index.html, website-design/, video-editing/, social-media-marketing/, 404.html, sitemap.xml, robots.txt."""
import hashlib, json, pathlib, re
from html import escape
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://devanshyourgrowthpartner.online'
DB_URL, DB_KEY = 'https://sltivjncmxynrqdgkpfm.supabase.co', 'sb_publishable_VkI-mWNlMsDJpSQGbLMa7w__6o6MaZA'  # publishable: visitors can only add an enquiry
OLD = 'https://devanshyourgrowthpartner.pages.dev/assets/media/'  # before/after clips still live only in the first upload
IG, YT, FB = 'https://www.instagram.com/devansh.yourgrowthpartner/', 'https://www.youtube.com/@DevanshYourGrowthPartner', 'https://www.facebook.com/profile.php?id=61596659611307'
UPDATED = '2026-12-25'
ver = lambda f: f'/assets/{f}?v=' + hashlib.sha256((ROOT / 'assets' / f).read_bytes()).hexdigest()[:8]
wa = lambda t: 'https://wa.me/919636396321?text=' + quote('Hi Devansh, ' + t)
def btn(label, msg, cls='wa'): return f'<a class="btn {cls}" href="{wa(msg)}" target="_blank" rel="noopener"><img src="/assets/logos/whatsapp.svg" alt="" width="23" height="23">{label}</a>'

BIZ = {'@type': 'ProfessionalService', '@id': SITE + '/#business', 'name': 'Devansh | Your Growth Partner', 'alternateName': ['Devansh Your Growth Partner', 'devansh.yourgrowthpartner'], 'url': SITE + '/',
  'logo': SITE + '/assets/img/logo-512.png', 'image': SITE + '/assets/img/share.jpg', 'telephone': '+919636396321', 'priceRange': '₹1,100 to ₹55,000',
  'description': 'Website design, reel and video editing, and social media marketing for businesses across India.',
  'address': {'@type': 'PostalAddress', 'addressLocality': 'Sikar', 'addressRegion': 'Rajasthan', 'addressCountry': 'IN'}, 'areaServed': {'@type': 'Country', 'name': 'India'},
  'founder': {'@type': 'Person', 'name': 'Devansh', 'image': SITE + '/assets/img/devansh.jpg'}, 'sameAs': [IG, YT, FB],
  'knowsAbout': ['Website design', 'Landing pages', 'Reel editing', 'Video editing', 'Social media marketing', 'Meta ads', 'Google ads', 'Google Business Profile']}

def page(path, title, desc, body, cur='', schema=(), index=True):
    url = SITE + path
    graph = [BIZ, {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'en-IN', 'about': {'@id': SITE + '/#business'}}, *schema]
    ld = f'<link rel="canonical" href="{url}">\n<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>' if index else '<meta name="robots" content="noindex">'
    nav = ''.join(f'<a class="l" href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in [('/website-design/', 'Websites'), ('/video-editing/', 'Video editing'), ('/social-media-marketing/', 'Social media'), ('/samples/', 'Samples')])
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
  <div><b>Services</b><a href="/website-design/">Website design</a><a href="/video-editing/">Reel and video editing</a><a href="/social-media-marketing/">Social media marketing</a><a href="/samples/">Sample websites</a></div>
  <div><b>Find me</b><a href="{wa('I saw your website.')}" target="_blank" rel="noopener">WhatsApp 96363 96321</a><a href="{IG}" target="_blank" rel="me noopener">Instagram</a><a href="{YT}" target="_blank" rel="me noopener">YouTube</a><a href="{FB}" target="_blank" rel="me noopener">Facebook</a></div>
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
    <p class="out w" role="status"></p><small class="w">I use your number only to reply to this enquiry.</small>
  </form>
</div></section>'''

def plans(items, ask):
    return '<div class="plans">' + ''.join(f'<div class="plan"><h3>{n}</h3><p class="big">{p}</p><p class="per">{per}</p><ul>' + ''.join(f'<li>{x}</li>' for x in yes) + ''.join(f'<li class="no">Not included: {x}</li>' for x in no) + f'</ul><a class="btn line" href="{wa(f"I want to know about {ask}: {n}.")}" target="_blank" rel="noopener">Ask about this</a></div>' for n, p, per, yes, no in items) + '</div>'

def service(name, desc, path, offers):
    return [{'@type': 'Service', 'name': name, 'description': desc, 'url': SITE + path, 'provider': {'@id': SITE + '/#business'}, 'areaServed': {'@type': 'Country', 'name': 'India'},
             'offers': [{'@type': 'Offer', 'name': n, 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': lo, 'maxPrice': hi, 'priceCurrency': 'INR'}} for n, lo, hi in offers]},
            {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': name, 'item': SITE + path}]}]

thumb = lambda i, alt='', lazy=True: f'<img src="/assets/samples/thumbs/{i}.webp" alt="{alt}" width="420" height="747"{" loading=lazy" if lazy else ""}>'
SITES = [('school', 'School', 'Admissions, fees and bus routes'), ('coaching', 'Coaching', 'Courses, scholarship and demo class'), ('general-store', 'Shop', 'Cart and orders on WhatsApp'), ('electronics', 'Showroom', 'Products and EMI calculator'), ('homestay', 'Homestay', 'Rooms, live price and booking'), ('company', 'Office', 'Services and consultation booking'), ('filter-coffee', 'Café', '3D scroll story and menu'), ('gym', 'Gym', '3D design and free trial')]
def sites(ids): return '<div class="sites">' + ''.join(f'<a class="site" href="/samples/{i}/">{thumb(i, n + " sample website on a phone")}<h3>{n}</h3><p>{p}</p></a>' for i, n, p in SITES if i in ids) + '</div>'
def video(f, title, text): return f'<div><video controls playsinline preload="none" src="/assets/media/{f}.mp4" poster="/assets/media/{f}.jpg" aria-label="{title}"></video><h3>{title}</h3><p>{text}</p></div>'
VIDS = f'''<div class="vids">
  <div><video id="ba" controls playsinline preload="none" src="{OLD}edit-after.mp4" poster="{OLD}edit-after.jpg" aria-label="Talking video, before and after editing"></video>
    <div class="seg" role="group" aria-label="Compare the edit">''' + ''.join(f'<button type="button" aria-pressed="{p}" data-src="{OLD}edit-{k}.mp4" data-poster="{OLD}edit-{k}.jpg">{k.title()}</button>' for k, p in [('before', 'false'), ('after', 'true')]) + f'''</div>
    <h3>Talking video edit</h3><p>Shot on a phone, then given bold captions, a new frame and drawings.</p></div>
  {video('reel-what', 'Service reel', 'Everything a business offers, in 33 seconds.')}
  {video('reel-who', 'Brand intro reel', 'Who the business is and the problem it solves.')}
</div>'''

# ---------- home ----------
q, qs = faq([
  ('How long does a website take?', 'A landing page takes 5 to 7 days, a business website 10 to 14 days, and a complete system 3 to 4 weeks. The clock starts when I have your photos, prices and details.'),
  ('Do you work with businesses outside Rajasthan?', 'Yes. Websites, editing, social media and ads are all done online, for businesses anywhere in India. On-site shoots are only in Rajasthan. Everyone else gets a shoot guide.'),
  ('Who owns the website, domain and ad account?', 'You do. The domain is registered in your name and the ad account stays yours.'),
  ('Is there a contract?', 'Monthly work has no lock-in. You pay 50% in advance.'),
  ('Is the ad budget included in the price?', 'No. You pay Meta or Google directly for ads, so you always see where that money goes.')])
home = f'''<section class="hero olive"><div class="wrap">
  <div><h1>Be the business they find on their phone</h1>
    <p class="sub">I design your website, edit your reels and run your social media and ads, so customers find you and message you on WhatsApp.</p>
    <div class="acts">{btn('Message me on WhatsApp', 'I saw your website. I want to grow my business.')}<a class="btn line" href="#services">See prices</a></div></div>
  <div class="try">
    <div class="pick"><p>Pick a business, try its website</p><div>{''.join(f'<button type="button" data-id="{i}" aria-pressed="{"true" if k == 0 else "false"}">{n}</button>' for k, (i, n, _) in enumerate(SITES[:6]))}</div></div>
    <div class="phone">{thumb('school', 'School sample website on a phone', False)}<a class="tap" href="/samples/school/">Tap to use it</a></div>
  </div>
</div></section>

<section class="band" id="services"><div class="wrap">
  <h2>What I do, and what it costs</h2>
  <div class="svc">
    <a href="/website-design/"><h3 class="big">Website design</h3><p>A fast site that works on phones, with your prices, map and WhatsApp button.</p><p class="cost">from<b>₹8,000</b>one time</p></a>
    <a href="/video-editing/"><h3 class="big">Reel and video editing</h3><p>Send your clip. Get it back in 48 hours with captions, music, graphics and a cover.</p><p class="cost">from<b>₹1,100</b>a reel</p></a>
    <a href="/social-media-marketing/"><h3 class="big">Social media and ads</h3><p>Reels, posting, Google profile and Meta ads, handled every month.</p><p class="cost">from<b>₹15,000</b>a month</p></a>
  </div>
  <p class="also">I also make AI ad videos, set up Google Business Profiles, and build WhatsApp follow-up systems so no enquiry is forgotten.</p>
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
  <h2>Open one and use it like a customer</h2><p class="sub">Add to cart, check a fee, book a slot. I designed these to show what is possible, so the businesses in them are fictional.</p>
  {sites([s[0] for s in SITES])}
  <a class="btn line" href="/samples/">See all 13 samples</a>
</div></section>

<section class="band dark" id="videos"><div class="wrap"><h2>Now watch the video work</h2><p class="sub">Best with the sound on.</p>{VIDS}</div></section>

<section class="band olive me" id="about"><div class="wrap">
  <img class="pic" src="/assets/img/devansh.jpg" alt="Devansh, founder of Your Growth Partner" loading="lazy">
  <div><h2>You talk to me, and I do the work</h2><p class="sub">I'm Devansh. I work from Sikar, Rajasthan, with businesses across India. The person who answers your message is the person who builds your website and edits your video.</p>
    <div class="social"><a href="{IG}" target="_blank" rel="me noopener"><img src="/assets/logos/instagram.svg" alt="">Instagram</a><a href="{YT}" target="_blank" rel="me noopener"><img src="/assets/logos/youtube.svg" alt="">YouTube</a><a href="{FB}" target="_blank" rel="me noopener"><img src="/assets/logos/facebook.svg" alt="">Facebook</a></div></div>
</div></section>
{q}
{enquiry('Not sure yet')}'''
page('/', 'Devansh | Website Design, Video Editing & Social Media Agency', 'Website design from ₹8,000, reel editing from ₹1,100 and monthly social media marketing for businesses across India. Try 13 sample websites, then message Devansh on WhatsApp.', home, '/',
     [{'@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': 'Devansh | Your Growth Partner', 'publisher': {'@id': SITE + '/#business'}}, qs])

def top(crumb, h1, text, msg, visual):
    return f'<section class="top olive"><div class="wrap"><div><h1>{h1}</h1><p class="sub">{text}</p>{btn("Ask on WhatsApp", msg)}</div><div class="pair">{visual}</div></div></section>'

# ---------- website design ----------
q, qs = faq([
  ('How much does a website cost?', 'A one-page landing website is ₹8,000 to ₹12,000. A 4 to 6 page business website with an admin panel is ₹15,000 to ₹25,000. A complete system you can edit yourself is ₹30,000 to ₹35,000.'),
  ('Are there yearly charges?', 'You pay for your own domain every year. Websites with an admin panel also have yearly maintenance of ₹4,000 to ₹5,000.'),
  ('Can I change prices and photos myself?', 'Yes, with the Complete System. With the other two, you send me the change and I make it for a small charge.'),
  ('What do you need from me to start?', 'Your logo, 8 to 15 photos, your services and prices, address and timings, WhatsApp number and social links.'),
  ('Can I get changes after delivery?', 'One round of corrections is included. Send them all together and they are done the same day. Later changes are charged separately.'),
  ('Do you give refunds?', 'No, there is no refund on website work. That is why we agree on the plan and content before I start.')])
body = top('Website design', 'Website design for businesses that want enquiries', 'Your customers open your site on a phone, see your prices and photos, and message you on WhatsApp. Landing pages are live in 5 to 7 days.', 'I want a website for my business.', thumb('coaching', 'Coaching institute sample website', False) + thumb('electronics', 'Showroom sample website', False)) + f'''
<section class="band" id="prices"><div class="wrap"><h2>Three sizes of website</h2><p class="sub">One-time prices. The domain is bought in your name.</p>
{plans([('Landing page', '₹8,000–12,000', 'Live in 5 to 7 days', ['One page with your services and products', 'Reviews and photo gallery', 'WhatsApp button and Google Map', 'Links to your social accounts'], ['admin panel, extra pages']),
 ('Business website', '₹15,000–25,000', 'Live in 10 to 14 days', ['4 to 6 pages', 'Enquiry form', 'Admin panel with visitors, where they came from, and enquiries', 'Basic SEO'], ['editing it yourself, online payments']),
 ('Complete system', '₹30,000–35,000', 'Live in 3 to 4 weeks', ['Everything in the business website', 'Change products, prices, photos and offers yourself', 'Lead register with Excel export', 'Alert for every new enquiry', 'Booking or Razorpay payments', 'Hindi and English', '3 months of support'], ['full online store, payment gateway fees'])], 'websites')}
</div></section>
<section class="band gold"><div class="wrap"><h2>Try the ones I have designed</h2><p class="sub" style="color:inherit">Fictional businesses, working websites.</p>{sites(['school', 'coaching', 'general-store', 'homestay'])}<a class="btn line" href="/samples/">See all 13 samples</a></div></section>
{q}{enquiry('Website')}'''
d = 'Website design for shops, schools, coaching institutes, showrooms and offices in India. Landing pages from ₹8,000, live in 5 to 7 days, with WhatsApp and Google Map built in.'
page('/website-design/', 'Website Design from ₹8,000 | Devansh, Your Growth Partner', d, body, '/website-design/', service('Website design', d, '/website-design/', [('Landing page', 8000, 12000), ('Business website', 15000, 25000), ('Complete system', 30000, 35000)]) + [qs])

# ---------- video editing ----------
q, qs = faq([
  ('How much does it cost to edit one reel?', 'A single reel of 40 to 60 seconds is ₹1,100. Monthly packs bring that down to ₹800 to ₹940 a reel.'),
  ('How do I send my video?', 'Shoot it on your phone and share the original file through a Google Drive link. Files sent as normal WhatsApp videos lose quality.'),
  ('How fast do I get it back?', 'Within 48 hours of getting your clip.'),
  ('Do you write the script?', 'Yes, for ₹200 a reel. Shooting is not part of an editing package.'),
  ('What if I want changes?', 'One round of corrections is included. Send them all together and they are done the same day. After that, each change is charged separately. There is no refund on editing work.')])
body = top('Video editing', 'Reel and video editing in 48 hours', 'You shoot on your phone. I add the captions, music, graphics and cover, and send back a reel that is ready to post.', 'I want my reels edited.', '<img src="/assets/media/reel-what.jpg" alt="Service reel cover" width="540" height="960"><img src="/assets/media/reel-who.jpg" alt="Brand intro reel cover" width="540" height="960">') + f'''
<section class="band dark"><div class="wrap"><h2>See the edit</h2><p class="sub">Switch between before and after on the first one.</p>{VIDS}</div></section>
<section class="band" id="prices"><div class="wrap"><h2>One reel or a full month</h2><p class="sub">Every reel is 40 to 60 seconds. A single reel is ₹1,100.</p>
{plans([('Basic', '₹7,500', '8 reels a month', ['Captions and music', 'Basic motion graphics', 'Cover image', '48-hour delivery'], ['script, shooting']),
 ('Standard', '₹13,000', '15 reels a month', ['Captions and music', 'Basic motion graphics', 'Cover image', '48-hour delivery'], ['script, shooting']),
 ('Pro', '₹24,000', '30 reels a month', ['Everything in Standard', 'Advanced motion graphics', '2 AI ad videos'], ['script, shooting'])], 'video editing')}
</div></section>
{q}{enquiry('Video editing')}'''
d = 'Reel and video editing for creators and businesses in India. ₹1,100 a reel or monthly packs from ₹7,500, with captions, music, graphics and a cover, delivered in 48 hours.'
page('/video-editing/', 'Reel & Video Editing from ₹1,100 | Devansh, Your Growth Partner', d, body, '/video-editing/', service('Reel and video editing', d, '/video-editing/', [('Single reel', 1100, 1100), ('Basic, 8 reels a month', 7500, 7500), ('Standard, 15 reels a month', 13000, 13000), ('Pro, 30 reels a month', 24000, 24000)]) + [qs])

# ---------- social media ----------
q, qs = faq([
  ('What does the results guarantee mean?', 'We agree a target in writing before we start, such as a number of leads in 90 days. If it is missed, I keep working for free until it is met. You need to spend the agreed ad budget and reply to leads on time. Ad spend is not refunded.'),
  ('Is the ad budget included?', 'No. You pay Meta or Google directly, from your own ad account.'),
  ('Is there a lock-in?', 'No. It runs month to month, with 50% paid in advance.'),
  ('Who shoots the videos?', 'In Starter and Growth, you shoot and I guide you. In Full System, I shoot 3 days a month. On-site shoots are only in Rajasthan.'),
  ('Which platforms do you handle?', 'Instagram, Facebook, Google Business Profile and WhatsApp Business. Full System adds Google ads.')])
body = top('Social media marketing', 'Social media marketing that ends in a WhatsApp message', 'Reels, posting, your Google profile and ads, planned together and handled every month by one person.', 'I want help with social media and ads.', '<img src="/assets/media/reel-how.jpg" alt="Reel cover made for social media" width="540" height="960"><img src="/assets/media/reel-who.jpg" alt="Brand intro reel cover" width="540" height="960">') + f'''
<section class="band" id="prices"><div class="wrap"><h2>Monthly packages</h2><p class="sub">Ad spend is separate. You pay it directly to Meta or Google.</p>
{plans([('Starter', '₹15,000', 'a month', ['8 reels, edited, captioned and posted', 'Instagram and Facebook profile setup', 'Google Business Profile setup', 'WhatsApp Business setup', 'Monthly report'], ['landing page, ads']),
 ('Growth', '₹35,000', 'a month', ['12 reels, edited, captioned and posted', 'Everything in Starter', 'Meta ads, for budgets up to ₹30,000', 'One landing page', 'Lead form connected to WhatsApp', 'Weekly lead report'], ['full website, Google ads']),
 ('Full system', '₹55,000', 'a month', ['16 to 20 reels a month', 'Meta and Google ads', 'Full website, 4 to 6 pages', 'Lead sheet with WhatsApp follow-up', '2 AI ad videos a month', 'I shoot 3 days a month (Rajasthan)', 'Monthly report and strategy call'], [])], 'social media packages')}
</div></section>
<section class="band gold"><div class="wrap"><h2>If we miss the target, I keep working free</h2><p class="sub" style="color:inherit">We write the target down before starting. If it is not met, I continue without charging until it is. You keep the ad budget running and reply to leads on time.</p></div></section>
{q}{enquiry('Social media and ads')}'''
d = 'Social media marketing for businesses in India: reels, posting, Google Business Profile, Meta and Google ads. Monthly packages from ₹15,000 with no lock-in and a written target.'
page('/social-media-marketing/', 'Social Media Marketing from ₹15,000 a Month | Devansh', d, body, '/social-media-marketing/', service('Social media marketing', d, '/social-media-marketing/', [('Starter', 15000, 15000), ('Growth', 35000, 35000), ('Full system', 55000, 55000)]) + [qs])

page('/404.html', 'Page not found | Devansh', 'This page does not exist.', '<section class="top olive"><div class="wrap"><div><h1>This page does not exist</h1><p class="sub">The link may be old. Start from the home page or open the sample websites.</p><div class="acts"><a class="btn line" href="/">Go to home page</a><a class="btn line" href="/samples/">Open samples</a></div></div></div></section>', index=False)

urls = ['/', '/website-design/', '/video-editing/', '/social-media-marketing/', '/samples/']
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n' for u in urls) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
