# Easier ride and kid friendly (0.37, Mina 2026-12-24): big Next, fast Next inside one bus stop, "Stop 3 of 30",
# tap the map at home, stand/sit/kneel picture, Read to me (home only), the "Why We Come" opening, short lines.
import json, re, subprocess, sys, time, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'content', 'sections.json'))); S = D['sections']; N = len(S)
CHROME = shutil.which('google-chrome') or shutil.which('chromium') or None
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8791', '-d', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
res = []
def ok(n, c, x=''): res.append(('PASS' if c else 'FAIL') + '  ' + n + ('  ' + str(x) if x and not c else ''))
SAY = "window.__said = []; window.__cancel = 0; if (window.speechSynthesis) { speechSynthesis.speak = u => { window.__said.push(u.text); }; const c = speechSynthesis.cancel.bind(speechSynthesis); speechSynthesis.cancel = () => { window.__cancel++; try { c(); } catch (e) {} }; }"
try:
  words = {(s['id'], k): len(re.findall(r"[A-Za-z']+", s[k])) for s in S for k in ('kiro_line', 'demi_line')}
  long = {k: v for k, v in words.items() if v > 16}
  ok('no guide line is longer than 16 words', not long, long)
  ok('the ride opens with "Why We Come" and the Bible words (King James)', S[0]['id'] == 'why' and 'This do in remembrance of me' in S[0]['kiro_line'] and S[0]['approval'] == 'DRAFT' and 'King James Version' in S[0]['did_you_know']['source'], S[0]['id'])
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); errs = []
    pg = b.new_page(viewport={'width': 390, 'height': 760}); pg.on('pageerror', lambda e: errs.append(str(e))); pg.add_init_script(SAY)
    pg.goto('http://localhost:8791/web/index.html'); pg.evaluate("localStorage.setItem('agiosGuideSet','1'); localStorage.setItem('agiosAsked','1')")
    pg.click('#goHome'); pg.wait_for_timeout(4500)
    nx = pg.evaluate("(()=>{const e=document.getElementById('jNext'),r=e.getBoundingClientRect();return {w:r.width,h:r.height,t:e.textContent.trim()}})()")
    ok('Next is one wide button with the word Next', nx['t'] == 'Next' and nx['w'] >= 180 and nx['h'] >= 48, nx)
    ok('"Stop 1 of N" shows, with one bar per bus stop', pg.inner_text('#jCount') == 'Stop 1 of ' + str(N) and pg.evaluate("document.querySelectorAll('#jDots .seg').length") == len(D['stations']) and pg.evaluate("document.querySelectorAll('#jDots i').length") == N, pg.inner_text('#jCount'))
    t = time.time(); pg.click('#jNext'); pg.wait_for_timeout(150)
    quick = pg.evaluate("AgiosJourney.idx === 1 && document.getElementById('jMap').hidden")
    ok('Next inside the same bus stop opens at once (no map ride)', quick, round(time.time() - t, 2))
    last1 = max(i for i, s in enumerate(S) if s['station'] == 1)
    pg.evaluate(f'AgiosJourney.manual({last1})'); pg.wait_for_timeout(3200); pg.click('#jNext'); pg.wait_for_timeout(250)
    ok('Next into a new bus stop still shows the map ride', pg.evaluate("!document.getElementById('jMap').hidden"))
    pg.wait_for_timeout(3200); ok('...and lands on the first stop of bus stop 2', pg.evaluate('AgiosJourney.idx') == last1 + 1 and pg.inner_text('#jCount') == f'Stop {last1 + 2} of {N}')
    # posture picture on every stop
    bad = []
    for i, s in enumerate(S):
      pg.evaluate(f'AgiosJourney.manual({i})'); pg.wait_for_timeout(120)
      got = pg.evaluate("(()=>{const e=document.getElementById('jPosture');return e.hidden?'':e.textContent.trim()+'|'+(e.querySelector('svg')?1:0)})()")
      if got.lower() != s['posture'] + '|1': bad.append((s['id'], s['posture'], got))
    ok('every stop shows its stand, sit, kneel or bow picture', not bad, bad[:4]); pg.wait_for_timeout(3200)
    # tap the map at home
    pg.click('#jMapBtn'); pg.wait_for_timeout(600)
    hint = pg.evaluate("getComputedStyle(document.querySelector('.m-hint')).display !== 'none'")
    hit = pg.evaluate("[...document.querySelectorAll('#mRoad .m-stop')].map(g=>{const r=g.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]})")
    ok('map on an upright phone: every stop is at least 40 px wide and 44 px tall for a finger', min(w for w, h in hit) >= 40 and min(h for w, h in hit) >= 44, [min(w for w, h in hit), min(h for w, h in hit)])
    ok('map fits the screen (nothing cut off)', pg.evaluate("(()=>{const r=document.querySelector('#mRoad svg').getBoundingClientRect(), c=document.getElementById('mClose').getBoundingClientRect();return r.top>=0 && c.bottom<=innerHeight+1 && r.bottom<=c.top+1})()"))
    bx = pg.evaluate("(()=>{const r=document.querySelectorAll('#mRoad .m-stop')[12].getBoundingClientRect();return [r.x+r.width/2,r.y+3]})()"); pg.mouse.click(bx[0], bx[1]); pg.wait_for_timeout(250)
    named = pg.inner_text('#mPickName'); stay = pg.evaluate('AgiosJourney.idx') != 12 and pg.evaluate("!document.getElementById('jMap').hidden")
    ok('map at home: a tap shows the stop name first and does not ride yet', hint and stay and named == '13. ' + S[12]['path_stop'], [hint, stay, named])
    pg.click('#mGo'); pg.wait_for_timeout(3300); ok('...then "Ride there" rides to it', pg.evaluate('AgiosJourney.idx') == 12, pg.evaluate('AgiosJourney.idx'))
    pg.click('#jMapBtn'); pg.wait_for_timeout(500); pg.mouse.click(bx[0], bx[1]); pg.wait_for_timeout(200)
    bx2 = pg.evaluate("(()=>{const r=document.querySelectorAll('#mRoad .m-stop')[20].getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()"); pg.mouse.click(bx2[0], bx2[1]); pg.wait_for_timeout(200); pg.mouse.click(bx2[0], bx2[1]); pg.wait_for_timeout(3300)
    ok('a second tap on the same stop also rides there', pg.evaluate('AgiosJourney.idx') == 20, pg.evaluate('AgiosJourney.idx'))
    pg.evaluate('AgiosJourney.manual(12)'); pg.wait_for_timeout(3300)
    # read to me
    s12 = S[12]; ok('Read to me button shows at home', pg.evaluate("!document.getElementById('jRead').hidden && document.getElementById('jRead').getBoundingClientRect().width >= 44"))
    pg.evaluate("window.__said = []"); pg.click('#jRead'); pg.wait_for_timeout(200); said = pg.evaluate('window.__said')
    ok('Read to me reads the line on screen, Look up and Your turn', len(said) >= 3 and said[0] == pg.inner_text('#jLine') and s12['look_up'] in said[1] and (s12['think_about'] or s12['your_turn']) in said[2], said)
    on = pg.evaluate("document.getElementById('jRead').classList.contains('on')"); c0 = pg.evaluate('window.__cancel'); pg.click('#jNext'); pg.wait_for_timeout(300)
    ok('reading stops when the stop changes', on and pg.evaluate('window.__cancel') > c0 and not pg.evaluate("document.getElementById('jRead').classList.contains('on')"))
    pg.evaluate('AgiosJourney.manual(AgiosJourney.sections.findIndex(s => s.id === "offering"))'); pg.wait_for_timeout(3300)
    ok('tall phone: the empty room is used for bigger words, picture not smaller', pg.evaluate("(()=>{const J=document.getElementById('journey');const f=J.querySelector('.fm-frame').getBoundingClientRect();return J.classList.contains('roomy') && parseFloat(getComputedStyle(document.getElementById('jLine')).fontSize) >= 20 && f.width > 330})()"))
    pg.evaluate(f'AgiosJourney.manual({N - 1})'); pg.wait_for_timeout(3300)
    ok('last stop: "The end" takes the place of Next', pg.evaluate("document.getElementById('jNext').hidden && !document.getElementById('jFinish').hidden"))
    # 0.39: short screens. The map keeps finger sized stops and scrolls instead of shrinking.
    for vw, vh in ((844, 340), (667, 331), (375, 553)):
      m = b.new_page(viewport={'width': vw, 'height': vh}, has_touch=True); m.on('pageerror', lambda e: errs.append(str(e))); m.add_init_script(SAY)
      m.goto('http://localhost:8791/web/index.html'); m.evaluate("localStorage.setItem('agiosGuideSet','1'); localStorage.setItem('agiosAsked','1')"); m.click('#goHome'); m.wait_for_timeout(4500)
      m.evaluate('AgiosJourney.manual(27)'); m.wait_for_timeout(3300); m.click('#jMapBtn'); m.wait_for_timeout(600)
      hit = m.evaluate("[...document.querySelectorAll('#mRoad .m-stop')].map(g=>{const r=g.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]})")
      low = [min(w for w, h in hit), min(h for w, h in hit)]
      ok(f'{vw}x{vh}: every map stop is at least 40 px wide and 44 px tall', low[0] >= 40 and low[1] >= 44, low)
      SEE = "(i=>{const r=document.querySelectorAll('#mRoad .m-stop')[i].getBoundingClientRect(), v=document.getElementById('mRoad').getBoundingClientRect();return r.top+r.height/2>v.top && r.top+r.height/2<v.bottom})"
      ok(f'{vw}x{vh}: the map opens scrolled to where you are', m.evaluate(SEE + '(27)'))
      sc = m.evaluate("(()=>{const e=document.getElementById('mRoad');const a=getComputedStyle(e).overflowY;e.scrollTop=0;return [a, e.scrollHeight-e.clientHeight, e.scrollWidth-e.clientWidth]})()")
      ok(f'{vw}x{vh}: it scrolls up and down, never sideways', sc[0] == 'auto' and sc[1] > 0 and sc[2] <= 0, sc)
      pt = m.evaluate("(()=>{const r=document.querySelectorAll('#mRoad .m-stop')[2].getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()"); m.mouse.click(pt[0], pt[1]); m.wait_for_timeout(300)
      ok(f'{vw}x{vh}: the tapped stop, its name and Ride there are all on screen', m.evaluate(SEE + '(2)') and m.inner_text('#mPickName').startswith('3. ') and m.evaluate("(()=>{const g=document.getElementById('mGo').getBoundingClientRect(), c=document.getElementById('mClose').getBoundingClientRect();return g.height>=44 && g.bottom<=innerHeight && c.bottom<=innerHeight && g.top>=document.getElementById('mRoad').getBoundingClientRect().bottom-1})()"))
      m.click('#mGo'); m.wait_for_timeout(3600); ok(f'{vw}x{vh}: and it rides there', m.evaluate('AgiosJourney.idx') == 2)
      m.click('#jMapBtn'); m.wait_for_timeout(600); m.evaluate("document.getElementById('mRoad').scrollTop = 0")
      box = m.evaluate("(()=>{const r=document.getElementById('mRoad').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height*0.75]})()")
      cdp = m.context.new_cdp_session(m)
      def touch(t, y=0): cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if t == 'touchEnd' else [{'x': box[0], 'y': y}]})
      touch('touchStart', box[1])
      for k in range(1, 13): touch('touchMove', box[1] - k * 10); m.wait_for_timeout(30)
      touch('touchEnd'); m.wait_for_timeout(600)
      ok(f'{vw}x{vh}: a finger swipe scrolls the map and does not pick a stop', m.evaluate("document.getElementById('mRoad').scrollTop") > 20 and not m.evaluate("document.getElementById('jMap').classList.contains('picked')"), m.evaluate("document.getElementById('mRoad').scrollTop"))
      m.close()
    # church: calm, no reading
    ch = b.new_page(viewport={'width': 1180, 'height': 820}); ch.on('pageerror', lambda e: errs.append(str(e))); ch.add_init_script(SAY)
    ch.goto('http://localhost:8791/web/index.html'); ch.evaluate("localStorage.setItem('agiosGuideSet','1'); localStorage.setItem('agiosAsked','1')"); ch.click('#go'); ch.wait_for_timeout(5000)
    ok('church: no Read to me button and nothing is spoken', ch.evaluate("document.getElementById('jRead').hidden") and ch.evaluate('window.__said.length') == 0)
    ok('church: Next is wide and calm (not gold)', ch.evaluate("(()=>{const e=document.getElementById('jNext');return e.getBoundingClientRect().width>=180 && getComputedStyle(e).backgroundColor !== getComputedStyle(document.querySelector('.card.turn')).backgroundColor})()"))
    ok('no page errors', not errs, errs)
finally: srv.kill()
print('\n'.join(res)); print(sum(r.startswith('PASS') for r in res), 'of', len(res), 'passed')
sys.exit(0 if all(r.startswith('PASS') for r in res) else 1)
