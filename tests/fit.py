# One iPad on the TV (voice off) and iPhone fit: church mode shows Back/Next with no listening,
# and every stop fits on small iPhones with Safari's bars, upright and sideways.
import json, subprocess, sys, time, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = len(json.load(open(os.path.join(ROOT, 'content', 'sections.json')))['sections'])   # how many stops the journey has
CHROME = shutil.which('google-chrome') or shutil.which('chromium') or None
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8786', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
res = []
def ok(n, c, x=''): res.append(('PASS' if c else 'FAIL') + '  ' + n + ('  ' + str(x) if x and not c else ''))
CHK = """(() => { const out = [], vw = innerWidth, vh = innerHeight, J = document.getElementById('journey');
  for (const e of J.querySelectorAll('*')) { const r = e.getBoundingClientRect(); if (!r.width || !r.height || e.closest('.j-back, #jMap, .fm-layer')) continue; const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue; if (r.bottom > vh + 1 || r.right > vw + 1 || r.left < -1) out.push((e.id || e.tagName) + ' off screen'); }
  const a = J.querySelector('.j-top').getBoundingClientRect(), w = J.querySelector('.j-words').getBoundingClientRect(), s = J.querySelector('.j-stage').getBoundingClientRect();
  const fm = J.querySelector('.fm-frame'); if (fm) { const f = fm.getBoundingClientRect(); if (f.width < 150 || f.height < 110) out.push('film too small ' + Math.round(f.width) + 'x' + Math.round(f.height)); if (Math.abs(f.width / f.height - 4 / 3) > .03) out.push('film not 4:3'); } else out.push('no film');
  if (w.top < a.bottom - 2) out.push('words over the title'); if (s.height < 80) out.push('guide area too small');
  return [...new Set(out)].slice(0, 4); })()"""
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); errs = []
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8786/web/index.html'); pg.evaluate("localStorage.setItem('agiosGuideSet','1'); localStorage.setItem('agiosAsked','1')")
    pg.click('#go'); pg.wait_for_timeout(400)
    m1 = pg.evaluate("({shown: !document.getElementById('jMap').hidden, title: document.getElementById('mTitle').textContent})")
    vb = []
    for _ in range(12): pg.wait_for_timeout(250); vb.append(pg.evaluate("(document.querySelector('#mRoad svg')||{getAttribute:()=>''}).getAttribute('viewBox')"))
    m2 = pg.evaluate("document.getElementById('jMap').hidden")
    ok('opening: whole map first ("Our bus ride"), then it zooms in and goes away', m1['shown'] and m1['title'] == 'Our bus ride' and len(set(vb)) > 3 and m2, [m1, len(set(vb)), m2])
    fresh = b.new_page(viewport={'width': 1180, 'height': 820}); fresh.goto('http://localhost:8786/web/index.html'); fresh.wait_for_timeout(1500)
    c = fresh.evaluate("({join: !document.getElementById('join').hidden, goJoin: !document.getElementById('goJoin').hidden, goRemote: !document.getElementById('goRemote').hidden})")
    ok('church link off: no "Join your church" question or buttons on first open', not any(c.values()), c); fresh.close()
    s = pg.evaluate("({hand: document.getElementById('journey').classList.contains('hand'), waiting: AgiosJourney.waiting, nav: !document.getElementById('jNav').hidden, listenBtn: !document.getElementById('jListen').hidden, hear: !document.getElementById('sHear').hidden, mic: AgiosListen.on})")
    ok('church on one iPad: Back and Next show, no listening', s['hand'] and s['nav'] and not s['waiting'] and not s['mic'], s)
    ok('voice off: no Start listening button, no Listen for setting', not s['listenBtn'] and not s['hear'], s)
    pg.click('#jNext'); pg.wait_for_timeout(2400); ok('servant taps Next on the iPad: stop 2', pg.evaluate('AgiosJourney.idx') == 1)
    ok('church stays calm (not the home look)', 'home' not in pg.evaluate("document.getElementById('journey').className"))
    # TV mode: turned on behind the PIN, hides the map button, lock invisible but still opens the grown-up area
    pg.click('#jLock'); pg.wait_for_timeout(200)
    for c in '1234': pg.click(f'#gpPad button[data-k="{c}"]')
    pg.wait_for_timeout(300)
    for c in '1234': pg.click(f'#gpPad button[data-k="{c}"]')
    pg.wait_for_timeout(400); pg.click('#sTV'); pg.click('#gpClose'); pg.wait_for_timeout(300)
    v = pg.evaluate("({tv: document.documentElement.classList.contains('tv'), map: getComputedStyle(document.getElementById('jMapBtn')).display, lock: getComputedStyle(document.getElementById('jLock')).opacity, saved: localStorage.getItem('agiosTV')})")
    ok('TV mode: map button hidden, lock invisible, remembered', v['tv'] and v['map'] == 'none' and v['lock'] == '0' and v['saved'] == '1', v)
    pg.screenshot(path='/tmp/tv-mode.png')
    pg.click('#jLock'); pg.wait_for_timeout(300); ok('TV mode: tapping the corner still asks for the PIN', 'PIN' in pg.inner_text('#gpHint'))
    pg.click('#gpCancel'); pg.reload(); pg.wait_for_timeout(800)
    ok('TV mode stays on after reload', pg.evaluate("document.documentElement.classList.contains('tv')"))
    for name, (w, h) in {'small iPhone with Safari bars': (375, 553), 'iPhone with Safari bars': (390, 664), 'iPhone sideways in Safari': (844, 340), 'iPhone full screen': (393, 852)}.items():
      pg.set_viewport_size({'width': w, 'height': h}); bad = {}
      for i in range(N):
        pg.evaluate(f'AgiosJourney.manual({i})'); pg.wait_for_timeout(3000); r = pg.evaluate(CHK)
        if r: bad[i] = r
      ok(f'{name} ({w}x{h}): all ' + str(N) + ' stops fit', not bad, bad)
    ok('no page errors', not errs, errs)
finally: srv.kill()
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
