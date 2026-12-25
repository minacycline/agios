import subprocess, sys, time, json, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = len(json.load(open(os.path.join(ROOT, 'content', 'sections.json')))['sections'])   # how many stops the journey has
CHROME = shutil.which('google-chrome') or shutil.which('chromium') or None
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8780', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
U = 'http://localhost:8780/web/index.html?voice=1'   # these tests also cover the listening (off for users since 0.31)
res = []
def ok(name, cond, extra=''): res.append(('PASS' if cond else 'FAIL') + '  ' + name + ('  ' + str(extra) if extra and not cond else ''))
J = "({hand: document.getElementById('journey').className, nav: !document.getElementById('jNav').hidden, fin: !document.getElementById('jFinish').hidden, name: document.getElementById('jName').textContent, idx: AgiosJourney.idx, waiting: AgiosJourney.waiting, map: !document.getElementById('jMap').hidden, grown: !document.getElementById('grown').hidden, hash: location.hash})"
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
    ctx = b.new_context(viewport={'width': 393, 'height': 852}, is_mobile=True, has_touch=True, permissions=['microphone'])
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    # ---- 1. practice at home ----
    pg.goto(U); pg.wait_for_timeout(500)
    pg.click('#goHome'); pg.wait_for_timeout(200); ok('home: goes to guide', pg.evaluate('location.hash') == '#guide')
    pg.click('#gGo'); pg.wait_for_timeout(600); s = pg.evaluate(J)
    ok('home: journey, arrows on, not listening', 'hand' in s['hand'] and s['nav'] and not s['waiting'] and s['idx'] == 0 and 'mic' not in s['hand'], s)
    pg.click('#jNext'); pg.wait_for_timeout(2300); s = pg.evaluate(J); ok('home: Next goes to stop 2 and map closes', s['idx'] == 1 and not s['map'], s)
    pg.click('#jBack'); pg.wait_for_timeout(2300); s = pg.evaluate(J); ok('home: Back goes to stop 1', s['idx'] == 0, s)
    ok('home: Back is off at stop 1', pg.evaluate("document.getElementById('jBack').disabled"))
    # rapid moves
    pg.evaluate("AgiosJourney.manual(3); AgiosJourney.manual(9); AgiosJourney.manual(5)"); pg.wait_for_timeout(2800); s = pg.evaluate(J)
    ok('rapid moves end on the last one, map closed', s['idx'] == 5 and not s['map'] and 'mv' in s['hand'], s)
    # rotate during travel
    pg.evaluate("AgiosJourney.manual(12)"); pg.wait_for_timeout(250); pg.set_viewport_size({'width': 852, 'height': 393}); pg.wait_for_timeout(2600); s = pg.evaluate(J)
    ok('turning the device during a move keeps the place', s['idx'] == 12 and not s['map'], s)
    pg.set_viewport_size({'width': 393, 'height': 852})
    # map: open, tap stop (allowed at home)
    pg.click('#jMapBtn'); pg.wait_for_timeout(300); ok('map opens', pg.evaluate(J)['map'])
    pg.evaluate("document.querySelector('.m-stop[data-i=\"15\"]').dispatchEvent(new MouseEvent('click', {bubbles: true}))"); pg.wait_for_timeout(200); named = pg.inner_text('#mPickName'); pg.click('#mGo'); pg.wait_for_timeout(2600); s = pg.evaluate(J)
    ok('home: tapping a stop on the map shows its name, Ride there goes there', s['idx'] == 15 and named.startswith('16. '), [s, named])
    # last stop: The end
    pg.evaluate("AgiosJourney.manual(" + str(N - 1) + ")"); pg.wait_for_timeout(2600); s = pg.evaluate(J)
    ok('last stop shows The end, Next is off', s['fin'] and pg.evaluate("document.getElementById('jNext').disabled"), s)
    pg.click('#jFinish'); pg.wait_for_timeout(300); ok('The end opens the end screen', pg.evaluate('location.hash') == '#end')
    pg.click('#eAgain'); pg.wait_for_timeout(300); ok('Start again returns to start, forgets the stop, keeps the guide', pg.evaluate("location.hash + '|' + localStorage.getItem('agiosGuideSet') + '|' + sessionStorage.getItem('agiosStop')") in ('|1|null', '#|1|null'))
    pg.click('#goHome'); pg.wait_for_timeout(500); s = pg.evaluate(J); ok('second time: no guide picker, straight to stop 1', s['hash'] == '#journey' and s['idx'] == 0, s)
    pg.evaluate("location.hash=''"); pg.wait_for_timeout(200)
    # ---- 2. PIN ----
    pg.click('#goHome'); pg.evaluate("location.hash === '#guide' && document.getElementById('gGo').click()"); pg.wait_for_timeout(500)
    pg.click('#jLock'); pg.wait_for_timeout(200)
    ok('first time asks to choose a PIN', 'Choose a 4 digit PIN' in pg.inner_text('#gpHint'))
    def pin(d):
      for c in d: pg.click(f'#gpPad button[data-k="{c}"]')
      pg.wait_for_timeout(350)
    pin('1234'); ok('asks to type it again', 'one more time' in pg.inner_text('#gpHint'))
    pin('1235'); ok('mismatch starts over', 'did not match' in pg.inner_text('#gpHint'))
    pin('1234'); pin('1234'); ok('PIN set opens the panel', pg.evaluate("!document.getElementById('gpPanel').hidden"))
    ok('PIN is not stored in plain form', '1234' not in (pg.evaluate("localStorage.getItem('agiosPin')") or ''))
    pg.click('#sNext'); pg.wait_for_timeout(2400); ok('servant Next moves', pg.evaluate('AgiosJourney.idx') == 1 and 'Stop 2 of ' + str(N) in pg.inner_text('#sWhere'), pg.inner_text('#sWhere'))
    pg.click('#tabParents'); ok('Parents page shows the verse', 'Train up a child' in pg.inner_text('#paneParents'))
    pg.click('#gpClose'); ok('panel closes', pg.evaluate("document.getElementById('grown').hidden"))
    pg.click('#jLock'); pg.wait_for_timeout(200); ok('closing locks it: asks for the PIN again', 'Type the grown-up PIN' in pg.inner_text('#gpHint')); pg.click('#gpCancel')
    pg.reload(); pg.wait_for_timeout(600); pg.click('#jLock'); pg.wait_for_timeout(200)
    ok('after reload it asks for the PIN', 'Type the grown-up PIN' in pg.inner_text('#gpHint'))
    pin('9999'); ok('wrong PIN is refused', 'not the PIN' in pg.inner_text('#gpHint') and pg.evaluate("document.getElementById('gpPanel').hidden"))
    pin('1234'); ok('right PIN opens', pg.evaluate("!document.getElementById('gpPanel').hidden"))
    pg.click('#sJump'); pg.wait_for_timeout(300); ok('Jump opens the map', pg.evaluate(J)['map'])
    pg.evaluate("document.querySelector('.m-stop[data-i=\"4\"]').dispatchEvent(new MouseEvent('click', {bubbles: true}))"); pg.wait_for_timeout(200); pg.click('#mGo'); pg.wait_for_timeout(2500); ok('servant jump goes to the tapped stop', pg.evaluate('AgiosJourney.idx') == 4)
    pg.click('#jLock'); pg.wait_for_timeout(200); pin('1234'); pg.click('#sFinish'); pg.wait_for_timeout(300); ok('servant can go to the end screen', pg.evaluate('location.hash') == '#end')
    pg.evaluate("location.hash=''"); pg.wait_for_timeout(300)
    # ---- 3. church mode: mic ok, hearing library cannot load here ----
    ctx.route('**/cdn.jsdelivr.net/**', lambda route: None)   # the download hangs, like very bad Wi-Fi
    pg.evaluate('AgiosListen.stallMs = 4000')
    pg.click('#go'); pg.wait_for_timeout(200); pg.evaluate("location.hash === '#guide' && document.getElementById('gGo').click()"); pg.wait_for_timeout(400); s = pg.evaluate(J)
    ok('church: starts in the listening look, no arrows', s['waiting'] and not s['nav'] and 'mic' in s['hand'], s)
    pg.click('#jMapBtn'); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('.m-stop[data-i=\"6\"]').dispatchEvent(new MouseEvent('click', {bubbles: true}))"); pg.wait_for_timeout(600); s = pg.evaluate(J)
    ok('church: a child tapping the map does NOT move the journey while it listens', s['waiting'] and s['map'] and s['idx'] != 6 and not pg.evaluate("document.getElementById('jMap').classList.contains('picked')"), s)
    pg.evaluate("AgiosJourney.closeMap()")
    for _ in range(40):
      pg.wait_for_timeout(500); s = pg.evaluate(J)
      if not s['waiting']: break
    ok('church: when the hearing cannot start, arrows come on (no stuck screen)', (not s['waiting']) and s['nav'] and 'hand' in s['hand'] and 'mic' not in s['hand'], s)
    pg.click('#jLock'); pg.wait_for_timeout(250); pin('1234'); note = pg.inner_text('#jNote'); ok('servant sees why', 'Could not listen' in note, note); pg.click('#gpClose')
    # ---- 4. leaving the journey while the hearing is getting ready ----
    pg.evaluate("location.hash=''"); pg.wait_for_timeout(200); pg.click('#go'); pg.evaluate("location.hash === '#guide' && document.getElementById('gGo').click()"); pg.wait_for_timeout(150); pg.evaluate("location.hash=''"); pg.wait_for_timeout(6000)
    ok('leaving while it gets ready: microphone is off', pg.evaluate("AgiosListen.on") == False)
    # ---- 5. first open with no internet for the content ----
    pg2 = ctx.new_page(); errs2 = []; pg2.on('pageerror', lambda e: errs2.append(str(e))); n = {'c': 0}
    def blk(route):
      n['c'] += 1
      route.abort() if n['c'] <= 1 else route.continue_()
    pg2.route('**/content/sections.json', blk)
    pg2.goto(U + '&nomic=1#journey'); pg2.wait_for_timeout(700)
    ok('content missing: calm message or kept copy, no crash', ('I need the internet one time' in pg2.inner_text('#jLine') or pg2.evaluate('AgiosJourney.sections.length') == N) and not errs2, errs2)
    pg2.wait_for_timeout(4800); ok('content comes back by itself', pg2.evaluate("AgiosJourney.sections.length") == N and 'Why We Come' in pg2.inner_text('#jName'))
    # ---- guide: change in Settings, reset forgets ----
    pg3 = ctx.new_page(); errs3 = []; pg3.on('pageerror', lambda e: errs3.append(str(e)))
    pg3.goto(U + '&nomic=1'); pg3.wait_for_timeout(400); pg3.click('#goHome'); pg3.wait_for_timeout(300)
    if pg3.evaluate("location.hash") == '#guide': pg3.click('#gGo'); pg3.wait_for_timeout(400)
    pg3.evaluate("AgiosJourney.manual(7)"); pg3.wait_for_timeout(2500)
    pg3.evaluate("AgiosGuide.edit()"); pg3.wait_for_timeout(300)
    ok('Settings: Change my guide opens the picker with Done', pg3.evaluate("location.hash") == '#guide' and pg3.inner_text('#gGo') == 'Done')
    pg3.evaluate("document.querySelector('.chip[data-key=mode][data-val=demi]').click()"); pg3.click('#gGo'); pg3.wait_for_timeout(500)
    ok('Settings: Done returns to the same stop with the new guide', pg3.evaluate("location.hash + AgiosJourney.idx + AgiosGuide.get().mode") == '#journey7demi', pg3.evaluate("location.hash + AgiosJourney.idx + AgiosGuide.get().mode"))
    pg3.reload(); pg3.wait_for_timeout(600); ok('guide is still there after closing and opening', pg3.evaluate("AgiosGuide.get().mode + AgiosGuide.chosen()") == 'demitrue')
    pg3.evaluate("document.getElementById('sReset').click()"); pg3.wait_for_timeout(300); pg3.click('#goHome'); pg3.wait_for_timeout(300)
    ok('Reset this device: the next child picks again', pg3.evaluate("location.hash + AgiosGuide.get().mode") == '#guideboth')
    pg3.evaluate("setTimeout(() => { throw new Error('test break') }, 0)"); pg3.wait_for_timeout(200)
    ok('safety net: a broken part shows the calm line', pg3.evaluate("!document.getElementById('oops').hidden"))
    # ---- Did you know? ----
    pg3.evaluate("localStorage.setItem('agiosGuideSet', '1'); sessionStorage.setItem('agiosMode', 'home'); location.hash = 'journey'"); pg3.wait_for_timeout(800)
    pg3.evaluate("AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.did_you_know))"); pg3.wait_for_timeout(2500)
    ok('Did you know: button shows on a stop that has a fact', pg3.evaluate("!document.getElementById('jDyk').hidden"))
    pg3.click('#jDyk'); pg3.wait_for_timeout(200)
    ok('Did you know: tapping opens the card with the fact', pg3.evaluate("!document.getElementById('jDykCard').hidden && document.getElementById('jDykText').textContent === AgiosJourney.sections[AgiosJourney.idx].did_you_know.text"))
    pg3.click('#jDykOk'); pg3.wait_for_timeout(200); ok('Did you know: OK closes it', pg3.evaluate("document.getElementById('jDykCard').hidden"))
    pg3.evaluate("AgiosJourney.manual(AgiosJourney.sections.findIndex((s, i) => i > 4 && !s.did_you_know))"); pg3.wait_for_timeout(2500); ok('Did you know: no button on a stop without a fact', pg3.evaluate("document.getElementById('jDyk').hidden"))
    ok('Did you know: every fact names its source (a Diocese page or a Bible verse)', pg3.evaluate("AgiosJourney.sections.every(s => !s.did_you_know || /Southern Diocese|King James Version/.test(s.did_you_know.source))"))
    pg3.evaluate("location.hash = ''"); pg3.wait_for_timeout(200)
    # ---- languages: a second language is one file plus one line in languages.json ----
    import json as _json
    stops = _json.load(open(os.path.join(ROOT, 'content', 'sections.json')))
    for x in stops['sections']: x['path_stop'] = 'XX ' + x['path_stop']
    c4 = b.new_context(viewport={'width': 393, 'height': 852}, is_mobile=True, has_touch=True)
    c4.route('**/content/languages.json', lambda r: r.fulfill(status=200, content_type='application/json', body=_json.dumps({'languages': [{'code': 'en', 'name': 'English', 'file': 'sections.json', 'dir': 'ltr'}, {'code': 'xx', 'name': 'Test', 'file': 'sections.xx.json', 'dir': 'rtl'}, {'code': 'zz', 'name': 'Broken', 'file': 'missing.json', 'dir': 'ltr'}]})))
    c4.route('**/content/sections.xx.json', lambda r: r.fulfill(status=200, content_type='application/json', body=_json.dumps(stops)))
    pg4 = c4.new_page(); errs4 = []; pg4.on('pageerror', lambda e: errs4.append(str(e)))
    pg4.goto(U + '&nomic=1'); pg4.wait_for_timeout(400); pg4.click('#goHome'); pg4.wait_for_timeout(300); pg4.evaluate("location.hash === '#guide' && document.getElementById('gGo').click()"); pg4.wait_for_timeout(500)
    ok('languages: picker shows when there is more than one', pg4.evaluate("!document.getElementById('sLang').hidden && document.querySelectorAll('#sLangBtns button').length") == 3)
    pg4.evaluate("AgiosJourney.manual(4)"); pg4.wait_for_timeout(2500); pg4.evaluate("document.querySelector('#sLangBtns [data-lang=xx]').click()"); pg4.wait_for_timeout(700)
    ok('languages: choosing one changes the words, keeps the stop, right-to-left works', pg4.evaluate("AgiosJourney.lang + '|' + AgiosJourney.idx + '|' + document.getElementById('jName').dir + '|' + document.getElementById('jName').textContent.slice(0, 3)") == 'xx|4|rtl|XX ', pg4.evaluate("AgiosJourney.lang + '|' + AgiosJourney.idx + '|' + document.getElementById('jName').dir + '|' + document.getElementById('jName').textContent.slice(0, 3)"))
    pg4.reload(); pg4.wait_for_timeout(700); ok('languages: the choice is remembered', pg4.evaluate("AgiosJourney.lang") == 'xx')
    pg4.evaluate("AgiosJourney.setLang('zz', 'device')"); pg4.wait_for_timeout(700); ok('languages: a broken language file changes nothing', pg4.evaluate("AgiosJourney.lang + AgiosJourney.sections.length") == 'xx' + str(N))
    ok('languages: with one language the picker is hidden', pg3.evaluate("document.getElementById('sLang').hidden"))
    ok('no page errors in all flows', not errs and not errs2 and errs3 == ['test break'] and not errs4, (errs + errs2 + errs3 + errs4)[:3])
    b.close()
finally: srv.terminate()
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
