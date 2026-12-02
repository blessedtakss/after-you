# Baseline

What the checks gave on each release, newest first. The page check run compares against a tag itself, so these values are for reading a failure, not inputs to the run. After a new release is tagged, `checks/run-all.sh <tag>` prints the new values in its "Hashes" block.

## v0.6.0: five sound switches and a Quit button

Measured on 2 December 2026 with `checks/run-all.sh v0.5.2` on the working tree that was then committed and tagged v0.6.0 (the md5 of every game file at the end of the run is the tagged file's): `RUN-ALL: FAIL (5 of 16 checks failed, against v0.5.2, 481 s)`, as it must be. The page has new markup and new words (the Quit button), so the five parts that compare the page's markup or its sentences with a tag that has no such button report a difference, and the other eleven pass. The game files that differ from v0.5.2 are `index.html`, `app.js`, `words.js`, `sound.js`, `page-smoke.js` and `preview.html`.

**What differs from v0.5.2, all of it** (read from the run's own outputs):

- **Markup.** In every place and at every step (168 steps of the valley walk, 840 of every place's walk) the maps are the same, and the markup differs by the same four inserts and nothing else: the line `<p class="vh" id="quit-say" aria-live="polite"></p>` and the three buttons `quit-day`, `quit-leaving` and `quit-after`.
- **Sentences.** The valley's stream holds 361 more sentences, every one of them one of the Quit button's three (`Quit` 121 times, `Press again to quit` and its spoken line 120 times each); no sentence of v0.5.2 is gone. The words table differs only in its counts of functions exercised (118, was 115).
- **Unchanged:** the `harness.js` gate lines (12 PASS, sha256 `8039556e2f3d7e3d…`), every map fingerprint (`7a78d3e9`, `0e6f0738`) and the sheet drawings (103 drawings, fnv1a32 `035800f1`). The five switches add no markup to a page whose Sound button is not pressed: sound.js makes their row inside that button's first click.

| Part | v0.6.0 | v0.5.2 |
| --- | --- | --- |
| 3. The valley's sentence stream | fnv1a32 `c2e9f752` over 382,920 sentences | `6d84219b` over 382,559 |
| 5. The valley-only page | page `a2f6594e`, maps `7a78d3e9` | page `abf3fee6`, maps `7a78d3e9` |
| 6. The five-place valley walk | page `ea9aaf49`, maps `7a78d3e9` | page `c8f9bb5d`, maps `7a78d3e9` |
| 7. The words fingerprint over all places | fnv1a32 `b2a0455c` over 2,384,007 sentences | `5ac5fa25` over 2,381,819 |
| 12. Every place's walk | 840 steps, page `a1959c37`, maps `0e6f0738` | page `e95ec1c3`, maps `0e6f0738` |
| 9. Chooser, hash, store, restore, quit | 7 of 7 scenarios PASS; the new one, `quit`, holds 25 checks: one press arms the button and changes its words, a second at once (a double click) does nothing, a press elsewhere or losing the focus sets it back, a second press a moment later opens the Opening with the Life let go, nothing stored and the reload snapshot the Opening's; the same from Leaving and from the Afterwards; a Life lived through afterwards is stored as ever | 6 of 6 |
| 15. The motion and the sound | `MOTION-SOUND: PASS (7 sections, 107 checks, 0 failed; motion.js boots, sound.js boots) fnv1a32 3413e264`. One new check in "stubbed" (the five switches: where their row stands and when, each switch silencing its own kind alone, what is stored and read) and five new planted faults; all 31 planted faults caught. The page comparisons now leave out the switches' row with the Sound button | 101 checks, `fe14d010`, 26 planted |
| 1. `page-smoke.js` | `PAGE SMOKE: PASS` in 226 s; 346 page hooks found (the four new ones come with the Quit button); the five switches' labels and the Quit button's words are held to the sentence rules, and the page may now hold three live lines, the third the Quit button's | 342 hooks, two live lines |

Parts 2, 4, 8, 10, 11, 13, 14 and 16 pass as at v0.5.2. The v0.6.0 column is the baseline from this tag on: `checks/run-all.sh v0.6.0` is the run to make after a later change.

Seen in a real browser before the release (the Claude app's own browser pane, built on Chromium, on the local preview; no other browser was tried). **The switches:** none before the Sound button; after it, one row of five under Begin and Sound on the Opening, all ticked; Music switched off shows no tick and a dashed border, the store then holds `music`, and switched on again it holds an empty string; with the row showing, the Opening's last line ends at 789 px of an 800 px window at 1280 wide (the row is 61 px tall). **Quit:** in a day it stands at the end of the day's row, which keeps its height (28 px), and the day still fits a 1280 x 800 window without scrolling; one press makes it "Press again to quit" in a full border and fills its spoken line; a second press a second later opens the Opening with the 12 lives stored there untouched, sound still on and the switches back; no console message. At 320 px wide, "Day 1 of 12", a one-digit valley number, the Sound button and Quit keep to one line with no sideways scroll.

Not seen before the release: the switches' row in the Chronicle and Quit at Leaving and in the Afterwards (the checks hold them; no whole Life was played in the browser, so that no life would be added to the stored ones); the day's row at 320 px with a five-digit number, where Quit is expected to wrap onto a line of its own; Safari and a phone. Not heard by anyone: the build cannot hear, so that each switch silences its own kind is shown by the checks (the gains, the voices made and the files asked for), not by ear.

Measured again on 3 December 2026 on the tagged tree with `checks/run-all.sh v0.6.0`: `RUN-ALL: PASS (16 of 16 checks, against v0.6.0, 483 s)`, with the values of the v0.6.0 column above.

Seen after the release: the web address serves v0.6.0 (`version.txt` names the tag and commit bbda492), with `app.js`, `words.js` and `sound.js` byte for byte the tagged files, the Quit button's four nodes in its page, and `music/banks.mp4` as before. In the same browser, on the page there: no row of switches before the Sound button and one row of five, all on, after it; in a day the row is gone and Quit shows; one press makes it "Press again to quit" with its spoken line, and a second a second later opens the Opening with the life stored there and the sound setting untouched, nothing written for the switches, and no console message. The claude.ai link, published again with `index.html`, `app.js`, `words.js` and `sound.js` (its tenth version, 19 files), holds the three scripts as tagged and every other file as before, and its page loads. The switches and Quit were not tried inside the claude.ai frame.

## v0.5.2: the Banks' music

Measured on 2 December 2026 with `checks/run-all.sh v0.5.1` on the working tree that was then committed and tagged v0.5.2 (the md5 of every game file at the end of the run is the tagged file's): `RUN-ALL: PASS (16 of 16 checks, against v0.5.1, 474 s)`. The only game file that differs from v0.5.1 is `sound.js` (the Banks' entry in `TRACKS`); `music/banks.mp4` is new.

Every fingerprint the run compares at a ref is the same as at v0.5.1, and so the same as the tables below: the `harness.js` gate lines (12 PASS, sha256 `8039556e2f3d7e3d…`), the valley's sentence stream (fnv1a32 `6d84219b` over 382,559 sentences), the valley-only page (page `abf3fee6`, maps `7a78d3e9`), the five-place valley walk (page `c8f9bb5d`, 168 of 168 steps with the same markup and maps), the words fingerprint over all places (fnv1a32 `5ac5fa25` over 2,381,819 sentences), the sheet drawings (103 drawings, fnv1a32 `035800f1`) and every place's walk (840 steps, page `e95ec1c3`, maps `0e6f0738`). The music adds no markup. What has moved:

| Part | v0.5.2 |
| --- | --- |
| 15. The motion and the sound | `MOTION-SOUND: PASS (7 sections, 101 checks, 0 failed; motion.js boots, sound.js boots) fnv1a32 fe14d010` (v0.5.1: `88ab78d2`; the log names the registered files, now `music/banks.mp4` and `music/valley.mp4`). All 26 planted faults caught |
| 16. The music files | `ok banks music/banks.mp4: AAC 100.0 s, 2025607 bytes; -16.01 LUFS, true peak -4.11 dBTP, range 2.6 LU, loudest 3 s +1.7 dB; gainDb -16, played at -32.0 LUFS`, the valley's line as at v0.5.1, then `MUSIC FILES: PASS (2 registered (banks, valley); music/ holds nothing else, music/src/ ignored by git and nothing in it tracked)` |
| 1. `page-smoke.js` | `PAGE SMOKE: PASS` in 218 s; 342 page hooks found (v0.5.1: 340; the two new ones are the Banks' `src`, once as written in `sound.js` and once as `AYSound.tracks()` lists it) |

Seen in a real browser before the release (the Claude app's own browser pane, built on Chromium, on the local preview; no other browser was tried): with the Banks chosen and sound on, the page asked for `music/banks.mp4` once, 35 s after the Sound button, played it with no error to its end (100 s long as the browser reads it) and stopped; the console showed nothing. Not seen before the release: Safari, a phone, and the piece on the web address or inside the claude.ai frame. Not heard by anyone in the game: the build cannot hear, and what the piece is and is not, measured note by note, is in `docs/music/PROMPTS.md` ("The Banks").

Seen after the release: the web address serves v0.5.2 (`version.txt` names the tag and commit 2255b67), with `music/banks.mp4` and `sound.js` byte for byte the tagged files, the piece sent as `video/mp4` and answering part-of-file requests, and `music/valley.mp4` as before; in the same browser the page there, with the Banks chosen and sound on, asked for `music/banks.mp4` once, 33 s after the Sound button, and played it with no error. The claude.ai link, published again with the new `sound.js` and `music/banks.mp4` (its ninth version, 19 files), holds both as tagged and every other file as before, and its page loads. Whether the piece is heard in the Banks on that link is left for the owner to confirm: the build cannot hear, and did not try the piece inside the claude.ai frame.

## v0.5.1: the music in an `.mp4` file

Measured on 2 December 2026 with `checks/run-all.sh v0.5.0` on the working tree that was then committed and tagged v0.5.1 (the md5 of every game file at the end of the run is the tagged file's): `RUN-ALL: PASS (16 of 16 checks, against v0.5.0, 475 s)`. The game files that differ from v0.5.0 are `sound.js` (the slot's name rule and the valley's entry) and `page-smoke.js` (the same name rule).

Every fingerprint the run compares at a ref is the same as at v0.5.0, and so the same as the tables below. What has moved:

| Part | v0.5.1 |
| --- | --- |
| 15. The motion and the sound | `MOTION-SOUND: PASS (7 sections, 101 checks, 0 failed; motion.js boots, sound.js boots) fnv1a32 88ab78d2` (v0.5.0: `1f904458`; the log names the registered file, now `music/valley.mp4`). All 26 planted faults caught |
| 16. The music files | `ok valley music/valley.mp4: AAC 141.6 s, 2865756 bytes; -16.01 LUFS, true peak -4.92 dBTP, range 3.0 LU, loudest 3 s +2.1 dB; gainDb -16, played at -32.0 LUFS`, then `MUSIC FILES: PASS` |
| 1. `page-smoke.js` | `PAGE SMOKE: PASS` in 220 s; 340 page hooks found, as at v0.5.0 |

Seen before the release: in the local preview the page's own server sends `music/valley.mp4` as `video/mp4`, and the browser (the Claude app's browser pane, built on Chromium) loaded it as sound and played it, muted, for three seconds without an error. On a private test page on claude.ai, opened by the owner, the piece as an `.mp4` file loaded and played inside the claude.ai frame.

Seen after the release: the web address serves v0.5.1 (`version.txt` names the tag and commit 2bd76d3), with `music/valley.mp4` byte for byte the tagged file, sent as `video/mp4` and answering part-of-file requests; the old `music/valley.m4a` address is gone; the registered file loaded and played there, muted, for three seconds with no error. The claude.ai link, published again with the new `sound.js` and `music/valley.mp4`, loads and holds both files as tagged, and the owner confirmed by ear that the piece plays in the game there.

## v0.5.0: the valley's music

Measured on 2 December 2026 with `checks/run-all.sh v0.4.0` on the working tree that was then committed and tagged v0.5.0 (the md5 of every game file at the end of the run is the tagged file's): `RUN-ALL: PASS (16 of 16 checks, against v0.4.0, 476 s)`. The only game file that differs from v0.4.0 is `sound.js` (the valley's entry in `TRACKS`).

Every fingerprint the run compares at a ref is the same as at v0.4.0, and so the same as the tables below: the `harness.js` gate lines (12 PASS, sha256 `8039556e2f3d7e3d…`), the valley's sentence stream (fnv1a32 `6d84219b` over 382,559 sentences), the valley-only page (page `abf3fee6`, maps `7a78d3e9`), the five-place valley walk (page `c8f9bb5d`, 168 of 168 steps with the same markup and maps), the words fingerprint over all places (fnv1a32 `5ac5fa25` over 2,381,819 sentences), the sheet drawings (103 drawings, fnv1a32 `035800f1`) and every place's walk (840 steps, page `e95ec1c3`, maps `0e6f0738`). The music adds no markup.

What is new or has moved in this release:

| Part | v0.5.0 |
| --- | --- |
| 15. The motion and the sound | `MOTION-SOUND: PASS (7 sections, 101 checks, 0 failed; motion.js boots, sound.js boots) fnv1a32 1f904458` (v0.4.0: 89 checks, `006e45ae`). By section: loading 14, disabled 6, stubbed 35, twins 12, calendar 5, geometry 3, planted faults 26 (all 26 caught). The six new checks in "stubbed" and the six new planted faults are the music slot's. The log names the registered files and how each is heard, so this fingerprint moves whenever a piece is registered; and its count of cue voices (5,942) no longer includes the silent sources `sound.js` times its waits with, so it does not depend on where in a Life the music happened to be |
| 16. The music files (`page/music-files.py`, new) | `ok valley music/valley.m4a: AAC 141.6 s, 2865756 bytes; -16.01 LUFS, true peak -4.92 dBTP, range 3.0 LU, loudest 3 s +2.1 dB; gainDb -16, played at -32.0 LUFS`, then `MUSIC FILES: PASS (1 registered (valley); music/ holds nothing else, music/src/ ignored by git and nothing in it tracked)` |
| 1. `page-smoke.js` | `PAGE SMOKE: PASS` in 222 s; 340 page hooks found (v0.4.0: 338; the two new ones are the registered entry's `src`, once as written in `sound.js` and once as `AYSound.tracks()` lists it) |

Seen in a real browser before the release (the Claude app's own browser pane, built on Chromium, on the local preview): with sound on in the valley the page asked for `music/valley.m4a` once, about half a minute after the Sound button, played it with no error (141.65 s long as the browser reads it) and kept it playing from the Opening into day 1; the output peaked at about -21 dBFS with the bed and the music together. Not seen before the release: Safari, a phone, a slow connection, and the piece inside the claude.ai frame.

Seen after the release: the web address serves v0.5.0 (`version.txt` names the tag and commit 7242c84), with `music/valley.m4a` byte for byte the tagged file, sent as `audio/mp4` and answering part-of-file requests; in the same browser the page there asked for it once, about half a minute after the Sound button, and played it with no error. The claude.ai link's host serves no `.m4a`, so that link carries v0.5.0 without the music file: the page loads and plays as before, the Sound button works, and no music comes.

## v0.4.0: the cover drawings

Measured on 29 November 2026 with `checks/run-all.sh v0.3.0` on the working tree that was then committed and tagged v0.4.0 (the md5 of every game file at the end of the run is the tagged file's): `RUN-ALL: PASS (15 of 15 checks, against v0.3.0, 477 s)`.

Every fingerprint the run compares at a ref is the same as at v0.3.0, and so the same as the tables below: the `harness.js` gate lines (12 PASS, sha256 `8039556e2f3d7e3d…`), the valley's sentence stream (fnv1a32 `6d84219b` over 382,559 sentences), the valley-only page (page `abf3fee6`, maps `7a78d3e9`), the five-place valley walk (page `c8f9bb5d`, 168 of 168 steps with the same markup and maps), the words fingerprint over all places (fnv1a32 `5ac5fa25` over 2,381,819 sentences), the sheet drawings (103 drawings, fnv1a32 `035800f1`), every place's walk (840 steps, page `e95ec1c3`, maps `0e6f0738`) and part 15 (89 checks, log fnv1a32 `006e45ae`). The covers are drawn by CSS alone, as a `::before` on the Opening's map figure, so no markup and no map changes.

What is new or has moved in this release:

| Part | v0.4.0 |
| --- | --- |
| 1. `page-smoke.js` | `PAGE SMOKE: PASS` in 223 s: 2,381,819 sentences checked, 4,849,132 engine fields read, 338 page hooks found (v0.3.0: 330; the eight new ones are the five cover rules and their `@supports`, forced-colors and print frames). New line: `Covers above the Opening's map: valley, banks, watch, bridges, saltmarket`. The check requires exactly one cover rule for every place, each `covers/<place>.webp`, 1440 x 480 with alpha and at most 80 KB |
| The cover files | `covers/valley.webp` 67,006 bytes, `banks.webp` 41,278, `watch.webp` 29,190, `bridges.webp` 58,650, `saltmarket.webp` 38,496 (234,620 in all); `covers/og.jpg`, the link preview for the web address only, 1200 x 630, 165,402 bytes |
| 13. `preview.html` current | 4 of 4, rebuilt for the new CSS |

Seen in a real browser before the release: the five covers in light and dark at 1280 x 800, 1280 x 720 and 375 x 812; changing place changes the cover; no new scroll at 1280 x 800 and no change of height at 1280 x 720 when earlier lives are listed; nothing printed in their place. `tools/pages.sh` was tried in a throwaway clone with a test tag that was never pushed: it copies the five covers and `og.jpg`, adds the link-preview tags before `</head>` (the one difference from `preview.html`), and refuses to build when a cover is missing; built from an older tag it gives exactly what the `gh-pages` branch holds.

## v0.3.0: the motion and the sound

Measured on 27 November 2026 with `checks/run-all.sh v0.2.1` on the working tree that was then committed and tagged v0.3.0 (the md5 of every game file at the start and end of the run is the tagged file's): `RUN-ALL: PASS (15 of 15 checks, against v0.2.1, 477 s)`.

Every fingerprint the run compares at a ref is the same as at v0.2.1, and so the same as v0.2.0's in the tables below: the `harness.js` gate lines (12 PASS, sha256 `8039556e2f3d7e3d…`), the valley's sentence stream (fnv1a32 `6d84219b` over 382,559 sentences, identical line for line), the valley-only page (page `abf3fee6`, maps `7a78d3e9`), the five-place valley walk (page `c8f9bb5d`, maps `7a78d3e9`, 168 of 168 steps with the same markup and maps), the words fingerprint over all places (fnv1a32 `5ac5fa25` over 2,381,819 sentences, its table unchanged), the sheet drawings (5 places, 103 drawings, fnv1a32 `035800f1`) and every place's walk (5 places, 840 steps, page `e95ec1c3`, maps `0e6f0738`). The page never needs `motion.js` or `sound.js`: parts 6 and 12 load them as `index.html` does, and in their stand-in browser, which has no animation or audio, the modules decline to start; part 15 shows that a page whose modules do start has the same markup and maps at every step, apart from the modules' `.fx` layers and the Sound button.

What is new or has moved in this release:

| Part | v0.3.0 |
| --- | --- |
| 15. The motion and the sound (`page/motion-sound.js -- strict`, new) | `MOTION-SOUND: PASS (7 sections, 89 checks, 0 failed; motion.js boots, sound.js boots) fnv1a32 006e45ae`, 66.5 s. By section: loading 14, disabled 6, stubbed 29, twins 12, calendar 5, geometry 3, planted faults 20 (all 20 planted faults caught) |
| 1. `page-smoke.js` | `PAGE SMOKE: PASS` in 223 s: 2,381,819 sentences checked, 115 of 115 word functions exercised, 4,849,132 engine fields read, 330 page hooks found; with the new scans of the two modules (no theory word, every byte below 0x80) and of `app.js`'s cues |
| 8. The stand-in DOM | 28 of 28 configurations (v0.2.0: 27). The 28th, fxThrow, is the first again with modules that start and throw at every cue (896 cues thrown); it passes whole with the first's 341 clock reads |
| 11. Colour contrast | As at v0.2.0 (4 places, no pair lower than the valley's), and newly checked at the strongest dusk (`--dusk` `#1C2A3A` at 0.14 in light, `#05080D` at 1.5 x 0.14 in dark): no mark under 3:1; the lowest is `--field` on the dusk in the valley's light, 3.88 |
| 9, 13 | Six of six chooser, hash, store and restore scenarios; `preview.html` current in 4 of 4 places it is kept |

Seen in a real browser before the release (the matrix in section 7 of `docs/motion-sound/SPEC.md`): the Sound button keeps to the day's line at 320 px in the valley, the Banks and the Border and wraps flush with the edge in the Bridges and the Saltmarket, with no sideways scroll; the sound starts only from a click on it, its bed peaking at about -28.5 dBFS and a reveal at about -22.6 dBFS (the limit is -18); no console errors. Not seen here: a hidden browser pane throttles its frames, so the motion's self-downgrade rightly turns the loops off there, and the timing of the loops, a tab switched away during the first reveal, reduced motion turned on mid-Life, Safari, iOS and Android are left to a real device.

## v0.2.0

What the checks gave on v0.2.0, measured on 26 November 2026 on the working tree when its game files were exactly the tag's (`git diff --name-only v0.2.0` listed none).

### Page fingerprints (`checks/run-all.sh`, against v0.2.0)

| Fingerprint | v0.2.0 |
| --- | --- |
| The valley's sentence stream (`page/stream-words.js -- valley`) | fnv1a32 `6d84219b` over 382,559 sentences, identical line for line at the tag |
| The valley-only page and maps (`page/golden-page.js`: valley 48213, send unless left short, 168 steps at three window sizes) | page `abf3fee6`, maps `7a78d3e9` |
| — by window size | phone 400x800: page `48692bf0`, maps `a80b5f11`; laptop 1280x800: page `025ac673`, maps `f3d5aeae`; tall 1280x1100: page `2b13eb85`, maps `f3d5aeae` |
| The five-place valley walk (`page/stream-page.js`: the same walk with every place's files loaded) | page `c8f9bb5d`, maps `7a78d3e9`; 168 of 168 steps with the same markup and maps at the tag |
| — by window size | phone 400x800: page `28da0013`, maps `a80b5f11`; laptop 1280x800: page `cc441f42`, maps `f3d5aeae`; tall 1280x1100: page `9426ad5c`, maps `f3d5aeae` |
| The words fingerprint over all places (`page/golden-words.js`) | fnv1a32 `5ac5fa25` over 2,381,819 sentences (74,404,141 characters), 12,167 distinct sentence shapes |
| Every drawing of every place's sheet (`page/sheet-probe.js`: each map mode on the wide and compact sheets with fixed options, the dealing glyphs, the keys, the seal and the Banks' gauges) | 5 places, 103 drawings, fnv1a32 `035800f1`; every place `check []`, no `BAD`, every crossing hit |
| Every place's walk (`page/stream-page.js -- all steps`: one Life a place, seed 48213, send unless left short, 168 steps a place at three window sizes) | 5 places, 840 steps: page `e95ec1c3`, maps `0e6f0738`; every step's markup and maps the same at the tag |
| — by place | valley: page `c8f9bb5d`, maps `7a78d3e9` (the five-place valley walk's); banks: page `05efea8e`, maps `4f611df7`; watch: page `24812d89`, maps `21d20b35`; bridges: page `976cdf7d`, maps `0bce14a3`; saltmarket: page `2de5e910`, maps `d06a5a70` |
| `harness.js` gate lines (G1 to G10, X1, X2) | 12 lines, all PASS; sha256 of the twelve lines `8039556e2f3d7e3d0ab843bdd478e23b2cd7b0d368c5e3b2fb50946f24dde9ea` |

The valley-only page and the five-place walk hash the same Life; their page hashes differ because the five-place page carries the choice of places, and their maps agree. The valley's line in every place's walk is the five-place valley walk's. The other parts of the run passed as well: `page-smoke.js` (PAGE SMOKE: PASS, 218 to 223 s), the refusal of an unknown place, the stand-in DOM (27 of 27 configurations), the six chooser, hash, store and restore scenarios and the colour contrast (no pair lower than the valley's in four places). With twelve parts the whole run took 475 to 481 s in three runs, with the same values each time; with the sheet drawings compared and every place's walk added (thirteen parts) it took 476 s, with the same values for the parts it had before. With the `preview.html` check added (fourteen parts), and `words.js` writing its minus sign as the escape `'\u2212'` instead of the character itself (so the file is plain ASCII), the run took 475 s and gave every value above unchanged: the escape is the same string to the page.

Run against v0.1.0 instead (`checks/run-all.sh v0.1.0`), the same working tree fails exactly the six comparisons where the page has moved since the first version, and exits 1 (6 of 13 parts, 469 s): the valley's sentence stream (v0.1.0: fnv1a32 `20bddf72` over 362,279 sentences; v0.2.0's `page-smoke.js` plays more valley Lives), the valley-only page (v0.1.0 has no `places/valley.js` for it to load), the valley walk (v0.1.0: page `72a7c55d`, maps `7a78d3e9`: the maps have not moved; v0.2.0's page carries the choice of places), the words fingerprint (v0.1.0: `20bddf72` over 362,279 sentences, the valley alone), the sheet drawings (v0.1.0 has no `sheet.js`, so the probe draws nothing there: 103 drawings differ) and every place's walk (v0.1.0 walks the valley alone, with the same maps at all 168 steps and different markup at every step; the four new places are walked only here). The `harness.js` gate lines are the same at both tags.

### Engine checks

**Valley identity** (`checks/engine/run-identity.sh`): v0.1.0's `engine.js` against v0.2.0's, 472 Lives, 19,856 JSON comparisons (61.5 MB), 0 differ: `PASS  the valley is unchanged` (247 s).

**Design gates at the full counts** (`checks/engine/run-gates.sh full all`, the final ways of playing; seals on placelab's 40-seed band; the four places ran at once beside two other runs, which the times include):

| Place | Placelab's verdict | Reading | Honest kept (PG1) | Honest seal (PG2) | Time |
| --- | --- | --- | --- | --- | --- |
| banks | all 14 PASS | READ: PASS (PG10 and PG11 not read on a band) | 44.0% of 2000 | 20.0% of 40 | 346 s |
| watch | all 14 PASS | READ: PASS (PG10 and PG11 not read on a band) | 50.2% | 12.5% | 499 s |
| bridges | all 14 PASS | READ: PASS (PG10 and PG11 not read on a band) | 46.4% | 20.0% | 652 s |
| saltmarket | all 14 PASS | READ: PASS (PG10 and PG11 not read on a band) | 50.5% | 22.5% | 335 s |
| valley (the reference, `full valley`) | 12 PASS; PG10 and PG12 FAIL | READ: PASS (PG12 not applicable to the valley; PG10 and PG11 not read on a band) | 38.3% | 17.5% | 246 s |

The valley's PG10 fails as written with careful as its honest way, as the first gate run found (cold is sealed in 35.0% against careful's 17.5% on the band); PG12 compares every place with the valley, so the valley cannot pass it.

**Design gates at the smoke counts** (`checks/engine/run-gates.sh smoke`, 129 s): valley 11 of 14 (not PG4, PG10, PG12), banks 12 of 14 (not PG4, PG11), watch, bridges and saltmarket 13 of 14 (not PG4). PG4 needs at least 12 grid seeds and the smoke run has 3, so it cannot pass there; the smoke counts show that the lab runs, not the verdicts.

**The Banks with the seals pooled** (`checks/engine/run-gates.sh full banks --pool`, 894 s): all 14 PASS and `READ: PASS (14 gates read; PG10 and PG11 read on 200 pooled seeds)`. On the 200 seeds the honest peacemaker is sealed in 22.0% (44 of its 88 kept Lives), the selfish last 1, 2 and 3 days in 3.0%, 0.0% and 3.0%; the highest seal besides honest is `[1,1,0.5,1,1]` at 16.5% against a cap of 33.0%; no policy is over the ratio line, and eight are not judged for having fewer than 20 kept Lives. The other three places were not run pooled for this baseline (the Bridges' 57 policies take about 40 minutes).
