/* Hält nur die App selbst offline bereit. Wetterdaten kommen immer frisch aus dem Netz,
   damit nie veraltete Werte oder Warnungen als aktuell erscheinen. */
const CACHE = 'wetter-v3';
const SHELL = ['./', 'manifest.webmanifest', 'fonts/figtree-latin.woff2', 'fonts/bagel-fat-one-latin.woff2', 'icon-180.png', 'icon-192.png', 'icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('wetter-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || !r.url.startsWith(self.registration.scope)) return;
  const key = r.mode === 'navigate' ? './' : r;
  e.respondWith(fetch(r).then(res => {
    if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(key, copy))); }
    return res;
  }).catch(async () => (await caches.match(key)) || Response.error()));
});
