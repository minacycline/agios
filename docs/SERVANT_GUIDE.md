# Agios servant guide

For the servant or parent in charge of the devices. Version 0.19 (test version).

## Before the Liturgy
1. Open https://minacycline.github.io/agios/ on each device while it has internet. Do this once at home or on church Wi-Fi.
2. Tap "Hineni! Here I am", pick a guide, tap "Let's go!", and allow the microphone when asked.
3. Wait until the screen says "Listening for the Liturgy". The first time, the device downloads the hearing model. This can take a few minutes.
4. Put the device where it can hear the priest and deacon clearly.

## During the Liturgy
- Each device listens by itself. When it hears a part it knows, the guide walks along the road to that stop.
- If it is not sure, it stays where it is. It never goes backward by itself.
- Children cannot move the journey while it is listening. They can open the map to look.
- The small sound bars under the title move when the device hears sound.

## The grown-up area (lock button, top left)
The first time, you choose a 4 digit PIN. After that you type it each time.
- **Back / Next:** move this device one stop.
- **Start listening / Stop listening:** turn the hearing on or off. When it is off, the child gets arrows to move by hand.
- **Jump to a stop:** opens the map. Tap any stop to go there.
- **Go to the end screen:** shows "Glory be to God!".
- **Test report:** shows what the device heard and what it decided. Copy it and send it to Mina after a test.
- **Dim the screen:** makes the whole app darker for evening services. It stays that way on this device until you turn it off.
- **Change my guide:** the child picks a guide one time only. This opens the picker again and comes back to the same stop.
- **Reset this device:** forgets the child's guide and the church link, and goes back to the start. Use it on a shared iPad for the next child.
- **Change the PIN.**
- The **Parents** tab explains the app, the privacy promise and home tips.

Forgot the PIN? Clear this site's data in the browser settings, then choose a new one.

## If something goes wrong
- **It says "Tap the screen one time":** tap anywhere. Phones need one tap before they let a page listen.
- **Arrows appear by themselves:** the hearing could not start (no microphone permission, or no internet the first time). The child can follow by hand. It tries again quietly by itself (after 45 seconds, up to 12 tries), and the child keeps the arrows and the place until it works.
- **It does not move:** it only knows spoken English phrases. Long sung hymns, Arabic and Coptic are not understood. Use Back and Next.
- **It went to the wrong stop:** use Jump to a stop, then please send Mina the Test report.

## What each stop's picture is
1 bread with a cross, 2 hands together, 3 letter page, 4 envelope, 5 boat, 6 book with a star, 7 three crosses, 8 open book with a cross, 9 speech bubble, 10 globe, 11 shield with a cross, 12 olive branch, 13 heart with an arrow up, 14 bread and cup, 15 rays coming down, 16 candle, 17 broken bread, 18 cross, 19 chalice, 20 open door.

## Servant remote (when the church link is switched on)
This is the one screen a servant needs on Sunday. It shows on the first screen of any device that holds the servant code.
- **Start the Liturgy**, then one big **Next** for each stop. **Back one stop** if you went too far.
- The list shows every stop. Tap one to jump everyone there (for example when Abouna skips a part).
- The top line shows how many devices are following and how many servants are connected. Two or more servants can use the remote at the same time. Each sees the other's taps.
- If nobody taps for 15 minutes, the remote asks "Still on this stop?". Only servants see it.
- **More** has: Door sign for families (QR code, with Print), Copy the family link, See what the children see, End the Liturgy for everyone (tap twice).
- On a servant's device the grown-up area opens without the PIN, because the device already holds the servant code.
- The first time a family opens the app it asks one time if they want to join a church. "Not now" is remembered.

## Church link (when it is switched on)
- One servant's taps move every device in the same church. No hearing is needed, so Coptic, Arabic and English all work the same.
- **Start a church link** (grown-up area): choose a 6 number servant code. The app shows a 6 letter church code.
- **Show the code for families:** a big QR code on your screen. A parent scans it with the phone camera and the child's device is joined. The church code is shown in letters under it too.
- **Copy the family link:** send it to the families. Opening it one time joins that device to your church.
- Families can also tap **Join your church** on the first screen and type the church code. No PIN is needed for that, because a child's device can only follow.
- **Join a church link:** type the church code. Add the servant code only on a servant's device.
- Children's devices show "Waiting for the Liturgy" until a servant taps Next, Back, Jump or "Send this stop to everyone".
- A child's device cannot move the church. Only a device with the servant code can.
- If the link drops, the child gets the arrows after about 12 seconds. It reconnects by itself and follows again.
- Every device needs internet for the link (Wi-Fi or cellular).
- **Language of the words:** shows in the grown-up area when there is more than one language. On a servant's device it sets the language for the whole church. On a family's device it sets only that device. Only English exists so far.
- New church links are limited: 3 a day from one place.
- "Go to the end screen" on the servant's device sends every child to the end screen.

## Known limits (2026-12-02)
- Tested only on a Windows mini PC in Chrome with a sound file fed in. Not yet tested with a real microphone, on an iPhone or iPad, or in a church.
- Church link (one servant moves every device): built and tested on one computer with a local relay (tests/relay.py, 23 checks pass, 2026-12-03). NOT yet switched on: the relay is not on the internet yet, so the Church link box stays hidden. Not tested on real phones or a real network.
- No voice yet. The app is silent.
