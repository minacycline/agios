/* Offline: keep every app file on the device after the first open. */
const CACHE = 'agios-web-0.2';
const FILES = ['./', 'index.html', 'characters.js', 'manifest.webmanifest', 'fonts/nunito.css', 'journey.css', 'journey.js', '../listener/tracker.js', '../listener/cues.json', '../listener/demo_transcript.json', '../content/sections.json'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request)));
});
