import json, subprocess, sys, time, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = len(json.load(open(os.path.join(ROOT, 'content', 'sections.json')))['sections'])   # how many stops the journey has
CHROME = shutil.which('google-chrome') or shutil.which('chromium') or None
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8790', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
res = []
def ok(n, c, x=''): res.append(('PASS' if c else 'FAIL') + '  ' + n + ('  ' + str(x) if not c else ''))
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    ctx = b.new_context(viewport={'width': 393, 'height': 852}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8790/'); pg.wait_for_timeout(2500)
    ok('front link goes to the app', pg.url.endswith('/web/'), pg.url)
    pg.reload(); pg.wait_for_timeout(1500)
    ctl = pg.evaluate("!!navigator.serviceWorker.controller"); ok('the app keeper is in control after a reload', ctl)
    keys = pg.evaluate("caches.keys()"); ok('app files are kept', any(k.startswith('agios-web-') for k in keys), keys)
    missing = pg.evaluate("""async () => { const want = ['./','index.html','characters.js','manifest.webmanifest','fonts/nunito.css','journey.css','journey.js','guide.js','grown.js','screens.css','listen.js','listen-worker.js','../listener/tracker.js','../listener/cues.json','../content/sections.json']; const miss = []; for (const w of want) { if (!(await caches.match(new URL(w, location.href).href, {ignoreSearch: true}))) miss.push(w); } return miss; }""")
    ok('every app file is in the kept copy', not missing, missing)
    # pretend the hearing model is kept, then a new version activates: it must survive
    pg.evaluate("caches.open('transformers-cache').then(c => c.put('/fake-model', new Response('x')))")
    ctx.set_offline(True)
    pg.goto('http://localhost:8790/'); pg.wait_for_timeout(2000)
    ok('OFFLINE: the front link still opens the app', pg.url.endswith('/web/') and pg.evaluate("!!document.getElementById('go')"), pg.url)
    pg.click('#goHome'); pg.evaluate("location.hash === '#guide' && document.getElementById('gGo').click()"); pg.wait_for_timeout(1200)
    ok('OFFLINE: practice journey loads its ' + str(N) + ' stops', pg.evaluate("AgiosJourney.sections.length") == N and 'Why We Come' in pg.inner_text('#jName'), pg.inner_text('#jName'))
    pg.click('#jNext'); pg.wait_for_timeout(2400); ok('OFFLINE: arrows move', pg.evaluate("AgiosJourney.idx") == 1)
    pg.click('#jMapBtn'); pg.wait_for_timeout(300); ok('OFFLINE: map opens with ' + str(N) + ' stops', pg.evaluate("document.querySelectorAll('.m-stop').length") == N); pg.evaluate("AgiosJourney.closeMap()")
    pg.reload(); pg.wait_for_timeout(1500); ok('OFFLINE: reload keeps the place', pg.evaluate("AgiosJourney.idx") == 1 and pg.evaluate("location.hash") == '#journey')
    ok('OFFLINE: the kept hearing model was not deleted', 'transformers-cache' in pg.evaluate("caches.keys()"))
    ok('no page errors', not errs, errs[:3])
    b.close()
finally: srv.terminate()
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
