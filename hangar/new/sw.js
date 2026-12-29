// Память сайта: модели, шрифты и картинки после первого раза лежат в браузере, и машина открывается без загрузки.
// У файла с меткой ?v=… содержимое не меняется, поэтому берём его из памяти сразу. Новая метка вытесняет старую.
// Страницу и ver.txt не храним никогда: свежая версия сайта приходит как раньше.
const C = 'vk-1', KEEP = /\/(img|f)\/[^?]+\.(webp|woff2)$/;
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(L => Promise.all(L.filter(k => k.startsWith('vk-') && k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())));
async function put(c, q, r) { if (!r.ok || r.status !== 200) return; try { await c.put(q, r); } catch (e) { return; } const u = new URL(q.url); if (!u.search) return; for (const k of await c.keys()) { const w = new URL(k.url); if (w.pathname === u.pathname && w.search !== u.search) await c.delete(k); } }
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url); if (q.method !== 'GET' || u.origin !== location.origin || q.headers.has('range')) return;
  const own = /^\?v=[0-9a-f]{8}$/.test(u.search), pic = !u.search && KEEP.test(u.pathname); if (!own && !pic) return;
  e.respondWith(caches.open(C).then(async c => {
    const hit = await c.match(q); if (hit) { if (pic) e.waitUntil(fetch(q).then(r => put(c, q, r)).catch(() => { })); return hit; }
    const r = await fetch(q); e.waitUntil(put(c, q, r.clone())); return r;
  }).catch(() => fetch(q)));
});
