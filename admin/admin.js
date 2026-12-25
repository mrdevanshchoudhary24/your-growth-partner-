import { live, demo, priceList, LoginNeeded } from './store.js';

const $ = s => document.querySelector(s), app = $('#app'), sheet = $('#sheet');
const ymd = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const day = (n = 0) => { const d = new Date(); d.setDate(d.getDate() + n); return ymd(d); };
const DEMO = new URLSearchParams(location.search).has('demo');
const store = DEMO ? demo(day) : live(document.body.dataset.url, document.body.dataset.key);
let db = null, groups = [], filter = { enquiries: 'open', jobs: 'open' }, find = '';

// h`...` escapes every value, so text typed into the website form can never run as code here
class Html { constructor(s) { this.s = s; } toString() { return this.s; } }
const raw = v => v instanceof Html ? v.s : Array.isArray(v) ? v.map(raw).join('') : v === null || v === undefined || v === false ? '' : String(v).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const h = (s, ...v) => new Html(s.reduce((a, p, i) => a + raw(v[i - 1]) + p));

const rs = n => (n < 0 ? '−' : '') + '₹' + Math.abs(n).toLocaleString('en-IN');
const sum = (rows, k = 'amount') => rows.reduce((a, r) => a + r[k], 0);
const date = s => new Date(s.length === 10 ? s + 'T00:00' : s);
const nice = s => date(s).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', ...(date(s).getFullYear() !== new Date().getFullYear() && { year: 'numeric' }) });
const gap = s => Math.round((date(ymd(date(s))) - date(day())) / 864e5);
const when = s => { const g = gap(s); return g === 0 ? 'aaj' : g === 1 ? 'kal tak' : g === -1 ? 'kal se late' : g < 0 ? `${-g} din late` : nice(s) + ' tak'; };
const ago = s => { const g = -gap(s); return g <= 0 ? 'aaj aayi' : g === 1 ? 'kal aayi' : nice(s); };
const month = s => s.slice(0, 7);
const monthName = (m, o = { month: 'long' }) => date(m + '-01').toLocaleDateString('en-IN', o);

const SOURCE = { website: 'Website form', whatsapp: 'WhatsApp', instagram: 'Instagram', reference: 'Kisi ne bheja', other: 'Aur kahin se' };
const LEAD = { new: 'Nayi', contacted: 'Baat chal rahi', client: 'Customer ban gaye', closed: 'Band' };
const JOB = { todo: 'Shuru karna hai', doing: 'Chal raha hai', review: 'Customer dekh rahe hain', done: 'Poora hua', cancelled: 'Cancel' };
const KIND = { website: 'Website', video: 'Video editing', growth: 'Social media aur ads', other: 'Kuch aur' };
const METHOD = { upi: 'UPI', cash: 'Cash', bank: 'Bank transfer', other: 'Aur tarah' };
const SPENT = { tools: 'Tools aur software', ads: 'Apne ads', travel: 'Travel', freelancer: 'Freelancer', other: 'Kuch aur' };
const SERVICE = Object.fromEntries(['Website', 'Video editing', 'Social media and ads', 'Not sure yet'].map(s => [s, s]));

const customer = id => db.customers.find(c => c.id === id);
const of = (t, id) => db[t].filter(r => r.customer_id === id);
const billed = id => sum(of('jobs', id).filter(j => j.status !== 'cancelled'));
const due = id => billed(id) - sum(of('payments', id));
const isOpen = j => j.status !== 'done' && j.status !== 'cancelled';

// A website has five fixed steps; other work is counted in pieces, such as reels
const STEPS = ['details aur photos lena', 'design', 'pages banana', 'customer se check karwana', 'live karna'];
const next = j => j.kind === 'website' && j.total === 5 && j.done < 5 ? `, ab ${STEPS[j.done]}` : '';
const bar = j => h`<div class="bar"><progress max="${j.total}" value="${j.done}" aria-label="${j.title}"></progress><span>${j.done} / ${j.total} ho gaya${next(j)}</span></div>`;
const step = j => !isOpen(j) ? '' : j.done < j.total ? h`<button class="btn line" data-do="step" data-id="${j.id}">+1 ho gaya</button>` : h`<button class="btn main-btn" data-do="finish" data-id="${j.id}">Kaam poora</button>`;

const waNumber = p => { const d = (p || '').replace(/\D/g, '').replace(/^0+/, ''); return d.length === 10 ? '91' + d : d; };
const chat = (r, text, label = 'WhatsApp') => r.phone
  ? h`<a class="btn wa" target="_blank" rel="noopener" href="https://wa.me/${waNumber(r.phone)}?text=${encodeURIComponent(text)}">${label}</a>`
  : r.instagram ? h`<a class="btn ig" target="_blank" rel="noopener" href="https://ig.me/m/${encodeURIComponent(r.instagram.replace(/^@/, ''))}">Instagram</a>` : '';
const hello = e => `Namaste ${e.name}, main Devansh, Your Growth Partner se. Aapki enquiry mili${e.service && e.service !== 'Not sure yet' ? ` (${e.service})` : ''}. Kya abhi 5 minute baat kar sakte hain?`;
const hi = c => `Namaste ${c.name}, `;
const remind = c => `Namaste ${c.name}, aapke kaam ka ${rs(due(c.id))} payment baaki hai. Jab ho sake bhej dijiye. Dhanyavaad, Devansh`;

