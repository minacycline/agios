/* Offline: keep every app file on the device after the first open.
   Online: take the newest files, so updates show up right away. If the internet is slow or gone, use the kept copy. */
const CACHE = 'agios-web-0.35';
const LIB = 'agios-lib-1';   // the hearing library (from jsDelivr). Its files never change for one version, so keep them for good.
const FILES = ['./', 'index.html', 'characters.js', 'manifest.webmanifest', 'fonts/nunito.css', 'journey.css', 'journey.js', 'film.js', 'film/offering.svg', 'film/incense.svg', 'film/fraction.svg', 'film/reading.svg', 'film/cymbals.svg', 'film/amen.svg', 'film/gospel.svg', 'film/sermon.svg', 'film/back.svg', 'film/haikal.svg', 'film/altar.svg', 'film/vessels.svg', 'film/paten.svg', 'film/water.svg', 'film/sprinkle.svg', 'guide.js', 'grown.js', 'screens.css', 'listen.js', 'listen-worker.js', 'listen-tap.js', 'config.js', 'relay.js', 'remote.js', 'qr.js', '../listener/tracker.js', '../listener/cues.json', '../listener/demo_transcript.json', '../content/sections.json', '../content/languages.json'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  // Only clear OLD app-file caches. Never touch the hearing model the browser keeps (it is a big download).
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.indexOf('agios-web-') === 0 && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Test hook: a page can ask this keeper to act as if there is no internet (everything must come from kept copies).
// Used to check that the app, the hearing library and the hearing model all work offline. Off by default.
let pretendOffline = false;
self.addEventListener('message', e => { if (e.data === 'agios-pretend-offline-on') pretendOffline = true; if (e.data === 'agios-pretend-offline-off') pretendOffline = false; if (e.ports && e.ports[0]) e.ports[0].postMessage(pretendOffline); });
function timeout(ms) { return new Promise((_, rej) => setTimeout(() => rej(new Error('slow')), ms)); }
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (pretendOffline) { e.respondWith(caches.match(e.request, { ignoreSearch: url.origin === location.origin }).then(hit => hit || new Response('', { status: 504, statusText: 'pretend offline' }))); return; }
  if (url.hostname === 'cdn.jsdelivr.net') {   // hearing library: kept copy first, so listening can start with no internet
    e.respondWith(caches.open(LIB).then(c => c.match(e.request).then(hit => hit || fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }))));
    return;
  }
  if (url.origin !== location.origin) return;   // the hearing model itself is kept by the browser
  const fresh = fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); } return r; });
  e.respondWith(
    Promise.race([fresh, timeout(3500)]).catch(() => caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fresh))
  );
});
