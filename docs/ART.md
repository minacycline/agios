AGIOS PICTURES (THE FILM): HOW TO CHANGE THEM
=============================================
Each stop shows a picture from web/film/ with a moving camera. Nothing here needs a programmer.

Which picture each stop uses
- The list is at the top of web/film.js (FILMS). Each stop has one or more clips. A clip names a picture (art) and a camera path.
- 2026-12-09 new stops reuse pictures: back.svg (Your Ticket, Agpeya Hours), incense.svg (Vespers, Matins), paten.svg (Around the Altar, Blessed Bread), offering.svg (Choosing the Lamb, Gift Circle), haikal.svg (With the Angels), water.svg then sprinkle.svg (The Angel Flies Up), sprinkle.svg (Run and Tell). New drawings can replace any of these.
- Before 2026-12-09: offering.svg, incense.svg (Thanksgiving), reading.svg (Pauline, Catholic, Acts, Synaxarion), cymbals.svg (Trisagion), gospel.svg, sermon.svg, back.svg (Litanies, Commemoration), haikal.svg (Creed, Lift Up Your Hearts), altar.svg (Reconciliation, Holy Spirit), vessels.svg (Words of the Last Supper, Communion), fraction.svg, amen.svg (Confession), then paten.svg, water.svg and sprinkle.svg for the last stop.

To replace a picture with your own
1. Make it 4 wide by 3 tall (for example 1600 x 1200).
2. Use one of: .svg (a drawing, it can move by itself), .png .jpg .webp (a still drawing), .mp4 .webm (a finished animated clip, no sound).
3. Put the file in web/film/. If it has the same name as the old one (for example offering.svg), you are done.
4. If the name or type is different (for example offering.mp4), change that one name in web/film.js (art: 'offering.mp4') and in the FILES list in web/sw.js, so it is kept for offline use.

The camera
- cam: [seconds, x, y, width]. The picture is 400 units wide and 300 tall. [0, 0, 0, 400] is the whole picture. [4, 100, 50, 200] means: at second 4, show the area starting 100 from the left and 50 from the top, 200 wide (zoomed in 2 times).
- P is how many seconds one loop takes. The camera path repeats every P seconds.
- A stop marked keep_still in content/sections.json shows one still frame, using the first camera position.

Rules for every picture
- No drawings of Christ, the Theotokos or the saints. Icons are plain gold frames. No halo or ring behind the priest.
- Do not draw a real person's face.
- Calm: slow moves, nothing flashing.
- Abouna approves every picture before a child sees it.

How the current drawings are made
- The scripts are in tools/art/. Run: python3 tools/art/export_film.py (it writes web/film/*.svg). They are drafts.
