# relay (church link)
One small room per church code. A servant's taps reach every child's device in that church.

- `src/worker.js`: the whole relay (Cloudflare Worker with one Durable Object per church).
- `wrangler.toml`: settings. Made for the Cloudflare Workers Free plan.
- What it keeps per church: the servant code (scrambled), and which stop the Liturgy is on. Nothing about any child.
- A child's device can only listen. Only a device with the servant code can move the room. 5 wrong servant codes lock the room's servant sign-in for 5 minutes. Church code: 4 letters or digits. Servant code: 4 digits (Mina chose 4 and 4 on 2026-12-03).

## Try it on a computer
`npm install`, then `npx wrangler dev --local`. The checks are in `../tests/relay.py`.

## Put it on the internet (one time, needs Mina's Cloudflare login)
`npx wrangler deploy` (or connect this folder in the Cloudflare dashboard). Then put the address it gives into `../web/config.js` as `AGIOS_RELAY`.

## Built for many churches
- New church links: at most 3 a day from one internet address and 300 a day in all (a `Gate` counter).
- A church link nobody has used for 400 days is deleted by itself.
- One room holds up to 500 devices.
- A device sends one small "ping" a minute so it notices a dead link.
- The servant can set the church's language; every device in the church gets it.
- Servant devices are told how many devices and servants are connected whenever someone joins, leaves or taps.

## Measured on one computer (2026-12-03, `node tests/load.js 450 40 10`)
- One church with 450 devices: a servant tap reached all 450 in under 70 ms.
- 40 churches of 10 devices, all servants tapping at the same moment: 400 of 400 reached, slowest 105 ms, no church got another church's stop.
- This is one computer with no real network. It says the code holds up. It does not say what Cloudflare will count or how phones on church Wi-Fi behave.

## Cloudflare free plan (read from Cloudflare's pricing page on 2026-12-03)
- 100,000 requests a day for Durable Objects. Making a connection is one request. Incoming messages count 20 to 1. Outgoing messages are free.
- Also daily limits on running time (13,000 GB-s) and rows written (100,000). Past a limit it stops with an error until 00:00 UTC. It does not bill.
- The page does not say plainly whether the one-a-minute pings count as requests. Real use must be measured online before promising a number of churches.

## Live
- On the internet since 2026-12-03 at https://agios-relay.minaypharmd.workers.dev (Mina's Cloudflare account, free plan). Cloudflare rebuilds it by itself from the `relay` folder on every change to the repo.
- That account also runs Mina's other church workers. They share the account's free daily limits.

## Not done yet
- Not yet tried at a real Liturgy or on real phones.
- Nothing stops one place from opening very many connections to a church code it knows.
