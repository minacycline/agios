/* Agios relay.
   One room per church code. Children's devices only listen to the room. Only a device that knows the
   servant code can move the room. The room keeps one tiny thing: which stop the Liturgy is on.
   No names, no accounts, no sound, no tracking. Nothing about a child is ever sent here. */
import { DurableObject } from 'cloudflare:workers';

const CODE = /^[A-HJ-NP-Z2-9]{4}$/;          // church code: 4 letters or digits, no look-alikes (no I, O, 0, 1)
const PASS = /^\d{4}$/;                       // servant code: 4 digits (5 wrong tries lock sign-in for 5 minutes)
const LANG = /^[a-z]{2,3}$/;                  // church language, like en, ar, cop
const MAX_STOP = 60, MAX_SOCKETS = 500, TRIES = 5, LOCK_MS = 5 * 60 * 1000;
const DAY = 24 * 60 * 60 * 1000;
const NEW_PER_PLACE = 3, NEW_PER_DAY = 300;   // new church links: at most 3 a day from one internet address, 300 a day in all
const KEEP_MS = 400 * DAY;                    // a church link nobody has used for this long is deleted
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Cache-Control': 'no-store' };
const json = (o, status) => new Response(JSON.stringify(o), { status: status || 200, headers: Object.assign({ 'Content-Type': 'application/json' }, cors) });

async function hash(code, pass) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('agios-relay:' + code + ':' + pass));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

export class Room extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    // "ping" is answered without waking the room, so quiet devices cost almost nothing.
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('ping', 'pong'));
  }
  async state() { return (await this.ctx.storage.get('state')) || { stop: -1, live: false, n: 0, at: 0 }; }

  async fetch(req) {
    const url = new URL(req.url), parts = url.pathname.split('/'), code = parts[2], what = parts[3];
    const have = await this.ctx.storage.get('pass');
    if (what === 'info') return json({ exists: !!have });
    if (what === 'create' && req.method === 'POST') {
      if (have) return json({ ok: false, why: 'taken' }, 409);
      let body = {}; try { body = await req.json(); } catch (e) {}
      if (!PASS.test(String(body.pass || ''))) return json({ ok: false, why: 'bad servant code' }, 400);
      await this.ctx.storage.put('pass', await hash(code, body.pass));
      await this.ctx.storage.put('state', { stop: -1, live: false, n: 0, at: Date.now() });
      await this.ctx.storage.setAlarm(Date.now() + KEEP_MS);
      return json({ ok: true });
    }
    if (what === 'ws') {
      if (req.headers.get('Upgrade') !== 'websocket') return json({ ok: false, why: 'websocket only' }, 426);
      if (!have) return json({ ok: false, why: 'no such church code' }, 404);
      if (this.ctx.getWebSockets().length >= MAX_SOCKETS) return json({ ok: false, why: 'room is full' }, 503);
      const pair = new WebSocketPair();
      this.ctx.acceptWebSocket(pair[1]);
      pair[1].serializeAttachment({ servant: false });
      pair[1].send(JSON.stringify(Object.assign({ t: 'state' }, await this.state())));
      this.tell();
      return new Response(null, { status: 101, webSocket: pair[0] });
    }
    return json({ ok: false, why: 'not found' }, 404);
  }

  // Tell every servant device how many devices are connected now (sending is free; children's devices are not told).
  tell(gone) {
    const all = this.ctx.getWebSockets().filter(w => w !== gone), who = all.map(w => { try { return (w.deserializeAttachment() || {}).servant; } catch (e) { return false; } });
    const text = JSON.stringify({ t: 'ack', devices: all.length, servants: who.filter(Boolean).length });
    all.forEach((w, i) => { if (who[i]) { try { w.send(text); } catch (e) {} } });
  }
  send(o, only) {
    const text = JSON.stringify(o);
    for (const ws of this.ctx.getWebSockets()) { if (only && ws !== only) continue; try { ws.send(text); } catch (e) {} }
  }

  async webSocketMessage(ws, raw) {
    let m; try { m = JSON.parse(typeof raw === 'string' ? raw : ''); } catch (e) { return; }
    if (!m || typeof m !== 'object') return;
    const who = ws.deserializeAttachment() || {};
    if (m.t === 'auth') {
      const lock = (await this.ctx.storage.get('lock')) || { n: 0, until: 0 };
      if (Date.now() < lock.until) return this.send({ t: 'auth', ok: false, why: 'wait' }, ws);
      const ok = PASS.test(String(m.pass || '')) && CODE.test(String(m.code || '')) && (await hash(m.code, m.pass)) === (await this.ctx.storage.get('pass'));
      if (!ok) { lock.n++; if (lock.n >= TRIES) { lock.n = 0; lock.until = Date.now() + LOCK_MS; } await this.ctx.storage.put('lock', lock); return this.send({ t: 'auth', ok: false, why: lock.until > Date.now() ? 'wait' : 'wrong' }, ws); }
      if (lock.n) await this.ctx.storage.put('lock', { n: 0, until: 0 });
      ws.serializeAttachment({ servant: true });
      this.send({ t: 'auth', ok: true, devices: this.ctx.getWebSockets().length }, ws);
      return this.tell();
    }
    if (!who.servant) return;                                  // children's devices can never move the room
    const s = await this.state();
    if (m.t === 'set' && Number.isInteger(m.stop) && m.stop >= 0 && m.stop <= MAX_STOP) {
      const next = { stop: m.stop, live: true, n: s.n + 1, at: Date.now(), lang: s.lang };
      await this.ctx.storage.put('state', next);
      if (!s.at || Date.now() - s.at > DAY) await this.ctx.storage.setAlarm(Date.now() + KEEP_MS);   // push the clean-up date forward, at most once a day
      this.send(Object.assign({ t: 'state' }, next));
      return this.tell();
    }
    if (m.t === 'end') {
      const next = { stop: s.stop, live: false, ended: true, n: s.n + 1, at: Date.now(), lang: s.lang };
      await this.ctx.storage.put('state', next);
      return this.send(Object.assign({ t: 'state' }, next));
    }
    if (m.t === 'lang' && LANG.test(String(m.lang || ''))) {   // the church's language; the stop does not change
      const next = Object.assign({}, s, { lang: m.lang, n: s.n + 1 });
      await this.ctx.storage.put('state', next);
      return this.send(Object.assign({ t: 'state' }, next));
    }
    if (m.t === 'count') return this.tell();
  }
  // Clean-up: a church link that nobody used for a very long time is removed, so old rooms do not pile up.
  async alarm() {
    const s = await this.state();
    if (Date.now() - (s.at || 0) < KEEP_MS - DAY) return this.ctx.storage.setAlarm((s.at || Date.now()) + KEEP_MS);
    for (const ws of this.ctx.getWebSockets()) { try { ws.close(1000, 'closed'); } catch (e) {} }
    await this.ctx.storage.deleteAll();
  }
  webSocketClose(ws, code) { try { ws.close(code === 1005 || code === 1006 ? 1000 : code, 'bye'); } catch (e) {} this.tell(ws); }
  webSocketError(ws) { try { ws.close(1011, 'error'); } catch (e) {} }
}

