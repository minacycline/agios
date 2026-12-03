/* Grown-up area. One 4 digit PIN opens both the servant controls and the Parents' page.
   The PIN is kept only on this device (scrambled). There is no account and nothing is sent anywhere.
   It is a child lock, not bank security: clearing the site's data in the browser removes it. */
(function () {
  const $ = id => document.getElementById(id), KEY = 'agiosPin', OPEN_FOR = 10 * 60 * 1000;   // stays open this long while a grown-up is using it
  let entry = '', first = '', mode = 'enter', until = 0, tries = 0, lockedUntil = 0, memPin = null;
  const read = () => { try { return localStorage.getItem(KEY); } catch (e) { return memPin; } };
  const write = v => { memPin = v; try { localStorage.setItem(KEY, v); } catch (e) { /* private mode: kept until the page closes */ } };
  async function scramble(pin) {
    try { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('agios:' + pin)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); }
    catch (e) { return 'plain:' + pin; }
  }
  const unlocked = () => Date.now() < until;
  function dots() { [...$('gpDots').children].forEach((d, i) => d.classList.toggle('on', i < entry.length)); }
  function ask(m, hint) { mode = m; entry = ''; dots(); $('gpHint').textContent = hint; $('gpPin').hidden = false; $('gpPanel').hidden = true; }
  function panel() { until = Date.now() + OPEN_FOR; $('gpPin').hidden = true; $('gpPanel').hidden = false; tab('Servant'); }
  function tab(name) {
    for (const n of ['Servant', 'Parents']) { $('tab' + n).setAttribute('aria-selected', n === name); $('pane' + n).hidden = n !== name; }
  }
  function open() {
    $('grown').hidden = false;
    if (unlocked()) return panel();
    if (window.AgiosRelay && window.AgiosRelay.leading()) { until = Date.now() + 5 * 60 * 1000; return panel(); }   // a servant's device already holds the servant code: no second PIN
    if (!read()) ask('set1', 'Choose a 4 digit PIN. Only grown-ups should know it.');
    else ask('enter', 'Type the grown-up PIN.');
  }
  function close() { $('grown').hidden = true; entry = ''; first = ''; until = 0; }   // closing locks it again
  async function done() {
    const pin = entry;
    if (mode === 'set1') { first = pin; return ask('set2', 'Type the same PIN one more time.'); }
    if (mode === 'set2') {
      if (pin !== first) return ask('set1', 'Those two did not match. Choose a PIN again.');
      write(await scramble(pin)); tries = 0; return panel();
    }
    if (await scramble(pin) === read()) { tries = 0; return panel(); }
    tries++;
    if (tries >= 5) { lockedUntil = Date.now() + 30000; tries = 0; return ask('enter', 'Too many tries. Please wait half a minute.'); }
    ask('enter', tries >= 3 ? 'That is not the PIN. Forgot it? Clear this site\'s data in the browser settings, then choose a new one.' : 'That is not the PIN. Try again.');
  }
  function press(k) {
    if (Date.now() < lockedUntil) return;
    if (k === 'del') entry = entry.slice(0, -1); else if (entry.length < 4) entry += k;
    dots(); if (entry.length === 4) setTimeout(done, 120);
  }
  document.addEventListener('DOMContentLoaded', () => {
    $('gpPad').innerHTML = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', 'del'].map(k =>
      k === '' ? '<span></span>' : '<button type="button" data-k="' + k + '"' + (k === 'del' ? ' aria-label="Delete">&#9003;' : '>' + k) + '</button>').join('');
    $('gpPad').addEventListener('click', e => { const b = e.target.closest('button'); if (b) press(b.dataset.k); });
    $('jLock').addEventListener('click', open); $('gpCancel').addEventListener('click', close); $('gpClose').addEventListener('click', close);
    $('tabServant').addEventListener('click', () => tab('Servant')); $('tabParents').addEventListener('click', () => tab('Parents'));
    $('sPin').addEventListener('click', () => ask('set1', 'Choose a new 4 digit PIN.'));
    // Dim look for evening services. Remembered on this device until a grown-up turns it off.
    const dim = on => { document.documentElement.classList.toggle('dim', on); $('sDim').setAttribute('aria-pressed', on); $('sDim').textContent = on ? 'Dim is on (tap for bright)' : 'Dim the screen'; try { localStorage.setItem('agiosDim', on ? '1' : ''); } catch (e) {} };
    let wasDim = false; try { wasDim = localStorage.getItem('agiosDim') === '1'; } catch (e) {}
    dim(wasDim); $('sDim').addEventListener('click', () => dim(!document.documentElement.classList.contains('dim')));
    // TV mode: for one iPad shown on the TV. Hides the map button and makes the lock invisible
    // (it still works: tap the top left corner to come back here).
    const tv = on => { document.documentElement.classList.toggle('tv', on); $('sTV').setAttribute('aria-pressed', on); $('sTV').textContent = on ? 'TV mode is on (tap to turn off)' : 'TV mode'; try { localStorage.setItem('agiosTV', on ? '1' : ''); } catch (e) {} };
    let wasTV = false; try { wasTV = localStorage.getItem('agiosTV') === '1'; } catch (e) {}
    tv(wasTV); $('sTV').addEventListener('click', () => tv(!document.documentElement.classList.contains('tv')));
    $('gpPanel').addEventListener('click', () => { if (!$('grown').hidden) until = Date.now() + OPEN_FOR; });
  });
  window.AgiosGrown = { open, close, unlocked };
})();