/* ---------- screens ---------- */
const tag = (map, v) => h`<span class="tag t-${v}">${map[v]}</span>`;
const row = (o) => h`<li class="row"><button class="main" data-do="${o.do}" data-id="${o.id}"><b>${o.name}</b><span>${o.line}</span>${o.more}</button>${o.side ? h`<div class="side">${o.side}</div>` : ''}${o.act ? h`<div class="act">${o.act}</div>` : ''}</li>`;
const list = (rows, empty) => rows.length ? h`<ul class="list">${rows}</ul>` : h`<p class="empty">${empty}</p>`;
const add = (what, label) => h`<button class="btn main-btn" data-do="new-${what}">${label}</button>`;
const head = (title, ...acts) => h`<header class="head"><h1>${title}</h1><div class="acts">${acts}</div></header>`;
const chips = (key, opts) => h`<div class="chips" role="group">${Object.entries(opts).map(([k, v]) => h`<button data-do="filter" data-key="${key}" data-id="${k}" aria-pressed="${filter[key] === k}">${v}</button>`)}</div>`;

function money(m) {
  const got = sum(db.payments.filter(p => month(p.paid_on) === m)), spent = sum(db.expenses.filter(e => month(e.spent_on) === m));
  return { m, got, spent, left: got - spent };
}
const pending = () => db.customers.filter(c => due(c.id) > 0).sort((a, b) => due(b.id) - due(a.id));

function today() {
  const fresh = db.enquiries.filter(e => e.status === 'new');
  const follow = db.enquiries.filter(e => e.status === 'contacted' && e.follow_up_on && gap(e.follow_up_on) <= 0);
  const work = db.jobs.filter(j => isOpen(j) && j.due_on && gap(j.due_on) <= 2).sort((a, b) => a.due_on < b.due_on ? -1 : 1);
  // Remind about money only once the work is delivered; an advance balance on running work is not late
  const late = pending().filter(c => !of('jobs', c.id).some(isOpen));
  const n = fresh.length + follow.length + work.length + late.length, x = money(month(day()));
  const group = (t, rows) => rows.length ? h`<h2>${t}</h2><ul class="list">${rows}</ul>` : '';
  return h`${head(n ? `Aaj ${n} kaam` : 'Aaj sab nipat gaya', add('enquiry', 'Enquiry jodo'))}
  <div class="two"><section>
    ${n ? '' : h`<p class="empty">Nayi enquiry, follow-up, delivery aur baaki payment yahan apne aap dikhenge.</p>`}
    ${group('Nayi enquiry', fresh.map(e => row({ do: 'enquiry', id: e.id, name: e.name, line: `${e.service}, ${ago(e.created_at)}`, act: chat(e, hello(e)) })))}
    ${group('Follow-up karna hai', follow.map(e => row({ do: 'enquiry', id: e.id, name: e.name, line: e.notes || e.service, act: chat(e, hi(e)) })))}
    ${group('Delivery paas hai', work.map(j => row({ do: 'job', id: j.id, name: j.title, line: customer(j.customer_id).name, more: bar(j), side: h`<span class="${gap(j.due_on) < 0 ? 'late' : ''}">${when(j.due_on)}</span>`, act: chat(customer(j.customer_id), hi(customer(j.customer_id))) })))}
    ${group('Payment maangna hai', late.map(c => row({ do: 'open', id: c.id, name: c.name, line: 'Kaam poora ho chuka hai', side: rs(due(c.id)), act: chat(c, remind(c), 'Yaad dilao') })))}
  </section>
  <aside class="book"><h2>${monthName(x.m)} ka hisaab</h2>
    <dl><div><dt>Aaya</dt><dd>${rs(x.got)}</dd></div><div><dt>Kharcha</dt><dd>${rs(x.spent)}</dd></div><div class="total"><dt>Bacha</dt><dd>${rs(x.left)}</dd></div></dl>
    <p>Customers se <b>${rs(sum(pending().map(c => ({ amount: due(c.id) }))))}</b> aana baaki hai.</p>
    <button class="btn line" data-do="new-payment">Payment likho</button></aside></div>`;
}

function enquiries() {
  const f = filter.enquiries, rows = db.enquiries.filter(e => f === 'all' || (f === 'open' ? e.status === 'new' || e.status === 'contacted' : e.status === f));
  return h`${head('Enquiries', add('enquiry', 'Enquiry jodo'))}
  ${chips('enquiries', { open: 'Khuli', client: 'Customer ban gaye', closed: 'Band', all: 'Sab' })}
  ${list(rows.map(e => row({ do: 'enquiry', id: e.id, name: e.name, line: `${e.service}, ${SOURCE[e.source]}, ${nice(e.created_at)}`, side: tag(LEAD, e.status), act: chat(e, e.status === 'new' ? hello(e) : hi(e)) })),
    f === 'open' ? 'Koi khuli enquiry nahi hai. Website ka form bharte hi yahan dikhegi. WhatsApp ya Instagram se aaye logon ko "Enquiry jodo" se likh lo.' : 'Yahan abhi koi enquiry nahi hai.')}`;
}

