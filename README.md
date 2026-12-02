# After You

After You is a small browser game built on the iterated prisoner's dilemma, though it never says so on screen. You are one house of eight in a valley. For twelve days of harvest you decide, neighbour by neighbour, whether to send a hand or stay home; then you leave, and the valley runs on for thirty seasons without you. At the end the game counts two things: whether your store is enough for winter, and whether the valley is better or worse off for the ways you left.

The Opening offers five places, played the same way with their own rules and words: the valley, the Banks (boats sharing fishing banks that fill and fall), the Border (watchtowers that can stand down or keep watch), the Bridges (carters at bridges one cart wide) and the Saltmarket (stalls holding or cutting a guild price, where the town is better off when the ring breaks). The choice of places shows only when the page has more than one.

## Play it

Play it in a browser at **https://blessedtakss.github.io/after-you/**. That address serves the version last put on it, normally the newest tag (see [Versions](#versions)), and the address option described below works there too, for example https://blessedtakss.github.io/after-you/#bridges-4. Finished lives are kept in that browser only.

To run it from your own copy instead: the game is plain files with no build step. The commands below use Python 3 only as a local web server; any static web server and any port will do.

```bash
git clone https://github.com/blessedtakss/after-you
```

```bash
cd after-you
```

```bash
python3 -m http.server 8796 --bind 127.0.0.1
```

Then open http://127.0.0.1:8796/preview.html in a browser. Press Ctrl-C in the terminal to stop the server.

Open `preview.html`, not `index.html`. `index.html` is the same page without a document wrapper of its own (no doctype, character set or viewport declaration). It is the content-only page used by the hosting service that publishes the game, which supplies the wrapper itself. The bare address http://127.0.0.1:8796/ serves `index.html`, so keep `preview.html` in the address.

