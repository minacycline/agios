# Agios privacy, in plain words

For parents. Last updated 2026-12-02 (version 0.19, a test version).

## What Agios never does
- No accounts, logins or names.
- No photos or camera.
- No ads, no tracking, no analytics.
- No scores, badges or records about your child.

## The microphone
Agios listens so it can tell which part of the Liturgy is happening.
- The sound is turned into words on the device itself.
- The sound is not recorded, not saved and not sent anywhere.
- The words are used to find the place, kept only in the device's memory, and gone when the page closes.
- A grown-up can open a "Test report" (behind the PIN) that shows the words it heard since the page opened. It stays on the device unless the grown-up copies it.
- "Practice at home" does not use the microphone at all.

## What is kept on the device
- The guide your child picked (clothes, skin tone and so on) is kept only on this device, so the child picks one time. It is never sent anywhere. "Reset this device" forgets it.
- Church link (only if your church turns it on): the device sends its church code to the relay so it can follow the servant. A servant's device also sends the servant code and the stop number. Nothing about your child is sent: no name, no sound, no guide choice. The relay keeps only the scrambled servant code and which stop the Liturgy is on.
- The grown-up PIN is kept on the device in scrambled form.
- The app's own files and the hearing model are kept so it can work with no internet.

## What goes over the internet
- The first time, the device downloads the app files from GitHub Pages, the hearing library from jsDelivr, and the hearing model from Hugging Face. Like any website visit, those companies' servers see the device's internet address when it asks for the files. Agios sends them nothing else.
- After that first time, Agios works with no internet. This was tested on 2026-12-02 in Chrome on a Windows PC with the internet blocked inside the app (the screens loaded and the hearing understood a test clip). It has not yet been tested on an iPhone or iPad with the internet off.

## Honest limits
- The PIN is a child lock, not strong security. Clearing the site's data in the browser removes it.
- This is a test version. The words children see are drafts until Abouna approves them.
- Agios has not been reviewed by a lawyer for children's privacy law (COPPA). It collects no personal data by design.
