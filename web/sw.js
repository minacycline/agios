/* Offline: keep every app file on the device after the first open.
   Online: always take the newest files, so updates show up right away. */
const CACHE = 'agios-web-0.12';
const FILES = ['./', 'index.html', 'characters.js', 'manifest.webmanifest', 'fonts/nunito.css', 'journey.css', 'journey.js', 'guide.js', 'screens.css', 'listen.js', 'listen-worker.js', '../listener/tracker.js', '../listener/cues.json', '../listener/demo_transcript.json', '../content/sections.json'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (new URL(e.request.url).origin !== location.origin) return; // the hearing model is kept by the browser itself
  e.respondWith(
    fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); } return r; })
      .catch(() => caches.match(e.request, { ignoreSearch: true }))
  );
});
