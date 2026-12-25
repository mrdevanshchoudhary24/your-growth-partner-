// Where the data lives. live(): Supabase, needs the owner's login. demo(): made-up data in memory, for /admin/?demo
export const TABLES = ['enquiries', 'customers', 'jobs', 'payments', 'expenses'];
const PAGE = 1000, KEY = 'gp-admin';

export class LoginNeeded extends Error {}

export const priceList = () => fetch('/admin/prices.json', { cache: 'no-store' }).then(r => r.json());

export function live(url, key) {
  let s = null, renewing = null;
  try { s = JSON.parse(localStorage.getItem(KEY)); } catch { /* storage blocked or damaged: log in again */ }
  const keep = v => { s = v; try { v ? localStorage.setItem(KEY, JSON.stringify(v)) : localStorage.removeItem(KEY); } catch { /* stays signed in for this tab only */ } };

  async function auth(grant, body) {
    const r = await fetch(`${url}/auth/v1/token?grant_type=${grant}`, { method: 'POST', headers: { apikey: key, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    if (r.status === 400 || r.status === 401 || r.status === 403) { keep(null); throw new LoginNeeded('Email ya password galat hai.'); }
    if (r.status === 429) throw new Error('Bahut baar koshish ho gayi. Kuch minute baad dobara karo.');
    if (!r.ok) throw new Error('Login server se jawab nahi aaya. Thodi der baad karo.');
    const d = await r.json();
    keep({ token: d.access_token, refresh: d.refresh_token, until: Date.now() + d.expires_in * 1000 });
  }
  // One renewal at a time: a refresh token works only once
  const renew = () => renewing ??= auth('refresh_token', { refresh_token: s.refresh }).finally(() => { renewing = null; });

  async function call(path, opt = {}, again = true) {
    if (!s) throw new LoginNeeded('');
    if (s.until - Date.now() < 60000) await renew();
    const r = await fetch(url + '/rest/v1/' + path, { ...opt, headers: { apikey: key, Authorization: 'Bearer ' + s.token, 'Content-Type': 'application/json', ...opt.headers } });
    if (r.status === 401 && again) { await renew(); return call(path, opt, false); }
    if (!r.ok) {
      const e = await r.json().catch(() => ({}));
      throw new Error(e.code === '23503' ? 'Is customer ka kaam ya payment likha hua hai. Pehle woh hatao.' : e.code === '23514' ? 'Koi jaankari sahi format mein nahi hai. Phone number aur amount dekho.' : 'Save nahi hua. ' + (e.message || r.status));
    }
    return r.status === 204 ? null : r.json();
  }
  const one = rows => { if (!rows.length) throw new Error('Yeh entry ab nahi mili. Page refresh karo.'); return rows[0]; };
  const back = { Prefer: 'return=representation' };
  return {
    signedIn: () => !!s,
    login: (email, password) => auth('password', { email, password }),
    logout() { const t = s?.token; keep(null); if (t) fetch(url + '/auth/v1/logout', { method: 'POST', headers: { apikey: key, Authorization: 'Bearer ' + t } }).catch(() => {}); },
    async load() {
      if (!(await call('admins?select=user_id')).length) { this.logout(); throw new LoginNeeded('Is login ko admin ki permission nahi hai.'); }
      const all = async t => { const out = []; for (;;) { const p = await call(`${t}?select=*&order=id.desc&limit=${PAGE}&offset=${out.length}`); out.push(...p); if (p.length < PAGE) return out; } };
      const [prices, ...rows] = await Promise.all([call('prices?select=key,amount'), ...TABLES.map(all)]);
      return { ...Object.fromEntries(TABLES.map((t, i) => [t, rows[i]])), prices: Object.fromEntries(prices.map(p => [p.key, p.amount])) };
    },
    add: async (t, row) => one(await call(t, { method: 'POST', headers: back, body: JSON.stringify(row) })),
    edit: async (t, id, row) => one(await call(`${t}?id=eq.${id}`, { method: 'PATCH', headers: back, body: JSON.stringify(row) })),
    setPrices: rows => call('prices', { method: 'POST', headers: { Prefer: 'resolution=merge-duplicates,return=representation' }, body: JSON.stringify(rows) }),
    remove: async (t, id) => { one(await call(`${t}?id=eq.${id}`, { method: 'DELETE', headers: back })); },
  };
}

export function demo(day) {
  const at = n => day(n) + 'T10:30:00+05:30';
  let id = 100;
  const db = {
    enquiries: [
      { id: 6, created_at: at(0), name: 'Namuna Coaching', phone: '9000000001', service: 'Website', message: 'Admission season ke liye website chahiye, 2 branch hain.', source: 'website', status: 'new' },
      { id: 5, created_at: at(-1), name: 'Namuna Dental', phone: '9000000002', service: 'Social media and ads', message: 'Instagram par patient laane hain.', source: 'website', status: 'new' },
      { id: 4, created_at: at(-4), name: 'Namuna Trader', instagram: 'namuna.trader', service: 'Video editing', message: null, source: 'instagram', status: 'contacted', follow_up_on: day(0), notes: '15 reels ka rate bataya, soch rahe hain.' },
      { id: 3, created_at: at(-9), name: 'Namuna Sweets', phone: '9000000004', service: 'Website', source: 'whatsapp', status: 'contacted', follow_up_on: day(3) },
      { id: 2, created_at: at(-30), name: 'Namuna School', phone: '9000000005', service: 'Website', source: 'website', status: 'client', customer_id: 1 },
      { id: 1, created_at: at(-40), name: 'Namuna Gym', phone: '9000000006', service: 'Not sure yet', source: 'website', status: 'closed', notes: 'Budget nahi tha.' }],
    customers: [
      { id: 3, created_at: at(-12), name: 'Namuna Creator', instagram: 'namuna.creator', source: 'instagram' },
      { id: 2, created_at: at(-70), name: 'Namuna Furniture', business: 'Furniture showroom', phone: '9000000007', city: 'Sikar', source: 'reference' },
      { id: 1, created_at: at(-28), name: 'Namuna School', business: 'School, class 1 se 12', phone: '9000000005', city: 'Sikar', source: 'website', notes: 'Principal se subah 11 baje ke baad baat karni hai.' }],
    jobs: [
      { id: 5, created_at: at(-10), customer_id: 3, title: '8 reels, is mahine', kind: 'video', amount: 7500, due_on: day(1), total: 8, done: 5, status: 'doing' },
      { id: 4, created_at: at(-26), customer_id: 1, title: 'School website', kind: 'website', amount: 25000, due_on: day(-1), total: 5, done: 3, status: 'review' },
      { id: 3, created_at: at(-20), customer_id: 2, title: 'Starter package, is mahine', kind: 'growth', amount: 15000, due_on: day(6), total: 8, done: 2, status: 'doing' },
      { id: 2, created_at: at(-50), customer_id: 2, title: 'Starter package, pichla mahina', kind: 'growth', amount: 15000, due_on: day(-24), total: 8, done: 8, status: 'done' },
      { id: 1, created_at: at(-70), customer_id: 2, title: 'Landing page', kind: 'website', amount: 10000, due_on: day(-60), total: 5, done: 5, status: 'done' }],
    payments: [
      { id: 6, customer_id: 3, amount: 3750, paid_on: day(-10), method: 'upi', note: 'Advance' },
      { id: 5, customer_id: 2, amount: 7500, paid_on: day(-18), method: 'upi', note: 'Advance' },
      { id: 4, customer_id: 1, amount: 12500, paid_on: day(-24), method: 'bank', note: '50% advance' },
      { id: 3, customer_id: 2, amount: 15000, paid_on: day(-45), method: 'upi' },
      { id: 2, customer_id: 2, amount: 5000, paid_on: day(-61), method: 'cash' },
      { id: 1, customer_id: 2, amount: 5000, paid_on: day(-70), method: 'upi', note: 'Advance' }],
    expenses: [
      { id: 3, title: 'Domain renewal', amount: 900, spent_on: day(-6), category: 'tools' },
      { id: 2, title: 'Shoot ke liye travel', amount: 600, spent_on: day(-20), category: 'travel' },
      { id: 1, title: 'Editing software', amount: 1500, spent_on: day(-48), category: 'tools' }],
  };
  const copy = v => JSON.parse(JSON.stringify(v));
  return {
    demo: true, signedIn: () => true, logout() {}, load: async () => ({ ...copy(db), prices: Object.fromEntries((await priceList()).flatMap(g => g.prices).map(p => [p.key, p.amount])) }), setPrices: async rows => rows,
    add: async (t, r) => { const n = { created_at: new Date().toISOString(), id: ++id, ...r }; db[t].unshift(n); return copy(n); },
    edit: async (t, i, r) => copy(Object.assign(db[t].find(x => x.id === i), r)),
    async remove(t, i) {
      if (t === 'customers' && [...db.jobs, ...db.payments].some(x => x.customer_id === i)) throw new Error('Is customer ka kaam ya payment likha hua hai. Pehle woh hatao.');
      db[t] = db[t].filter(x => x.id !== i);
    },
  };
}
