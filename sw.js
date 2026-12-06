const CACHE = 'mashaweeri-v45';
const SHELL = ['./', 'index.html', 'app.v52.js', 'style.v4.css?v=52', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'assets/login.webp', 'assets/owner.webp', 'assets/home.webp', 'assets/trip.webp', 'assets/end.webp', 'assets/log.webp', 'assets/quote.webp', 'assets/users.webp', 'assets/settings.webp', 'assets/cameras-eg.json'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return r; }).catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
});