// A small counter that says yes at most "max" times per day. Used so nobody can make church links without end.
export class Gate extends DurableObject {
  async fetch(req) {
    const max = +new URL(req.url).searchParams.get('max') || 1, now = Date.now();
    let g = (await this.ctx.storage.get('g')) || { n: 0, start: now };
    if (now - g.start > DAY) g = { n: 0, start: now };
    if (g.n >= max) return json({ ok: false });
    g.n++; await this.ctx.storage.put('g', g); await this.ctx.storage.setAlarm(g.start + DAY + 60000);
    return json({ ok: true });
  }
  async alarm() { await this.ctx.storage.deleteAll(); }
}
const gate = (env, name, max) => env.GATE.get(env.GATE.idFromName(name)).fetch('https://gate/?max=' + max).then(r => r.json()).then(r => r.ok);

export default {
  async fetch(req, env) {
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    const url = new URL(req.url), parts = url.pathname.split('/');
    if (url.pathname === '/') return json({ ok: true, what: 'Agios relay' });
    if (parts[1] !== 'room' || !CODE.test(parts[2] || '')) return json({ ok: false, why: 'bad church code' }, 400);
    if (parts[3] === 'create' && req.method === 'POST') {
      // A code that is already taken is answered first, so a clash does not use up the day's allowance.
      const taken = await env.ROOM.get(env.ROOM.idFromName(parts[2])).fetch('https://room/room/' + parts[2] + '/info').then(r => r.json());
      if (taken.exists) return json({ ok: false, why: 'taken' }, 409);
      const place = req.headers.get('CF-Connecting-IP') || 'unknown';
      if (!(await gate(env, 'place:' + place, NEW_PER_PLACE)) || !(await gate(env, 'all', NEW_PER_DAY))) return json({ ok: false, why: 'limit' }, 429);
    }
    return env.ROOM.get(env.ROOM.idFromName(parts[2])).fetch(req);
  }
};
