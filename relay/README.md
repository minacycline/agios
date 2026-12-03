# relay (church link)
One small room per church code. A servant's taps reach every child's device in that church.

- `src/worker.js`: the whole relay (Cloudflare Worker with one Durable Object per church).
- `wrangler.toml`: settings. Made for the Cloudflare Workers Free plan.
- What it keeps per church: the servant code (scrambled), and which stop the Liturgy is on. Nothing about any child.
- A child's device can only listen. Only a device with the servant code can move the room. 5 wrong servant codes lock the room's servant sign-in for 5 minutes.

## Try it on a computer
`npm install`, then `npx wrangler dev --local`. The checks are in `../tests/relay.py`.

## Put it on the internet (one time, needs Mina's Cloudflare login)
`npx wrangler deploy` (or connect this folder in the Cloudflare dashboard). Then put the address it gives into `../web/config.js` as `AGIOS_RELAY`.

## Not done yet
- Not on the internet yet. Tested only on one computer (2026-12-03).
- No limit on how many church rooms can be made. Real use per Liturgy has not been measured against the free daily limit.