There is one URL option. Adding a place, a dash and a number, for example `preview.html#valley-7` or `preview.html#bridges-4`, chooses that place and fixes which of its lives is played when a life is begun from the opening screen. The place is the text before the first dash (`valley`, `banks`, `watch`, `bridges` or `saltmarket`, or the word the page letters it with, so `#border-3` is the Watch's life 3); anything else there leaves the whole option unread, and `#valley-` keeps its old meaning. The place alone, for example `preview.html#banks`, chooses that place with no life fixed. A seed made of letters, digits or dashes also works and is turned into a number. Without the option, the life is picked at random from 1 to 99999. Choosing a place on the opening screen writes that place alone into the address (`#banks`), in place of what was there and without a new history entry, so a reload opens the place in hand. At the end of a life, "Live this valley again" (each place words it its own way) replays the same life, "Live another life" picks a new one in the same place, and "Choose another place" returns to the Opening. There are no query-string options.

The three alternative looks open the same way, at `variants/a/preview.html`, `variants/b/preview.html` and `variants/c/preview.html`, and accept `#valley-<number>` only. Without it, looks A and C pick the valley at random from 10000 to 99999.

## What is in the folder

| Path | Role |
| --- | --- |
| `preview.html` | The file to open. It is `index.html` wrapped in a complete HTML document. |
| `index.html` | The page itself (styles, markup and its script tags) as content only, for the hosting service. |
| `engine.js` | The whole game model, every place's rules included (`AfterYou.PLACES`). No dependencies and no contact with the page. |
| `words.js` | The sentence functions the page shows, and the register of places; each function reads the words of the place in force. |
| `places/` | One file for each place (`valley.js`, `banks.js`, `watch.js`, `bridges.js`, `saltmarket.js`), loaded in play order: its words, its charter, its map decoration and its afterword. |
| `sheet.js` | The map drawing: the eight holdings, the sixteen ties and each place's barrier, far line, crossings and holdings, as SVG strings. |
| `app.js` | The page logic: the screens, the choice of places, the list of earlier lives, and reading the place and seed from the address. |
| `motion.js` | The motion over the maps: hands travelling along the ties, the light and the calendar of small life over the twelve days, the Afterwards as a time-lapse. It adds layers over the drawn maps, which stay as they are at rest, and moves the page's marks briefly; under reduced motion nothing moves (the light and weather are drawn still), and the page plays the same without it. |
| `sound.js` | The sound: the Sound button, a quiet bed for each place and short cues made in the browser with Web Audio, off until the reader presses the button; and the slot for one piece of music per place (`TRACKS`). The page plays the same without it. |
| `covers/` | The cover drawings above the Opening's map, one for each place (`<place>.webp`): black with the ink as transparency, so the page paints each in its own soft ink, light or dark. Also `og.jpg`, the picture a chat app or social site shows beside a link to the web address. The original drawings stay out of the repository (`covers/src/`, which git ignores). |
| `music/` | The music: one instrumental piece for each place that has one (`<place>.mp4`, an MP4 file holding AAC sound; so far the valley's and the Banks'), played quietly under the page once sound is on. The downloads the pieces were made from, and their scores, stay out of the repository (`music/src/`, which git ignores). |
| `page-smoke.js` | Check script. Plays 120 to 155 complete lives in each place the way the page would, calls every function in `words.js`, checks every sentence and each place's words against its rules. |
| `harness.js` | Check script. Plays many valleys with scripted ways of playing and prints measured numbers with one PASS or FAIL line for each of twelve checks (ten gates, G1 to G10, and two added later, X1 and X2). |
| `smoke.js` | An early 15-line script that plays valley 1 and prints raw engine data. It asserts nothing. |
| `variants/a/` | Alternative look A, "Tally stick": the harvest as a notched stick, with four house cards. |
| `variants/b/` | Alternative look B, a surveyor's sheet with a map of the valley. The main page grew from this one and is a later, larger revision of it. |
| `variants/c/` | Alternative look C, two banks and one ford: the neighbours on the far bank, your house on the near one. |
| `tools/pages.sh` | Puts a tagged version on the web address above, through the `gh-pages` branch: its `preview.html` as the front page and the files that page loads (the covers and any music `sound.js` registers among them), nothing else, plus the link-preview tags and `covers/og.jpg` when the tag has that picture. |
| `tools/stencil.html` | A local page (open it from the local server) that turns a black-ink drawing into a cover's stencil, or into the link-preview picture, and shows it as the page will. |
| `tools/music.py` | Turns a downloaded piece of music into the file the page plays: `make` cuts it to its sound, fades its two ends, sets its level to -16 LUFS and converts it to AAC with the Mac's own `afconvert`, and does nothing else to the sound; `look` shows what a sound file holds (its length, loudness, level over time and, for a WAV, the tags it carries). |

The variants are three alternative looks built for the valley alone. Each folder holds its own `index.html`, `preview.html`, `app.js`, `words.js` and `page-smoke.js`, plus a copy of the v0.1.0 `engine.js`. The top-level engine has since gained the four new places; it plays the valley exactly as the v0.1.0 engine does, so the variants are unchanged, but their engine copies are no longer the same file.

## Check it

The checks run in `jsc`, the JavaScript shell that ships with macOS. It is not on the PATH, so the commands give its full path. Node is not needed, and the scripts are not written for it. Run them from the repository folder, because they load their sibling files by relative path.

```bash
/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc page-smoke.js
```

This takes about three and a half minutes for the five places (its limit is 60 seconds a place). It prints a long transcript and ends with the line `PAGE SMOKE: PASS`. On a failure it stops with an error instead. `page-smoke.js -- banks` (or any place) checks one place alone, in under a minute.

```bash
/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc harness.js
```

This takes about two and a half minutes. Its last line reports the time against a stated limit of 180 seconds, which it prints but does not enforce. Among about 200 lines of measurements, the twelve check lines are the ones that begin with `PASS` or `FAIL` (G1 to G10, X1 and X2); one further line near the end times a full final count and carries its own PASS or FAIL. The script does not set its exit code from these lines, so read them rather than relying on it.

`smoke.js` still runs against this engine, in about a second, but it only prints raw engine data and checks nothing, so it is a demonstration and not a test. Its output contains spoilers, and so does the output of `harness.js`. Each variant has its own `page-smoke.js`, run the same way from inside that variant's folder; these took 24 to 35 seconds each and end with `PASS` (a and b) or `OK` (c). All of these checks passed on the v0.1.0 files.

## Checks

The `checks/` folder keeps the further checks that version 2 was built with, so that later changes can be held to them. `checks/run-all.sh` runs every page check on the working tree and compares the valley's sentences, its page and maps, the words of every place, every drawing of every place's map and a whole Life's page and maps in every place line for line against a tagged version (v0.2.0 unless another is named), checks that `preview.html` is `index.html` as the host wraps it (`python3 checks/page/preview.py --write` rebuilds it after a page change), holds `motion.js` and `sound.js` to their contract, and holds each music file that `sound.js` registers to what its slot needs (there, of the right length and size, untagged and at its level); it takes about eight minutes and ends with `RUN-ALL: PASS`. `checks/engine/` holds the proof that the engine still plays the valley exactly as v0.1.0 did and each place's design gates, and `checks/browser/` two tools to paste into the page in a browser. What each check proves, how to run it, how long it takes, what passing looks like and which to run after which kind of change are in [checks/README.md](checks/README.md); the design notes behind the places are in [docs/README.md](docs/README.md). The checks write their outputs to `checks/out/`, which git ignores.

## How it works, briefly

Underneath, the game is an iterated prisoner's dilemma among eight houses; the full model is set out in the header comment of `engine.js`, which contains spoilers. There are no dependencies and no build step: the page loads plain scripts in order, the model in `engine.js`, the sentence functions in `words.js`, one file of words for each place in `places/`, the map drawing in `sheet.js`, the motion in `motion.js`, the sound in `sound.js` and the page logic in `app.js`, which hands the two modules only what the page already shows and runs the same whether they are there or not.

The engine is deterministic. It never uses `Math.random` or the clock, and every draw is a pure function of the valley's seed and of where the draw sits (its purpose, the day or season, the houses and the future), so a valley number always replays the same way for the same choices.

The only thing the page loads from the network is a Google Fonts stylesheet (Barlow and Old Standard TT on the main page) and the font files it names, the cover drawing of the place in hand from the game's own folder, and, once a piece of music is registered (see below) and the reader has turned sound on, that file from the game's own folder; system fonts are declared as fallbacks, and the page code sends nothing anywhere. In the browser it keeps two `localStorage` entries. `after-you.lives.v1` holds the results of at most 60 finished games across the places (the place, its number, whether the house was kept, the store and the need, the mark, and whether the seal was earned), with no names, dates or choices; the Opening and the Chronicle list only the lives of the place in hand. `after-you.sound.v1` holds `on` or `off`, written each time the reader presses the Sound button; it never starts sound by itself, so sound starts only from the button, on every visit (`ARM_FROM_MEMORY` near the top of `sound.js` is the one-line alternative: set to `true`, a stored `on` starts sound at the reader's first tap or key on the page). Where storage is refused the button still works and nothing is remembered. The variants keep the v0.1.0 code: served from the same address as the main page they read the same entry and list every stored life as a valley, and when they store one they keep only the newest 20; look B also drops each entry's place, so the main page then lists those lives as the valley's. The Chronicle lists the newest 20 lives of the place in hand, as v0.1.0 did. When the page runs inside the hosting service it also gives that service's reload hook a snapshot of the game in progress so that a reload can resume it; on an ordinary web server the hook is absent and nothing is called.

Sound is off until the reader presses the Sound button, which `sound.js` adds beside each view's own controls only where the browser has Web Audio; until then no audio is set up at all, and a reload needs a new press. Each place also has a slot for one instrumental piece, and so far the valley and the Banks have one (`music/valley.mp4` and `music/banks.mp4`, see Music below): `TRACKS` near the top of `sound.js` maps each place (`valley`, `banks`, `watch`, `bridges`, `saltmarket`) to `null` or to an entry such as `{ src: 'music/valley.mp4', gainDb: -16, waitS: [20, 40], fadeInS: 6, fadeOutS: 8, maxS: 150, gapS: [45, 120] }` (only `src` is required; the rest default to these values). The file goes in a `music/` folder beside `index.html`, committed with the tag that publishes it, and `src` must name an `.mp3`, `.m4a` or `.mp4` file directly under `music/` whose name is lower-case letters, digits and dashes. In a place whose entry is `null` the page makes no media element and no request for music. A registered piece is requested only after sound is on, in the Opening, a day, Leaving or the Chronicle, and after a wait of `waitS` seconds; it is streamed rather than downloaded first, fades in over `fadeInS` seconds, fades out over `fadeOutS` seconds before it ends or before `maxS` seconds, rests for `gapS` seconds and plays again (never a hard loop), fades out over 3 seconds when the Afterwards begins, gives way to a new place's piece after a fresh wait, and stays off for the rest of the visit after an error or a stall. `tools/pages.sh` copies every registered file into the site and refuses to build when one is missing from the tag or its `src` breaks the rule above; with none registered it builds the site exactly as before. `checks/page/music-files.py` (part 16 of `checks/run-all.sh`) holds each registered file to the slot: an entry the page accepts, for a place there is; 90 to 150 seconds of AAC or MP3, 6 MB or less, no tags of any kind, and a loudness that the entry's `gainDb` brings to -32 LUFS (so a file at -16 LUFS needs no `gainDb`).

## Pictures

The cover drawings above the Opening's map and the link-preview picture were made with Midjourney, from the prompts in [docs/covers/PROMPTS.md](docs/covers/PROMPTS.md), and turned into stencils with `tools/stencil.html`; the page paints each in its own ink. The maps themselves are drawn by `sheet.js`, in code.

## Music

The valley's piece was made with Suno on 2 December 2026. It began as a score written for the game: a short tune for violin, viola and cello in D major, the key of the valley's own notes, over a held low D, kept at one level so that it says nothing about how a day went. Suno performed it in its own arrangement (the accompaniment came out as short notes where the score has long ones); of the takes it gave, one was kept. `tools/music.py` then faded its two ends, set its level and converted it to AAC; nothing was cut from it and nothing else was done to it. The download, with the content credentials Suno attaches, is kept out of the repository.

The Banks' piece was made the same day and the same way. Its score is for two cellos and a double bass in A dorian, the key of the Banks' own notes: a slow, plain tune high above three held notes (a low A and an open fifth), with nothing written in the range where the Banks' arrival notes sound. Of the two takes Suno gave, one was kept, and of that take the page plays only the 100 seconds from 0:30 to 2:10: its opening and its ending were not the score's and were cut away. Measured note by note, the part kept has the score's tune in held, joined notes and almost nothing in the arrival notes' range, but its low A is bowed afresh with a push about every eight seconds, and it begins on the tune, not on the low note alone. `tools/music.py` cut it, faded its two ends, set its level and converted it to AAC; nothing else was done to it.

What the pieces must not do, how they were asked for, what was made and what was measured are in [docs/music/PROMPTS.md](docs/music/PROMPTS.md). The other three places have no piece yet.

## Versions

v0.1.0 is the first playable slice, the valley alone, published 22 November 2026. v0.2.0 adds the four new places (the Banks, the Border, the Bridges and the Saltmarket) and was published on 26 November 2026. v0.2.1, the same day, writes the minus sign as a plain-text escape so negative numbers show correctly when the page is served without a declared encoding; nothing the page shows changes, and it is the link's third published version. It also keeps the checks (`checks/`) and the design notes (`docs/`). v0.3.0, published on 28 November 2026 as the link's fourth version, adds the motion and the sound (`motion.js` and `sound.js`): hands travel along the ties and your own Stay shows as a shut gate, the light and the weather turn over the twelve days, the Afterwards plays as a time-lapse, and a sound made in the browser plays once the Sound button is pressed; with reduced motion asked for, nothing moves. v0.4.0, published on 30 November 2026 as the link's fifth version, adds a cover drawing for each place above the Opening's map, painted in the page's own ink so it follows light and dark, and a link-preview picture for the web address. v0.5.0, published on 2 December 2026, adds the valley's music: one quiet instrumental piece that plays under the valley once sound is on (the other four places have none yet), with the tool that prepares such a piece and a check that holds its file. The music played at the web address. The claude.ai link carried v0.5.0 without the music file, because its host serves no `.m4a` files: the page was the same there and played no music (the link's seventh version; the sixth, sent with the file under another type, would not load and was replaced within minutes). v0.5.1, the same day, puts the same piece in a file named `.mp4`, a kind that host does serve, and lets the music slot take that name, so that the link can play the music as the web address does; nothing else changes. It is the link's eighth version, and the music plays there too. v0.5.2, the same day, adds the Banks' music: one quiet instrumental piece that plays under the Banks once sound is on, 100 seconds cut from one take (see Music above); the Border, the Bridges and the Saltmarket have none yet, and nothing else changes. It is the link's ninth version; the piece plays at the web address, and the link holds the same file. Each tag holds the game exactly as it was published.

The web address serves the `gh-pages` branch, which holds only the built site. After a new version's tag is pushed, `tools/pages.sh --push` builds the site from the newest `vX.Y.Z` tag and pushes it to that branch; without `--push` it only shows what it would put up and whether that differs from what is there. Naming a tag, as in `tools/pages.sh v0.2.0 --push`, puts that version up instead, for example to go back to it. Work on `main` that is not tagged never goes live, and the site's `version.txt` names the tag and commit it is serving. The alternative looks are not on the site: served from the same address they would share, and shorten, the main page's list of earlier lives.

## Licence

No licence has been chosen yet, so all rights are reserved for now. The music in `music/` is not code: a licence chosen later for the code will not cover those files unless it says so.