function customers() {
  return h`${head('Customers', add('customer', 'Customer jodo'))}
  ${db.customers.length > 5 ? h`<input class="find" type="search" placeholder="Naam, business ya number se dhoondho" aria-label="Customer dhoondho" value="${find}">` : ''}
  <div id="found">${found()}</div>`;
}
const found = () => {
  const q = find.trim().toLowerCase(), rows = db.customers.filter(c => !q || [c.name, c.business, c.phone, c.instagram, c.city].join(' ').toLowerCase().includes(q));
  return list(rows.map(c => row({ do: 'open', id: c.id, name: c.name, line: [c.business, c.city].filter(Boolean).join(', ') || SOURCE[c.source], more: of('jobs', c.id).filter(isOpen).map(j => h`<div class="mini"><span>${j.title}</span>${bar(j)}${late(j)}</div>`), side: due(c.id) > 0 ? h`<span>${rs(due(c.id))} baaki</span>` : billed(c.id) ? 'Hisaab saaf' : '', act: chat(c, hi(c)) })),
    q ? 'Is naam ya number ka koi customer nahi mila.' : 'Abhi koi customer nahi hai. Enquiry kholkar "Customer banao" dabao, ya yahan seedha jodo.');
};

function person(id) {
  const c = customer(id);
  if (!c) return h`${head('Customer nahi mila')}<p class="empty"><a href="#customers">Saare customers dekho</a></p>`;
  const paid = sum(of('payments', id)), left = due(id);
  return h`<a class="back" href="#customers">Saare customers</a>
  ${head(c.name, h`<button class="btn line" data-do="edit-customer" data-id="${id}">Details badlo</button>`, chat(c, hi(c)))}
  <div class="two"><section>
    <h2>Kaam</h2>${list(of('jobs', id).map(jobRow), 'Is customer ka koi kaam nahi likha.')}
    <button class="btn line" data-do="new-job" data-customer="${id}">Kaam jodo</button>
    <h2>Payment</h2>${list(of('payments', id).map(payRow), 'Abhi koi payment nahi aaya.')}
    <button class="btn line" data-do="new-payment" data-customer="${id}">Payment likho</button>
  </section>
  <aside class="book"><h2>Hisaab</h2>
    <dl><div><dt>Kul kaam</dt><dd>${rs(billed(id))}</dd></div><div><dt>Mila</dt><dd>${rs(paid)}</dd></div><div class="total"><dt>${left < 0 ? 'Zyada mila' : 'Baaki'}</dt><dd>${rs(Math.abs(left))}</dd></div></dl>
    ${left > 0 ? chat(c, remind(c), 'Payment yaad dilao') : ''}
    <h2>Details</h2><dl class="info">${[['Business', c.business], ['WhatsApp', c.phone], ['Instagram', c.instagram], ['Shehar', c.city], ['Kahan se aaye', SOURCE[c.source]], ['Note', c.notes]].map(([k, v]) => v && h`<div><dt>${k}</dt><dd>${v}</dd></div>`)}</dl></aside></div>`;
}
const late = j => isOpen(j) && j.due_on ? h`<span class="${gap(j.due_on) < 0 ? 'late' : ''}">${when(j.due_on)}</span>` : '';
const jobRow = j => row({ do: 'job', id: j.id, name: j.title, line: `${rs(j.amount)}${j.due_on ? ', deadline ' + nice(j.due_on) : ''}`, more: j.status !== 'cancelled' && bar(j), side: h`${tag(JOB, j.status)}${late(j)}`, act: step(j) });
const payRow = p => row({ do: 'payment', id: p.id, name: rs(p.amount), line: [nice(p.paid_on), METHOD[p.method], p.note].filter(Boolean).join(', ') });

function jobs() {
  const f = filter.jobs, rows = db.jobs.filter(j => f === 'all' || (f === 'open') === isOpen(j)).sort((a, b) => isOpen(a) && isOpen(b) ? (a.due_on || '9') < (b.due_on || '9') ? -1 : 1 : b.id - a.id);
  return h`${head('Kaam', add('job', 'Kaam jodo'))}
  ${chips('jobs', { open: 'Chal raha hai', done: 'Poora ya cancel', all: 'Sab' })}
  ${list(rows.map(j => row({ do: 'job', id: j.id, name: j.title, line: `${customer(j.customer_id).name}, ${rs(j.amount)}`, more: j.status !== 'cancelled' && bar(j), side: h`${tag(JOB, j.status)}${late(j)}`, act: step(j) })), 'Yahan abhi koi kaam nahi hai. Customer ka naya kaam "Kaam jodo" se likho.')}`;
}

