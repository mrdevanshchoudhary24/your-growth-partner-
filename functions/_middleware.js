// Puts the prices saved in /admin/ into the public pages. Runs only on the paths in _routes.json.
// If anything goes wrong, visitors get the ready-made html file with the prices from the last build.
const DB = 'https://sltivjncmxynrqdgkpfm.supabase.co/rest/v1/prices?select=key,amount', KEY = 'sb_publishable_VkI-mWNlMsDJpSQGbLMa7w__6o6MaZA';

export async function onRequest({ request, env, next }) {
  if (request.method !== 'GET') return next();
  try {
    const url = new URL(request.url), name = url.pathname.replace(/^\/|\/$/g, '') || 'home';
    const [page, rows] = await Promise.all([
      env.ASSETS.fetch(new URL(`/tpl/${name}.txt`, url)).then(r => { if (!r.ok) throw new Error('template ' + r.status); return r.text(); }),
      fetch(DB, { headers: { apikey: KEY }, signal: AbortSignal.timeout(2000), cf: { cacheEverything: true, cacheTtlByStatus: { '200-299': 60, '300-599': 0 } } }).then(r => { if (!r.ok) throw new Error('prices ' + r.status); return r.json(); }),
    ]);
    return new Response(fill(page, Object.fromEntries(rows.map(r => [r.key, r.amount]))), { headers: {
      'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'public, max-age=0, must-revalidate', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'strict-origin-when-cross-origin' } });
  } catch (e) {
    console.log('Saved prices not used:', e.message);
    return next();
  }
}

export function fill(page, prices) {
  const packs = [prices.video_basic / 8, prices.video_standard / 15, prices.video_pro / 30];
  const p = { ...prices, per_low: Math.floor(Math.min(...packs) / 10) * 10, per_high: Math.ceil(Math.max(...packs) / 10) * 10 };
  const get = k => { if (!Number.isInteger(p[k])) throw new Error('no price for ' + k); return p[k]; };
  return page.replace(/"\[\[n:(\w+)\]\]"/g, (_, k) => get(k)).replace(/\[\[(\w+)\]\]/g, (_, k) => get(k).toLocaleString('en-IN'));
}
