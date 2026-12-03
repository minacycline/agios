"""Church link checks. Starts the relay on this computer (wrangler dev) and drives one servant device and two children's devices."""
import subprocess, sys, time, os, shutil, signal
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = shutil.which('google-chrome') or shutil.which('chromium') or None
def relay_up():
    shutil.rmtree(os.path.join(ROOT, 'relay', '.wrangler'), ignore_errors=True) if not globals().get('_started') else None; globals()['_started'] = True   # start each run with an empty relay
    p = subprocess.Popen(['npx', 'wrangler', 'dev', '--port', '8797', '--local'], cwd=os.path.join(ROOT, 'relay'), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    import urllib.request
    for _ in range(60):
        try: urllib.request.urlopen('http://localhost:8797/', timeout=1); return p
        except Exception: time.sleep(1)
    raise SystemExit('relay did not start')
def relay_down(p): os.killpg(os.getpgid(p.pid), signal.SIGTERM); time.sleep(2)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8796', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
rel = relay_up()
U = 'http://localhost:8796/web/index.html?nomic=1&relay=' + 'http%3A%2F%2Flocalhost%3A8797'
res = []
def ok(name, cond, extra=''): res.append(('PASS' if cond else 'FAIL') + '  ' + name + ('  ' + str(extra) if extra and not cond else ''))
J = "({cls: document.getElementById('journey').className, nav: !document.getElementById('jNav').hidden, name: document.getElementById('jName').textContent, idx: AgiosJourney.idx, waiting: AgiosJourney.waiting, following: AgiosJourney.following, hash: location.hash, up: AgiosRelay.up})"
PICK = "location.hash === '#guide' && document.getElementById('gGo').click()"
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    def device(asked=True):
        c = b.new_context(viewport={'width': 393, 'height': 852}, is_mobile=True, has_touch=True); asked and c.add_init_script("try { localStorage.setItem('agiosAsked', '1') } catch (e) {}"); pg = c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); return pg
    sv, k1, k2 = device(), device(), device()
    sv.goto(U); sv.wait_for_timeout(500)
    code = sv.evaluate("AgiosRelay.create('246810')")
    ok('servant starts a church link and gets a 6 letter code', isinstance(code, str) and len(code) == 6, code)
    # a child's device joins with the family link
    k1.goto(U + '&church=' + code); k1.wait_for_timeout(1200)
    ok('family link joins the child device, as a follower', k1.evaluate("AgiosRelay.code() + '|' + AgiosRelay.leading()") == code + '|false')
    ok('the church code is gone from the address bar', 'church=' not in k1.url, k1.url)
    ok('start screen shows the church code', code in k1.inner_text('#sChurch'))
    k1.click('#go'); k1.wait_for_timeout(200); k1.evaluate(PICK); k1.wait_for_timeout(1500); s = k1.evaluate(J)
    ok('child waits for the Liturgy, no arrows, no microphone', s['waiting'] and s['following'] and not s['nav'] and 'Waiting' in s['name'] and 'mic' not in s['cls'], s)
    # the servant opens the journey and moves
    sv.click('#go'); sv.wait_for_timeout(200); sv.evaluate(PICK); sv.wait_for_timeout(1500); s = sv.evaluate(J)
    ok('servant device has the arrows and is not waiting', s['nav'] and not s['waiting'] and not s['following'] and s['up'], s)
    t = time.time(); sv.evaluate("AgiosJourney.manual(3)")
    k1.wait_for_function("AgiosJourney.idx === 3 && !AgiosJourney.waiting", timeout=5000); took = time.time() - t
    ok('servant taps, the child device follows', True); print('measured: servant tap reached the child device in %.2f s (same computer, not a real network)' % took)
    k1.wait_for_timeout(2500); s = k1.evaluate(J); ok('child still has no arrows while following', not s['nav'] and s['idx'] == 3, s)
    # a child cannot move the church
    k1.evaluate("AgiosRelay.send(9)"); k1.evaluate("(() => { const w = new WebSocket('ws://localhost:8797/room/%s/ws'); w.onopen = () => { w.send(JSON.stringify({t:'set', stop: 9})); setTimeout(() => w.close(), 600); }; })()" % code); sv.wait_for_timeout(1200)
    ok('a child device cannot move the church', sv.evaluate("AgiosJourney.idx") == 3 and k1.evaluate("AgiosJourney.idx") == 3)
    # late joiner
    k2.goto(U); k2.wait_for_timeout(400)
    bad = k2.evaluate("AgiosRelay.join('%s', '111111').then(() => 'joined', e => e.message)" % code); ok('a wrong servant code is refused', 'not the servant code' in bad, bad)
    nope = k2.evaluate("AgiosRelay.join('ZZZZZZ').then(() => 'joined', e => e.message)"); ok('a church code that does not exist is refused', 'no church' in nope, nope)
    k2.evaluate("AgiosRelay.join('%s')" % code.lower()); k2.click('#go'); k2.wait_for_timeout(200); k2.evaluate(PICK)
    k2.wait_for_function("AgiosJourney.idx === 3 && !AgiosJourney.waiting", timeout=6000); ok('a child who joins late goes straight to the current stop', True)
    sv.evaluate("AgiosJourney.manual(4)"); sv.wait_for_timeout(1500)
    ok('servant sees how many devices are connected', sv.evaluate("AgiosRelay.devices") == 3, sv.evaluate("AgiosRelay.devices"))
    # the relay goes away
    relay_down(rel); k1.wait_for_timeout(14500); s = k1.evaluate(J)
    ok('link lost: after a short wait the child gets the arrows and keeps the place', s['nav'] and not s['following'] and s['idx'] == 4 and not s['up'], s)
    k1.evaluate("document.getElementById('jNext').click()"); k1.wait_for_timeout(2500); ok('child can move by hand while the link is down', k1.evaluate("AgiosJourney.idx") == 5)
    sv.evaluate("AgiosJourney.manual(6)")   # servant taps while the link is down
    rel = relay_up()
    k1.wait_for_function("AgiosRelay.up && AgiosJourney.following", timeout=40000); ok('link comes back by itself, the child follows again', True)
    k1.wait_for_function("AgiosJourney.idx === 6", timeout=40000); ok('the tap made while the link was down arrives when it is back', True)
    s = k1.evaluate(J); k1.wait_for_timeout(2500); ok('arrows are off again', not k1.evaluate(J)['nav'])
    # the end
    sv.evaluate("document.getElementById('sFinish').click()"); k1.wait_for_function("location.hash === '#end'", timeout=5000); ok('servant ends, the children go to the end screen', True)
    k2.wait_for_function("location.hash === '#end'", timeout=5000)
    k2.click('#eAgain'); k2.wait_for_timeout(300); k2.click('#go'); k2.wait_for_timeout(1500); s = k2.evaluate(J)
    ok('after the end, a child who starts again waits (no jump to the old stop)', s['waiting'] and s['hash'] == '#journey', s)
    # easier joining: a family types the code on the start screen (no PIN), and the servant can show a QR code
    k3 = device(); k3.goto(U); k3.wait_for_timeout(500)
    ok('start screen offers Join your church when not joined', k3.evaluate("!document.getElementById('goJoin').hidden"))
    k3.click('#goJoin'); k3.fill('#joinCode', 'zzzzzz'); k3.click('#joinOk'); k3.wait_for_timeout(800)
    ok('typing a wrong church code says so kindly', 'no church' in k3.inner_text('#joinMsg'), k3.inner_text('#joinMsg'))
    k3.fill('#joinCode', code.lower()); k3.click('#joinOk'); k3.wait_for_timeout(1000)
    ok('typing the church code joins, the button goes away', k3.evaluate("AgiosRelay.code() + '|' + AgiosRelay.leading() + '|' + document.getElementById('join').hidden + '|' + document.getElementById('goJoin').hidden") == code + '|false|true|true')
    sv.evaluate("AgiosShowQR()"); sv.wait_for_timeout(300); sv.locator('#qrPic').screenshot(path='/tmp/agios-qr.png')
    try:
        import cv2
        val = cv2.QRCodeDetector().detectAndDecode(cv2.imread('/tmp/agios-qr.png'))[0]
        ok('the QR code reads back as the family link', val == sv.evaluate("AgiosRelay.familyLink()") and ('church=' + code) in val, val)
    except ImportError: print('note: QR read-back skipped (no reader on this computer)')
    ok('the QR screen shows the church code in letters too', sv.inner_text('#qrCode') == code)
    sv.click('#qrClose')
    # first open: the app asks about the church one time
    k4 = device(asked=False); k4.goto(U); k4.wait_for_timeout(900)
    ok('first open asks to join a church', k4.evaluate("!document.getElementById('join').hidden"))
    k4.click('#joinCancel'); k4.reload(); k4.wait_for_timeout(900)
    ok('"Not now" is remembered: it does not ask again, the button stays', k4.evaluate("document.getElementById('join').hidden && !document.getElementById('goJoin').hidden"))
    # servant remote: a second servant device, opened from the start screen
    s2 = device(); s2.goto(U); s2.wait_for_timeout(400); s2.evaluate("AgiosRelay.join('%s', '246810')" % code); s2.evaluate("AgiosChurchLine()")
    ok('a servant device shows Servant remote on the first screen, a child device does not', s2.evaluate("!document.getElementById('goRemote').hidden") and k3.evaluate("document.getElementById('goRemote').hidden"))
    k3.evaluate("location.hash = 'remote'"); k3.wait_for_timeout(300); ok('a child device cannot open the remote', k3.evaluate("!document.getElementById('remote').classList.contains('on')"))
    sv.evaluate("location.hash = 'journey'"); sv.wait_for_function("AgiosRelay.authed", timeout=8000)
    s2.click('#goRemote'); s2.wait_for_function("AgiosRelay.authed", timeout=8000); s2.wait_for_timeout(400)
    ok('before the Liturgy the remote says Not started yet and offers Start', s2.inner_text('#rmName') == 'Not started yet' and s2.inner_text('#rmNext') == 'Start the Liturgy', s2.inner_text('#rmName') + '|' + s2.inner_text('#rmNext'))
    s2.click('#rmNext'); k2.wait_for_function("AgiosJourney.idx === 0 && !AgiosJourney.waiting", timeout=5000); ok('Start the Liturgy takes the waiting children to stop 1', 'Stop 1 of' in s2.inner_text('#rmNum'), s2.inner_text('#rmNum'))
    s2.click('#rmNext'); k2.wait_for_function("AgiosJourney.idx === 1", timeout=5000); sv.wait_for_function("AgiosJourney.idx === 1", timeout=5000)
    ok('Next on the remote moves the children and the other servant', True)
    s2.click('#rmList [data-i="12"]'); k2.wait_for_function("AgiosJourney.idx === 12", timeout=5000); ok('tapping a stop in the list jumps everyone there', s2.evaluate("document.querySelector('#rmList [data-i=\"12\"]').getAttribute('aria-current')") == 'true')
    s2.click('#rmBack'); k2.wait_for_function("AgiosJourney.idx === 11", timeout=5000); ok('Back on the remote works', True)
    sv.evaluate("AgiosJourney.manual(9)"); s2.wait_for_function("AgiosRemote.idx === 9", timeout=5000); ok('when another servant taps, the remote shows it', '10 of' in s2.inner_text('#rmNum'), s2.inner_text('#rmNum'))
    s2.wait_for_timeout(600); st = s2.inner_text('#rmStatus'); ok('the remote shows devices following and how many servants', 'following' in st and '2 servants' in st, st)
    n0 = s2.evaluate("AgiosRelay.devices"); k4.evaluate("AgiosRelay.join('%s')" % code); k4.click('#go'); k4.wait_for_timeout(200); k4.evaluate(PICK); s2.wait_for_function("AgiosRelay.devices === %d" % (n0 + 1), timeout=8000)
    ok('the count goes up by itself when a device joins', True)
    s2.evaluate("AgiosRemote.nudgeMs = 300"); s2.wait_for_timeout(500); s2.evaluate("AgiosRemote.paint()"); ok('after a long time with no tap, the servant gets a gentle nudge', s2.evaluate("!document.getElementById('rmNudge').hidden"))
    s2.click('#rmNudge'); ok('tapping the nudge clears it, children saw nothing', s2.evaluate("document.getElementById('rmNudge').hidden") and k2.evaluate("AgiosJourney.idx") == 9)
    s2.evaluate("AgiosRemote.nudgeMs = 900000")
    s2.click('#rmMore'); s2.click('#rmSign'); s2.wait_for_timeout(200); ok('door sign opens from the remote, with a print button', s2.evaluate("!document.getElementById('qr').hidden && !!document.getElementById('qrPrint')")); s2.click('#qrClose')
    s2.click('#rmChild'); s2.wait_for_timeout(300); s2.evaluate(PICK); s2.wait_for_timeout(1200)
    s2.click('#jLock'); s2.wait_for_timeout(300); ok('on a servant device the grown-up area opens without a second PIN', s2.evaluate("!document.getElementById('gpPanel').hidden && document.getElementById('gpPin').hidden"))
    k2.click('#jLock'); k2.wait_for_timeout(300); ok('on a child device the grown-up area still asks for the PIN', k2.evaluate("document.getElementById('gpPanel').hidden")); k2.evaluate("AgiosGrown.close()"); s2.evaluate("AgiosGrown.close()")
    s2.evaluate("location.hash = ''"); k4.evaluate("location.hash = ''")
    # church language: the servant picks, the children's words follow
    import json as _json
    for pg_ in (sv, k1):
        pg_.evaluate("(() => { const en = AgiosJourney.langs[0]; AgiosJourney.langs.push({code: 'xx', name: 'Test', file: en.file, dir: 'rtl'}); })()")
    sv.evaluate("location.hash = 'journey'"); k1.evaluate("document.getElementById('eAgain').click()"); k1.wait_for_timeout(300); k1.click('#go'); k1.wait_for_function("AgiosRelay.up", timeout=8000); sv.wait_for_function("AgiosRelay.authed", timeout=8000)
    sv.evaluate("AgiosJourney.setLang('xx', 'device')"); k1.wait_for_function("AgiosJourney.lang === 'xx'", timeout=6000); ok('servant picks the church language, a child device follows it', k1.evaluate("document.getElementById('jName').dir") == 'rtl')
    # leave
    k2.evaluate("document.getElementById('lkLeave').click()"); k2.wait_for_timeout(300); ok('leaving the church link forgets the code', k2.evaluate("AgiosRelay.code()") is None)
    # link off: nothing shows
    off = device(); off.goto('http://localhost:8796/web/index.html?nomic=1'); off.wait_for_timeout(400)
    ok('with no relay set, the church link is hidden and off', off.evaluate("!AgiosRelay.enabled() && document.getElementById('sLink').hidden && document.getElementById('sChurch').hidden"))
    # nobody can make church links without end
    import urllib.request, urllib.error
    def make(c):
        try: return urllib.request.urlopen(urllib.request.Request('http://localhost:8797/room/%s/create' % c, data=b'{"pass":"111111"}', method='POST')).status
        except urllib.error.HTTPError as e: return e.code
    got = [make(c) for c in ('AAAAAA', 'BBBBBB', 'CCCCCC', 'DDDDDD')]
    ok('new church links are limited per day from one place', 429 in got and got[-1] == 429, got)
    ok('no page errors', not (sv.errs + k1.errs + k2.errs + off.errs), (sv.errs + k1.errs + k2.errs + off.errs)[:3])
    b.close()
finally:
  srv.terminate()
  try: relay_down(rel)
  except Exception: pass
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
