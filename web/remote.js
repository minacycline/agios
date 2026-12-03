/* Servant remote: the one screen a servant needs on Sunday.
   A big Next, a Back, the list of stops, and how many devices are following.
   It only opens on a device that holds the servant code. Every tap goes to the whole church. */
(function () {
  const R = window.AgiosRelay, $ = id => document.getElementById(id);
  const FRESH = 6 * 60 * 60 * 1000, NUDGE = 15 * 60 * 1000;   // nudge: no tap for 15 minutes
  let on = false, idx = -1, live = false, changed = 0, tick = null, note = '', noteT = null;
  const stops = () => (window.AgiosJourney && window.AgiosJourney.sections) || [];
  const say = t => { note = t; clearTimeout(noteT); noteT = setTimeout(() => { note = ''; paint(); }, 5000); paint(); };

  function paint() {
    if (!on) return; const S = stops(), last = S.length - 1;
    $('rmChurch').textContent = 'Church ' + (R.code() || '');
    const kids = Math.max(0, R.devices - R.servants);
    $('rmStatus').textContent = note || (!R.up ? 'Not connected. Trying again. Your taps are sent as soon as it is back.' : !R.authed ? 'Checking the servant code...' :
      kids + (kids === 1 ? ' device following' : ' devices following') + (R.servants > 1 ? ', ' + R.servants + ' servants' : '') + '.');
    $('rmStatus').classList.toggle('bad', !note && !R.up);
    $('rmNum').textContent = live && S[idx] ? 'Stop ' + (idx + 1) + ' of ' + S.length : 'The children are waiting';
    $('rmName').textContent = live && S[idx] ? S[idx].path_stop : 'Not started yet';
    $('rmNext').textContent = !live ? 'Start the Liturgy' : idx >= last ? 'This is the last stop' : 'Next: ' + S[idx + 1].path_stop;
    $('rmNext').disabled = !S.length || (live && idx >= last); $('rmBack').disabled = !live || idx <= 0;
    if ($('rmList').children.length !== S.length) $('rmList').innerHTML = S.map((s, i) => '<li><button type="button" data-i="' + i + '"><i>' + (i + 1) + '</i><span></span></button></li>').join('');
    [...$('rmList').querySelectorAll('button')].forEach((b, i) => { b.lastChild.textContent = S[i].path_stop; b.setAttribute('aria-current', live && i === idx ? 'true' : 'false'); b.classList.toggle('done', live && i < idx); });
    $('rmNudge').hidden = !(live && idx < last && Date.now() - changed > API.nudgeMs);
  }
  function go(i) {
    const S = stops(); if (!S.length) return; i = Math.max(0, Math.min(S.length - 1, i));
    idx = i; live = true; changed = Date.now(); const sent = R.send(i);
    if (!sent) say('Not connected right now. It will be sent as soon as the link is back.'); else paint();
    const b = $('rmList').querySelector('[data-i="' + i + '"]'); if (b && b.scrollIntoView) b.scrollIntoView({ block: 'nearest' });
  }
  function open() {
    if (on) return paint(); on = true; idx = -1; live = false; changed = Date.now(); $('rmMoreBox').hidden = true; $('rmMore').setAttribute('aria-expanded', 'false'); paint();
    R.connect({
      up: paint, down: paint, ack: paint,
      auth: m => { if (!m.ok && !R.leading()) { location.hash = ''; return; } paint(); },
      state: m => {   // another servant tapped, or this is the first news after joining
        const fresh = Math.abs(Date.now() - m.at) < FRESH, was = idx;
        live = !!m.live && fresh && m.stop >= 0 && m.stop < stops().length; if (live) idx = m.stop;
        if (idx !== was) changed = Date.now();
        paint();
        if (idx !== was) { const b = $('rmList').querySelector('[aria-current="true"]'); if (b && b.scrollIntoView) b.scrollIntoView({ block: 'nearest' }); }
      }
    });
    tick = setInterval(paint, 20000);
  }
  function close() { if (!on) return; on = false; clearInterval(tick); clearTimeout(noteT); note = ''; R.disconnect(); }

  document.addEventListener('DOMContentLoaded', () => {
    $('rmNext').addEventListener('click', () => go(live ? idx + 1 : 0));
    $('rmBack').addEventListener('click', () => go(idx - 1));
    $('rmList').addEventListener('click', e => { const b = e.target.closest('button'); if (b) go(+b.dataset.i); });
    $('rmNudge').addEventListener('click', () => { changed = Date.now(); paint(); });
    $('rmHome').addEventListener('click', () => { location.hash = ''; });
    $('rmMore').addEventListener('click', () => { const box = $('rmMoreBox'); box.hidden = !box.hidden; $('rmMore').setAttribute('aria-expanded', String(!box.hidden)); });
    $('rmSign').addEventListener('click', () => window.AgiosShowQR());
    $('rmCopy').addEventListener('click', async () => { try { await navigator.clipboard.writeText(R.familyLink()); say('Family link copied. Send it to the families.'); } catch (e) { say(R.familyLink()); } });
    $('rmChild').addEventListener('click', () => { sessionStorage.setItem('agiosMode', 'church'); if (window.AgiosGuide.chosen()) { sessionStorage.setItem('agiosStop', Math.max(0, idx)); location.hash = 'journey'; } else location.hash = 'guide'; });
    $('rmEnd').addEventListener('click', () => { if ($('rmEnd').dataset.sure !== '1') { $('rmEnd').dataset.sure = '1'; $('rmEnd').textContent = 'Tap again to end it for everyone'; setTimeout(() => { $('rmEnd').dataset.sure = ''; $('rmEnd').textContent = 'End the Liturgy for everyone'; }, 4000); return; }
      R.end(); live = false; $('rmEnd').dataset.sure = ''; $('rmEnd').textContent = 'End the Liturgy for everyone'; say('The Liturgy is ended for everyone.'); });
  });
  const API = window.AgiosRemote = { open, close, paint, nudgeMs: NUDGE, get idx() { return idx; }, get live() { return live; } };
})();