function cash() {
  const now = new Date(), months = [...Array(6)].map((_, i) => money(month(ymd(new Date(now.getFullYear(), now.getMonth() - 5 + i, 1)))));
  const x = months[5], owed = pending();
  const entries = [...db.payments.map(p => ({ ...p, on: p.paid_on, t: 'payment' })), ...db.expenses.map(e => ({ ...e, on: e.spent_on, t: 'expense' }))].sort((a, b) => a.on === b.on ? b.id - a.id : a.on < b.on ? 1 : -1);
  return h`${head('Paisa', h`<button class="btn line" data-do="new-expense">Kharcha likho</button>`, add('payment', 'Payment likho'))}
  <div class="two"><section>
    <h2>Har mahine kitna aaya</h2>${chart(months)}
    <table><thead><tr><th>Mahina</th><th>Aaya</th><th>Kharcha</th><th>Bacha</th></tr></thead><tbody>${[...months].reverse().map(r => h`<tr><td>${monthName(r.m, { month: 'short', year: 'numeric' })}</td><td>${rs(r.got)}</td><td>${rs(r.spent)}</td><td>${rs(r.left)}</td></tr>`)}</tbody></table>
  </section>
  <aside class="book"><h2>${monthName(x.m)}</h2>
    <dl><div><dt>Aaya</dt><dd>${rs(x.got)}</dd></div><div><dt>Kharcha</dt><dd>${rs(x.spent)}</dd></div><div class="total"><dt>Bacha</dt><dd>${rs(x.left)}</dd></div></dl>
    <h2>Kisse lena hai</h2>${owed.length ? h`<ul class="owed">${owed.map(c => h`<li><a href="#customers/${c.id}">${c.name}</a><b>${rs(due(c.id))}</b></li>`)}</ul>` : h`<p>Kisi ka payment baaki nahi hai.</p>`}</aside></div>
  <h2>Saari entries</h2>
  ${list(entries.slice(0, 100).map(e => row({ do: e.t, id: e.id, name: e.t === 'payment' ? customer(e.customer_id).name : e.title, line: `${nice(e.on)}, ${e.t === 'payment' ? METHOD[e.method] : SPENT[e.category]}`, side: h`<span class="${e.t === 'payment' ? 'plus' : ''}">${e.t === 'payment' ? '+' : '−'}${rs(e.amount)}</span>` })), 'Payment ya kharcha likhte hi yahan dikhega.')}
  ${entries.length > 100 ? h`<p class="empty">Yahan nayi 100 entries hain. Purani sab download wali file mein milengi.</p>` : ''}
  ${entries.length ? h`<button class="btn line" data-do="download">Excel ke liye download karo</button>` : ''}`;
}

function prices() {
  const input = p => h`<input name="${p.key}" type="number" inputmode="numeric" min="1" max="10000000" step="1" required value="${db.prices[p.key]}" aria-label="${p.key.endsWith('_max') ? 'Zyada se zyada' : p.label}">`;
  return h`${head('Prices', h`<a class="btn line" href="/" target="_blank" rel="noopener">Website dekho</a>`)}
  <p class="hint">Yahan se website par dikhne wale rate badlo. Website ka baaki sab waise hi rahega.</p>
  <form class="prices">${groups.map(g => h`<h2>${g.group}</h2><ul class="list">${g.prices.filter(p => !p.key.endsWith('_max')).map(p => { const top = g.prices.find(q => p.key.endsWith('_min') && q.key === p.key.replace('_min', '_max')); return h`<li class="price"><b>${p.label}</b><span class="amt">₹${input(p)}${top ? h`<i>se</i>₹${input(top)}` : ''}</span></li>`; })}</ul>`)}
  <p class="err" role="alert"></p><footer><button class="btn main-btn" disabled>Website par badlo</button></footer></form>`;
}
async function savePrices(f) {
  const d = Object.fromEntries([...new FormData(f)].map(([k, v]) => [k, Number(v)])), rows = Object.entries(d).filter(([k, v]) => v !== db.prices[k]).map(([key, amount]) => ({ key, amount }));
  const btn = f.querySelector('footer .btn'), err = f.querySelector('.err'), bad = groups.flatMap(g => g.prices).find(p => p.key.endsWith('_min') && d[p.key] >= d[p.key.replace('_min', '_max')]);
  if (bad) { err.textContent = `${bad.label}: doosra price pehle se zyada hona chahiye.`; return; }
  err.textContent = ''; btn.disabled = true; btn.textContent = 'Save ho raha hai…';
  try { if (rows.length) await store.setPrices(rows); Object.assign(db.prices, d); draw(); toast(DEMO ? 'Namune mein badal gaya' : 'Save ho gaya. Website par 1 minute mein dikhega.'); }
  catch (e) { if (e instanceof LoginNeeded) return login('Dobara login karo.'); err.textContent = e instanceof TypeError ? 'Internet nahi chal raha. Price nahi badle.' : e.message; btn.disabled = false; btn.textContent = 'Website par badlo'; }
}

function chart(ms) {
  const W = 620, H = 210, L = 46, B = 26, T = 22, max = Math.max(...ms.map(m => m.got));
  if (!max) return h`<p class="empty">Pehla payment likhte hi yahan graph banega.</p>`;
  const unit = 10 ** Math.floor(Math.log10(max / 2)), step = [1, 2, 2.5, 5, 10].map(k => k * unit).find(k => k * 3 >= max) || unit * 10, top = step * Math.ceil(max / step);
  const y = v => T + (H - T - B) * (1 - v / top), slot = (W - L) / ms.length, short = v => v >= 1000 ? `${+(v / 1000).toFixed(1)}K` : v;
  const best = ms.findIndex(m => m.got === max);
  return h`<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Pichhle 6 mahine mein aaya paisa. Numbers neeche table mein hain.">
  ${[...Array(Math.round(top / step) + 1)].map((_, i) => h`<line x1="${L}" x2="${W}" y1="${y(i * step)}" y2="${y(i * step)}"/><text x="${L - 8}" y="${y(i * step) + 4}" text-anchor="end">${short(i * step)}</text>`)}
  ${ms.map((m, i) => { const cx = L + slot * (i + .5), t = y(m.got), b = y(0), r = Math.min(4, b - t); return h`<g class="col"><title>${monthName(m.m)}: aaya ${rs(m.got)}, kharcha ${rs(m.spent)}</title><rect class="hit" x="${cx - slot / 2}" y="0" width="${slot}" height="${H}"/>${m.got ? h`<path d="M${cx - 12} ${b}V${t + r}q0 ${-r} ${r} ${-r}h${24 - 2 * r}q${r} 0 ${r} ${r}V${b}z"/>` : ''}<text class="v${i === 5 || i === best ? ' on' : ''}" x="${cx}" y="${t - 7}" text-anchor="middle">${rs(m.got)}</text><text x="${cx}" y="${H - 7}" text-anchor="middle">${monthName(m.m, { month: 'short' })}</text></g>`; })}</svg>`;
}

