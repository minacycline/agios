/* Front page only: keeps the redirect page (the link people share) so it opens with no internet. The app itself has its own keeper in web/sw.js. */
const CACHE = 'agios-root-1';
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', 'index.html'])).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || e.request.mode !== 'navigate') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin || !/\/(index\.html)?$/.test(url.pathname) || url.pathname.indexOf('/web/') >= 0) return;   // only the front page itself
  e.respondWith(fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put('./', copy)); } return r; }).catch(() => caches.match('./')));
});
