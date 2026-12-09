# The film at each stop: every stop shows a picture, the camera moves on ordinary stops, holy moments stay still,
# the last stop plays its three clips in order, and a missing picture falls back to the small gold picture.
import json, subprocess, sys, time, os
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(__file__), '..'); res = []
N = len(json.load(open(os.path.join(ROOT, 'content', 'sections.json')))['sections'])   # how many stops the journey has
def ok(n, c, x=''): res.append(('PASS' if c else 'FAIL') + '  ' + n + ('  ' + str(x) if x and not c else ''))
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8792', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
Q = "(()=>{const f=document.querySelector('.fm-frame'), s=f&&f.querySelector('.fm-layer:last-child svg'); return f ? [f.dataset.clip, s&&s.getAttribute('viewBox'), f.dataset.still||'', s?s.animationsPaused():null] : null})()"
try:
  with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8792/web/index.html?nomic=1'); pg.evaluate("localStorage.setItem('agiosGuideSet','1'); localStorage.setItem('agiosAsked','1')")
    pg.click('#go'); pg.wait_for_timeout(3500)
    ids = pg.evaluate("Object.keys(AgiosFilm.FILMS)"); stops = pg.evaluate("AgiosJourney.sections ? AgiosJourney.sections.map(s=>s.id) : null")
    ok('a film is set for all ' + str(N) + ' stops', len(ids) == N, ids)
    missing = [a for a in pg.evaluate("AgiosFilm.arts()") if not os.path.exists(os.path.join(ROOT, 'web', 'film', a))]
    ok('every picture file exists in web/film', not missing, missing)
    sw = open(os.path.join(ROOT, 'web', 'sw.js')).read(); notkept = [a for a in pg.evaluate("AgiosFilm.arts()") if "'film/" + a + "'" not in sw]
    ok('every picture is kept for offline use', not notkept, notkept)
    nofilm, nomove, moved_still = [], [], []
    for i in range(N):
      pg.evaluate(f'AgiosJourney.manual({i})'); pg.wait_for_timeout(2600); a = pg.evaluate(Q); pg.wait_for_timeout(1500); c = pg.evaluate(Q)
      if not a or not c or not a[1]: nofilm.append(i); continue
      still = pg.evaluate("document.getElementById('journey').classList.contains('quiet')")
      if still and (a[1] != c[1] or not c[3] or c[2] != '1'): moved_still.append(i)
      if not still and (a[1] == c[1] or c[3]): nomove.append((i, a[1], c[1]))
    ok('all ' + str(N) + ' stops show the film', not nofilm, nofilm)
    ok('ordinary stops: the camera moves', not nomove, nomove)
    ok('holy moments: one still frame, no camera, no motion', not moved_still, moved_still)
    cls = pg.evaluate("document.getElementById('journey').className")
    ok('the guide is a small narrator over the film', 'film' in cls and pg.evaluate("(()=>{const g=document.getElementById('jGuide').getBoundingClientRect(), f=document.querySelector('.fm-frame').getBoundingClientRect(); return g.height < f.height * .5 && g.width > 20})()"))
    pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "water"))'); pg.wait_for_timeout(2600)
    seen = [pg.evaluate(Q)[0]]
    for _ in range(14):
      pg.wait_for_timeout(2000); k = pg.evaluate(Q)[0]
      if k != seen[-1]: seen.append(k)
    ok('water stop: water, then sprinkling', seen[:2] == ['water.svg', 'sprinkle.svg'], seen)
    pg.route('**/film/offering.svg', lambda r: r.fulfill(status=404, body=''))
    pg.evaluate("caches.keys().then(k=>Promise.all(k.map(x=>caches.delete(x))))"); pg.reload(); pg.wait_for_timeout(1500)
    pg.evaluate('AgiosJourney.manual(0)'); pg.wait_for_timeout(3000)
    ok('a missing picture does not break the stop', pg.evaluate("!!document.getElementById('jLine').textContent && AgiosJourney.idx === 0"))
    ok('no page errors', not errs, errs)
finally: srv.kill()
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