const LINKS = [
  ['Customers se baat', [['WhatsApp Web', 'https://web.whatsapp.com/', 'Laptop par chat'], ['Instagram messages', 'https://www.instagram.com/direct/inbox/', 'DM ke jawab'], ['Meta Business Suite', 'https://business.facebook.com/', 'Facebook aur Instagram ek jagah']]],
  ['Post aur ads', [['Metricool', 'https://app.metricool.com/', 'Post schedule aur reports'], ['Meta Ads Manager', 'https://adsmanager.facebook.com/', 'Facebook aur Instagram ads'], ['Google Ads', 'https://ads.google.com/', 'Google par ads'], ['YouTube Studio', 'https://studio.youtube.com/', 'Channel aur videos'], ['Canva', 'https://www.canva.com/', 'Post aur poster design']]],
  ['Google par dikhna', [['Google Business Profile', 'https://business.google.com/', 'Maps aur reviews'], ['Search Console', 'https://search.google.com/search-console', 'Google search mein website']]],
  ['Website', [['Meri website', 'https://devanshyourgrowthpartner.online/', 'Live site'], ['Sample websites', 'https://devanshyourgrowthpartner.online/samples/', 'Customer ko dikhane ke liye'], ['GitHub', 'https://github.com/mrdevanshchoudhary24', 'Website ka code'], ['Cloudflare', 'https://dash.cloudflare.com/', 'Hosting aur domain'], ['Supabase', 'https://supabase.com/dashboard/project/sltivjncmxynrqdgkpfm', 'Database']]]];
const RATES = p => [ // p: key => price as text
  ['Website', `Website ke rates:\n\nLanding page: ${p('landing_min')} se ${p('landing_max')} (5 se 7 din)\nBusiness website, 4 se 6 pages aur admin panel: ${p('business_min')} se ${p('business_max')} (10 se 14 din)\nComplete system: ${p('system_min')} se ${p('system_max')} (3 se 4 hafte)\n\nSample websites yahan chala kar dekhiye: https://devanshyourgrowthpartner.online/samples/`],
  ['Video editing', `Video editing ke rates:\n\n1 reel (30 se 60 sec): ${p('reel')}\n8 reels har mahine: ${p('video_basic')}\n15 reels har mahine: ${p('video_standard')}\n30 reels har mahine: ${p('video_pro')}\n\nCaptions, music aur cover image shamil hain. Delivery 48 ghante mein.`],
  ['Social media aur ads', `Business growth ke monthly packages:\n\nStarter: ${p('starter')} (8 reels, profile setup, monthly report)\nGrowth: ${p('growth')} (12 reels, landing page, Meta ads)\nFull System: ${p('full')} (16 se 20 reels, poori website, Meta aur Google ads)\n\n50% advance, koi lock-in nahi. Ads ka budget alag hota hai.`]];
