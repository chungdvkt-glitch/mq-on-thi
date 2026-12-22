/* Service worker: lưu toàn bộ app và nội dung vào máy để chạy offline.
   Khung app (SHELL): chỉ đổi CẢ BỘ một lần khi tăng tên CACHE, để không bao giờ ghép file mới với file cũ.
   Nội dung (data/): dùng bản đã lưu, đồng thời tải bản mới về cho lần sau.
   PHẢI tăng số trong CACHE mỗi lần sửa khung app, nếu không máy người dùng giữ bản cũ. */
const CACHE = 'mqonthi-v24';
const SHELL = ['./', 'index.html', 'app.css', 'app.js', 'essay.js', 'plan.js', 'baocao.js', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png', 'data/catalog.json'];
async function cacheData(cache) {
  try {
    const r = await fetch('data/catalog.json', { cache: 'no-cache' }); if (!r.ok) return;
    await cache.put('data/catalog.json', r.clone());
    const cat = await r.json();
    const files = cat.exams.flatMap(e => [e.plan].concat(e.subjects.flatMap(s => [s.file, s.essays, s.summary].concat(s.extra || [])))).filter(Boolean);
    await Promise.all(files.map(f => fetch(f, { cache: 'no-cache' }).then(x => x.ok && cache.put(f, x)).catch(() => {})));
  } catch (e) {}
}
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(async c => { await c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' }))); await cacheData(c); }).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('message', e => { if (e.data === 'refresh') caches.open(CACHE).then(cacheData); });
const isShell = url => { const p = url.pathname.slice(new URL(self.registration.scope).pathname.length); return p === '' || (!p.startsWith('data/') && SHELL.includes(p)); };
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url); if (req.method !== 'GET' || url.origin !== location.origin) return;
  e.respondWith(caches.open(CACHE).then(async cache => {
    const hit = await cache.match(req, { ignoreSearch: true });
    if (hit && isShell(url)) return hit;
    const net = fetch(req).then(r => { if (r.ok) cache.put(req, r.clone()); return r; }).catch(() => null);
    if (hit) { e.waitUntil(net); return hit; }
    return (await net) || (await cache.match('index.html')) || new Response('Offline', { status: 503 });
  }));
});
