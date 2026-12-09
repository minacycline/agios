# Moving pictures and the guide's hello: right picture per stop, calm in church, still at holy moments.
import subprocess, sys, time, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = shutil.which('google-chrome') or shutil.which('chromium') or None
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8783', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
res = []
def ok(n, c, x=''): res.append(('PASS' if c else 'FAIL') + '  ' + n + ('  ' + str(x) if x and not c else ''))
S = "({cls: document.getElementById('journey').className, art: (document.querySelector('#jScene .sx-art')||{}).getAttribute ? document.querySelector('#jScene .sx-art').getAttribute('class') : '', spark: !!document.querySelector('#jScene .sx-spark')})"
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); errs = []
    def open_(mode):
      pg = b.new_page(viewport={'width': 393, 'height': 852}); pg.on('pageerror', lambda e: errs.append(str(e)))
      pg.goto('http://localhost:8783/web/index.html?nomic=1&film=0')
      pg.evaluate(f"localStorage.setItem('agiosGuideSet','1'); localStorage.setItem('agiosAsked','1'); sessionStorage.setItem('agiosMode','{mode}'); location.hash='journey'"); pg.wait_for_timeout(900); return pg
    pg = open_('home')
    s = pg.evaluate(S); ok('home: stop 1 has a moving picture with sparkles', 'sx-bob' in s['art'] and s['spark'] and 'home' in s['cls'], s)
    pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "acts"))'); pg.wait_for_timeout(2600); s = pg.evaluate(S); ok('Acts: the boat sails', 'sx-sail' in s['art'], s)
    pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "gospel"))'); pg.wait_for_timeout(2600); s = pg.evaluate(S)
    ok('Gospel (holy moment): no motion, no sparkles, quiet', 'sx-still' in s['art'] and not s['spark'] and 'quiet' in s['cls'], s)
    anim = pg.evaluate("getComputedStyle(document.querySelector('#jScene .sx-art')).animationName")
    ok('Gospel picture does not move', anim == 'none', anim)
    pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "reconciliation"))'); pg.wait_for_timeout(2600); s = pg.evaluate(S); ok('after a holy moment the picture moves again', 'sx-sway' in s['art'] and 'quiet' not in s['cls'], s)
    pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "fraction"))'); pg.wait_for_timeout(2600)
    ok('Fraction: two halves', pg.evaluate("!!document.querySelector('#jScene .sx-l') && !!document.querySelector('#jScene .sx-r')"))
    pg2 = open_('church'); pg2.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "synaxarion"))'); pg2.wait_for_timeout(2600)
    s = pg2.evaluate(S); spd = pg2.evaluate("getComputedStyle(document.getElementById('journey')).getPropertyValue('--spd').trim()")
    ok('church: calm (slow speed, not home)', 'home' not in s['cls'] and spd == '1', [s, spd])
    ok('church: only 2 sparkles show', pg2.evaluate("[...document.querySelectorAll('#jScene .sx-spark path')].filter(e => getComputedStyle(e).display !== 'none').length") == 2)
    pg3 = b.new_page(viewport={'width': 393, 'height': 852}, reduced_motion='reduce'); pg3.goto('http://localhost:8783/web/index.html?nomic=1&film=0')
    pg3.evaluate("localStorage.setItem('agiosGuideSet','1'); sessionStorage.setItem('agiosMode','home'); location.hash='journey'"); pg3.wait_for_timeout(900)
    ok('reduce motion setting: picture does not move', pg3.evaluate("getComputedStyle(document.querySelector('#jScene .sx-art')).animationName") == 'none')
    for v in [(393, 852), (852, 393), (820, 1180), (1180, 820)]:
      pg.set_viewport_size({'width': v[0], 'height': v[1]}); pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "anaphora"))'); pg.wait_for_timeout(2600)
      a = pg.evaluate("(() => { const s = document.getElementById('jScene').getBoundingClientRect(), g = document.querySelector('#jGuide .guide').getBoundingClientRect(); return [s.right, g.left + g.width * 0.18, s.width]; })()")
      ok(f'{v[0]}x{v[1]}: picture stays beside the guide', a[0] <= a[1] and a[2] >= 40, a)
      pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "creed"))'); pg.wait_for_timeout(2600)
    ok('no page errors', not errs, errs)
finally: srv.kill()
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