const tools = () => h`${head('Tools')}
  <h2>Rate list bhejo</h2><p class="hint">WhatsApp khulega, wahan customer chuno. Message pehle se likha hoga.</p>
  <ul class="rates">${RATES(k => rs(db.prices[k])).map(([n, t]) => h`<li><h3>${n}</h3><p>${t}</p><a class="btn wa" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent(t)}">WhatsApp par bhejo</a></li>`)}</ul>
  ${LINKS.map(([t, ls]) => h`<h2>${t}</h2><ul class="links">${ls.map(([n, u, d]) => h`<li><a href="${u}" target="_blank" rel="noopener"><b>${n}</b><span>${d}</span></a></li>`)}</ul>`)}
  ${DEMO ? '' : h`<button class="btn line out" data-do="logout">Logout karo</button>`}`;

/* ---------- frame ---------- */
const TABS = [['aaj', 'Aaj', today, 'M4 6h16M4 12h16M4 18h10'], ['enquiries', 'Enquiries', enquiries, 'M4 5h16v11H9l-5 4z'], ['customers', 'Customers', customers, 'M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-4 3.500-6 8-6s8 2 8 6'], ['kaam', 'Kaam', jobs, 'M4 8h16v12H4zM9 8V4h6v4'], ['paisa', 'Paisa', cash, 'M7 4h10M7 9h10M7 4c8 0 8 9 0 9l7 7'], ['prices', 'Prices', prices, 'M4 4h8l8 8-8 8-8-8zM8.500 8.500h.01'], ['tools', 'Tools', tools, 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z']];
function draw() {
  if (!db) return;
  const [name, id] = location.hash.slice(1).split('/'), tab = TABS.find(t => t[0] === name) || TABS[0], fresh = db.enquiries.filter(e => e.status === 'new').length;
  app.innerHTML = h`<nav class="nav"><a class="brand" href="#aaj"><img src="/assets/img/logo-512.png" alt="" width="40" height="40"><b>Devansh</b></a>
    ${TABS.map(([k, t, , d]) => h`<a class="tab ${k}" href="#${k}" ${tab[0] === k ? h`aria-current="page"` : ''}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg><span>${t}</span>${k === 'enquiries' && fresh ? h`<i aria-label="${fresh} nayi">${fresh}</i>` : ''}</a>`)}</nav>
  <main>${DEMO ? h`<p class="demo">Yeh namuna hai. Naam aur paise banaye hue hain, aur yahan kiya badlav save nahi hota.</p>` : ''}${name === 'customers' && id ? person(+id) : tab[2]()}</main>`;
}
let toastTimer;
const toast = (t, bad) => { const el = $('#toast'); el.textContent = t; el.className = 'on' + (bad ? ' bad' : ''); clearTimeout(toastTimer); toastTimer = setTimeout(() => { el.className = ''; }, bad ? 7000 : 3000); };

function login(msg = '') {
  db = null; if (sheet.open) sheet.close();
  app.innerHTML = h`<form class="login"><img src="/assets/img/logo-512.png" alt="" width="84" height="84"><h1>Admin</h1>
  <label>Email<input name="email" type="email" required autocomplete="username"></label>
  <label>Password<input name="password" type="password" required autocomplete="current-password"></label>
  <button class="btn main-btn">Login karo</button><p class="err" role="alert">${msg}</p></form>`;
}
async function load() {
  try { [db, groups] = await Promise.all([store.load(), groups.length ? groups : priceList()]); draw(); }
  catch (e) { console.error(e); if (e instanceof LoginNeeded) login(e.message); else if (db) toast('Naya data nahi aaya. Internet dekho.', true); else { app.innerHTML = h`<div class="login"><h1>Data nahi khula</h1><p>Internet check karo aur dobara koshish karo.</p><button class="btn main-btn" data-do="reload">Dobara kholo</button></div>`; } }
}

/* ---------- forms ---------- */
const pick = () => Object.fromEntries(db.customers.map(c => [c.id, c.name + (c.business ? ` (${c.business})` : '')]));
const PHONE = { type: 'tel', pattern: '[0-9+ \\(\\)\\-]{10,18}', title: '10 ank ka number likho' }, RUPEES = { type: 'number', min: 1, max: 100000000, step: 1, inputmode: 'numeric', required: true };
const FORMS = {
  enquiry: { t: 'enquiries', add: 'Nayi enquiry', edit: 'Enquiry', fields: () => [['name', 'Naam', { required: true, minlength: 2, maxlength: 80 }], ['phone', 'WhatsApp number', PHONE], ['instagram', 'Instagram username', { maxlength: 60 }], ['service', 'Kya chahiye', SERVICE], ['source', 'Kahan se aaye', SOURCE], ['message', 'Unka message', { area: true, maxlength: 1000 }], ['status', 'Abhi kya haal hai', LEAD], ['follow_up_on', 'Agli baat kab karni hai', { type: 'date' }], ['notes', 'Mera note', { area: true, maxlength: 2000 }]], fresh: () => ({ source: 'whatsapp', status: 'contacted', service: 'Not sure yet' }) },
  customer: { t: 'customers', add: 'Naya customer', edit: 'Customer ki details', fields: () => [['name', 'Naam', { required: true, minlength: 2, maxlength: 80 }], ['business', 'Business', { maxlength: 120 }], ['phone', 'WhatsApp number', PHONE], ['instagram', 'Instagram username', { maxlength: 60 }], ['city', 'Shehar', { maxlength: 60 }], ['source', 'Kahan se aaye', SOURCE], ['notes', 'Note', { area: true, maxlength: 2000 }]], fresh: () => ({ source: 'whatsapp' }) },
  job: { t: 'jobs', add: 'Naya kaam', edit: 'Kaam', fields: isNew => [['customer_id', 'Customer', pick], ['title', 'Kya kaam hai', { required: true, minlength: 2, maxlength: 120, placeholder: 'Jaise: 8 reels, January' }], ['kind', 'Service', KIND], ['amount', 'Kitne mein tay hua (₹)', { ...RUPEES, min: 0 }], ...(isNew ? [['advance', 'Advance mila (₹)', { ...RUPEES, required: false }]] : []), ['due_on', 'Deadline', { type: 'date' }], ['total', 'Kaam ke kitne hisse hain', { type: 'number', min: 1, max: 500, step: 1, inputmode: 'numeric', required: true, hint: 'Website ke 5 step, 8 reels ke 8' }], ['done', 'Kitne ho gaye', { type: 'number', min: 0, max: 500, step: 1, inputmode: 'numeric', required: true }], ['status', 'Abhi kya haal hai', JOB], ['notes', 'Note', { area: true, maxlength: 2000 }]], fresh: () => ({ kind: 'website', status: 'todo', total: 5, done: 0 }) },
  payment: { t: 'payments', add: 'Payment aaya', edit: 'Payment', fields: () => [['customer_id', 'Kisne diya', pick], ['amount', 'Kitna (₹)', RUPEES], ['paid_on', 'Kab', { type: 'date', required: true }], ['method', 'Kaise', METHOD], ['note', 'Note', { maxlength: 300 }]], fresh: () => ({ paid_on: day(), method: 'upi' }) },
  expense: { t: 'expenses', add: 'Kharcha hua', edit: 'Kharcha', fields: () => [['title', 'Kis cheez par', { required: true, minlength: 2, maxlength: 120 }], ['amount', 'Kitna (₹)', RUPEES], ['spent_on', 'Kab', { type: 'date', required: true }], ['category', 'Kis tarah ka', SPENT]], fresh: () => ({ spent_on: day(), category: 'tools' }) },
};
let open = null;
function form(kind, rec, preset = {}, after) {
  if ((kind === 'job' || kind === 'payment') && !db.customers.length) { toast('Pehle ek customer jodo.', true); return form('customer'); }
  const F = FORMS[kind], v = rec || { ...F.fresh(), ...preset };
  open = { kind, rec, after };
  const field = ([n, label, o]) => {
    const opts = typeof o === 'function' ? o() : typeof Object.values(o)[0] === 'string' && !o.type && !o.placeholder ? o : null, val = v[n] ?? '';
    const attrs = opts || o.area ? '' : new Html(Object.entries(o).filter(([k]) => k !== 'hint').map(([k, x]) => x === true ? ` ${k}` : x === false ? '' : ` ${k}="${raw(x)}"`).join(''));
    return h`<label class="f-${n}">${label}${opts ? h`<select name="${n}">${Object.entries(opts).map(([k, t]) => h`<option value="${k}" ${String(val) === k ? h`selected` : ''}>${t}</option>`)}</select>` : o.area ? h`<textarea name="${n}" maxlength="${o.maxlength}">${val}</textarea>` : h`<input name="${n}" value="${val}"${attrs}>`}${!opts && o.hint ? h`<small>${o.hint}</small>` : ''}</label>`;
  };
  const more = !rec ? '' : kind === 'enquiry' ? h`<div class="quick">${chat(rec, rec.status === 'new' ? hello(rec) : hi(rec), 'Message karo')}${rec.status === 'new' ? h`<button type="button" class="btn line" data-do="talked" data-id="${rec.id}">Baat ho gayi</button>` : ''}${rec.phone ? h`<a class="btn line" href="tel:+${waNumber(rec.phone)}">Call karo</a>` : ''}${rec.customer_id ? h`<button type="button" class="btn line" data-do="open" data-id="${rec.customer_id}">Customer dekho</button>` : h`<button type="button" class="btn line" data-do="convert" data-id="${rec.id}">Customer banao</button>`}</div>`
    : kind === 'job' ? h`<div class="quick"><button type="button" class="btn line" data-do="open" data-id="${rec.customer_id}">Customer dekho</button><button type="button" class="btn line" data-do="repeat" data-id="${rec.id}">Agle mahine bhi jodo</button></div>` : '';
  sheet.innerHTML = h`<form method="dialog"><header><h2>${rec ? F.edit : F.add}</h2><button type="button" class="x" data-do="close" aria-label="Band karo">✕</button></header>
  ${more}<div class="fields">${F.fields(!rec).map(field)}</div><p class="err" role="alert"></p>
  <footer><button class="btn main-btn">Save karo</button>${rec ? h`<button type="button" class="btn del" data-do="delete">Hatao</button>` : ''}</footer></form>`;
  if (!sheet.open) sheet.showModal();
  sheet.scrollTop = 0;
}
const put = (t, rec) => { const i = db[t].findIndex(r => r.id === rec.id); i < 0 ? db[t].unshift(rec) : db[t].splice(i, 1, rec); };

async function save(f) {
  const { kind, rec, after } = open, F = FORMS[kind], d = Object.fromEntries(new FormData(f)), advance = +d.advance || 0, btn = f.querySelector('.main-btn'), err = f.querySelector('.err');
  delete d.advance;
  for (const k in d) { d[k] = d[k].trim() || null; if (d[k] !== null && ['amount', 'customer_id', 'total', 'done'].includes(k)) d[k] = Number(d[k]); }
  if (d.instagram) d.instagram = d.instagram.replace(/^@/, '');
  if (kind === 'enquiry' && !d.phone && !d.instagram) { err.textContent = 'WhatsApp number ya Instagram username mein se ek likho, taaki contact ho sake.'; return; }
  if (kind === 'job' && d.done > d.total) { err.textContent = 'Kitne ho gaye, yeh kul hisson se zyada nahi ho sakta.'; return; }
  btn.disabled = true; btn.textContent = 'Save ho raha hai…'; err.textContent = '';
  try {
    const saved = rec ? await store.edit(F.t, rec.id, d) : await store.add(F.t, d);
    put(F.t, saved); open.rec = saved; // a retry after a half-finished save edits this entry instead of adding it twice
    if (advance && !rec) put('payments', await store.add('payments', { customer_id: saved.customer_id, amount: advance, paid_on: day(), method: 'upi', note: 'Advance' }));
    if (after) await after(saved); else if (kind === 'customer' && !rec) location.hash = `customers/${saved.id}`;
    sheet.close(); draw(); toast('Save ho gaya');
  } catch (e) {
    draw();
    if (e instanceof LoginNeeded) return login('Login ka time khatam ho gaya. Dobara login karo.');
    err.textContent = e instanceof TypeError ? 'Internet nahi chal raha. Save nahi hua, dobara dabao.' : e.message;
    btn.disabled = false; btn.textContent = 'Save karo';
  }
}

function download() {
  // A leading = + - @ would run as a formula in Excel
  const cell = v => { let s = String(v ?? ''); if (typeof v !== 'number' && /^[=+\-@\t]/.test(s)) s = "'" + s; return `"${s.replace(/"/g, '""')}"`; };
  const rows = [['Date', 'Type', 'Naam', 'Aaya', 'Kharcha', 'Kaise / kis tarah', 'Note'], ...db.payments.map(p => [p.paid_on, 'Payment', customer(p.customer_id).name, p.amount, '', METHOD[p.method], p.note]), ...db.expenses.map(e => [e.spent_on, 'Kharcha', e.title, '', e.amount, SPENT[e.category], ''])];
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + rows.map(r => r.map(cell).join(',')).join('\r\n')], { type: 'text/csv' })); a.download = `hisaab-${day()}.csv`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

/* ---------- actions ---------- */
async function progress(id, el, change) {
  el.disabled = true;
  try { put('jobs', await store.edit('jobs', id, change(get('jobs', id)))); draw(); toast('Save ho gaya'); }
  catch (e) { if (e instanceof LoginNeeded) return login('Dobara login karo.'); toast(e instanceof TypeError ? 'Internet nahi chal raha. Save nahi hua.' : e.message, true); el.disabled = false; }
}
const get = (t, id) => db[t].find(r => r.id === id);
const ACT = {
  filter: (id, el) => { filter[el.dataset.key] = id; draw(); },
  open: id => { sheet.close(); location.hash = `customers/${id}`; },
  enquiry: id => form('enquiry', get('enquiries', +id)), job: id => form('job', get('jobs', +id)), payment: id => form('payment', get('payments', +id)), expense: id => form('expense', get('expenses', +id)),
  'edit-customer': id => form('customer', get('customers', +id)),
  convert: id => { const e = get('enquiries', +id); form('customer', null, { name: e.name, phone: e.phone, instagram: e.instagram, source: e.source, notes: [e.message, e.notes].filter(Boolean).join('\n') }, async c => { put('enquiries', await store.edit('enquiries', e.id, { status: 'client', customer_id: c.id, follow_up_on: null })); location.hash = `customers/${c.id}`; }); },
  repeat: id => { const j = get('jobs', +id); let due_on = null; if (j.due_on) { const d = date(j.due_on), n = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + 1); d.setDate(Math.min(n, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); due_on = ymd(d); } form('job', null, { customer_id: j.customer_id, title: j.title, kind: j.kind, amount: j.amount, total: j.total, due_on }); },
  async talked(id, el) {
    el.disabled = true;
    try { put('enquiries', await store.edit('enquiries', +id, { status: 'contacted', follow_up_on: day(2) })); sheet.close(); draw(); toast('Follow-up 2 din baad ka laga diya'); }
    catch (e) { if (e instanceof LoginNeeded) return login('Dobara login karo.'); sheet.querySelector('.err').textContent = e instanceof TypeError ? 'Internet nahi chal raha. Save nahi hua.' : e.message; el.disabled = false; }
  },
  step: (id, el) => progress(+id, el, j => ({ done: j.done + 1, ...(j.status === 'todo' && { status: 'doing' }) })),
  finish: (id, el) => progress(+id, el, () => ({ status: 'done' })),
  close: () => sheet.close(), reload: load, logout: () => { store.logout(); login(); }, download,
  async delete(_, el) {
    if (!el.dataset.sure) { el.dataset.sure = 1; el.textContent = 'Pakka hatao?'; return; }
    const { kind, rec } = open, t = FORMS[kind].t; el.disabled = true;
    try { await store.remove(t, rec.id); db[t] = db[t].filter(r => r.id !== rec.id); if (t === 'customers') { db.enquiries.forEach(e => { if (e.customer_id === rec.id) e.customer_id = null; }); location.hash = 'customers'; } sheet.close(); draw(); toast('Hata diya'); }
    catch (e) { if (e instanceof LoginNeeded) return login('Dobara login karo.'); sheet.querySelector('.err').textContent = e instanceof TypeError ? 'Internet nahi chal raha. Hata nahi.' : e.message; el.disabled = false; }
  },
};
document.addEventListener('click', e => {
  if (e.target === sheet) return sheet.close();
  const el = e.target.closest('[data-do]'); if (!el) return;
  const k = el.dataset.do;
  if (k.startsWith('new-')) form(k.slice(4), null, el.dataset.customer ? { customer_id: +el.dataset.customer } : {});
  else ACT[k](el.dataset.id, el);
});
document.addEventListener('input', e => { if (e.target.matches('.find')) { find = e.target.value; $('#found').innerHTML = found(); } if (e.target.closest('.prices')) $('.prices footer .btn').disabled = false; });
// New work: suggest the number of parts for the chosen service
document.addEventListener('change', e => { if (e.target.name === 'kind' && open?.kind === 'job' && !open.rec) sheet.querySelector('[name=total]').value = e.target.value === 'website' ? 5 : 1; });
document.addEventListener('submit', async e => {
  e.preventDefault();
  if (e.target.matches('.login')) {
    const d = new FormData(e.target), b = e.target.querySelector('button'); b.disabled = true; b.textContent = 'Khul raha hai…';
    try { await store.login(d.get('email').trim(), d.get('password')); await load(); }
    catch (x) { e.target.querySelector('.err').textContent = x instanceof TypeError ? 'Internet nahi chal raha.' : x.message; b.disabled = false; b.textContent = 'Login karo'; }
  } else if (e.target.matches('.prices')) savePrices(e.target); else save(e.target);
});
addEventListener('hashchange', () => { draw(); scrollTo(0, 0); });
// Coming back from WhatsApp: pick up new enquiries, but never under an open form
document.addEventListener('visibilitychange', () => { if (!document.hidden && db && !DEMO && !sheet.open && !$('.prices footer .btn:enabled')) load(); });
store.signedIn() ? load() : login();
