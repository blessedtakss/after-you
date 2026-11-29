# Cover pictures: the Midjourney prompts

Written 2026-11-28, for the covers agreed after v0.3.0: one still drawing per place on the Opening, and one link-preview image for the web address. The prompts were reviewed from three sides (the page's rules, Midjourney V8.2's behaviour, and each place's own look and the crops) and revised.

## How the covers will look on the page

- **One black-ink drawing per place, not a colour painting.** The page turns each drawing into a stencil and paints it in the map's own quiet ink (`--ink-soft`): slate on the light sheet, pale blue-grey on the dark one. One file therefore follows light and dark mode, sits on the same gridded paper as the map, and uses no colour that means something on the map (saffron is yours, green a hand sent, madder the holdings). A colour painting would glare on the dark sheet and drift from the map's colours, and Midjourney does not hold hex colours.
- **Where:** directly above the Opening's map. On a phone that is under Begin and the Sound button, so nothing above Begin moves. On a laptop it heads the right-hand column beside the place tabs, so choosing a tab visibly changes it.
- **Shape:** made at 3:1 and kept at 1440x480. The page shows the whole 3:1 picture from 640 px wide, crops its sides to 5:2 on a phone (the middle 83% of the width), and crops its top and bottom to 4:1 on a short laptop screen (the middle 75% of the height; 5:1, the middle 60%, if no new scroll is wanted). **Keep everything that matters in the middle 83% of the width and the middle 60% of the height**; the outer bands should hold only sky, water or ground that can be cut, and the drawing should fade to white before it reaches any edge.
- **Line weight:** the picture is at most 608 css px wide, so hairlines and stipple dots grey out. The prompts ask for open lines of medium weight, parallel hatching with white between the lines, every shape left open, and plenty of white.
- **No words, no people.** No lettering of any kind (Midjourney's text is nonsense and every number on screen must come from the game), and no figures, so no gesture can read as giving, refusing or waiting.

## What the pictures must not show

The covers follow the page's rules, so the prompts leave all of these out, and each `--no` list adds only the few that the place's landscape tends to bring in uninvited:

- anything that frames the game as a contest: chess or checkered boards, handshakes, daggers, dice, coins tossed, cards, scales, prisoners, bars, cages, chains, or a four-square composition that reads as a table of outcomes;
- anything that says whether a missing act was luck or a choice. That means each place's agent of luck (the valley: mist or flood at the ford; the Banks: a turning tide race; the Border: a watchman, or a shadowy figure at the line; the Bridges: a balking mule; the Saltmarket: a stall boy), and each place's one fixed image for a missing act, which is the same for luck and choice and stays off the covers (the Banks: a net lying in the water; the Border: a fire or beacon on a tower; the Bridges: a cart on or just before a bridge; the Saltmarket: a slashed price tag). Also no figure turning away, no broken cart, and no dwelling singled out by storm, shadow or ruin;
- rain, storms, lightning, fog on water, night, lit lamps, or long dramatic shadows (no rain falls anywhere in the game, and the Border's light never deepens);
- one dwelling richer or poorer than the rest, triumph, medals, seals or anything that judges;
- a path, road or figure joining two dwellings (on the map those lines are the ties and the hands);
- each other place's motifs, so each place stays itself, and any water at the Border or the Saltmarket.

## Settings for the whole set

- **Version pinned:** `--v 8.2` (the default since 24 July 2026). V9 is expected within weeks and changes how style references work, so make all six images in one sitting on 8.2.
- **Personalization off** (or one fixed `--p` code for every image), so your profile does not pull the colours or style.
- **The same ending on every prompt:** `--v 8.2 --raw --s 75 --c 0 --exp 0` and the same `--no` core. If the lines come out too stiff, try `--s 150` on the first picture and keep whichever you choose for all six.
- **The same words on every prompt:** each prompt is one subject sentence, then the style sentence, which is identical in all six, then (in the five covers) the composition sentence, identical in all five. Only the subject sentence and the last few `--no` words change.
- **Set consistency:** make the valley first. When one valley drawing is right, open that single image and use its direct file address as the style reference for the other five: add `--sref https://cdn.midjourney.com/<job-id>/0_0.png --sw 150` with that image's own address (a link to the job page, or to a grid of four, does not work), or drag that one image into the Style Reference slot on the web. Raise `--sw` toward 300 only if the style drifts, and then check the Border and the Saltmarket for any water creeping in from the valley's river.
- **Size:** standard (SD) at 3:1 is about 1.7k px wide, enough for 1440x480. Download the PNG from midjourney.com, not from Discord.
- **Privacy:** below the Pro plan, images and their prompts are public on midjourney.com and can be remixed. These prompts hold nothing personal.
- **Terms:** you own the images you make; Midjourney asks that their source is not misrepresented, so the README will say the covers were made with Midjourney. Its terms also forbid automated tools for making images, so paste the prompts in yourself rather than having a script or an assistant drive the site.
- **Length:** each cover prompt is about 180 words. If Midjourney shortens one or calls it too long, drop the composition sentence first and keep the style sentence whole.

The style sentence, in all six:

```text
Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height.
```

The composition sentence, in the five covers:

```text
A low wide panorama, the horizon a little above the middle, the main features strung from side to side across the middle band, only plain ground or water below and open sky above.
```

The `--no` core, in all six:

```text
--no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people
```

## The six prompts

### 1. The valley (make this one first)

```text
A wide river valley at harvest: a slow wide river swinging in one broad bend through the middle of the picture from left to right, its loop arching away from us, the river open and clear, striped fields of standing grain and sheaves on both banks, many small farmhouses all alike standing far apart among the fields, a long low ridge across the distance with its crest drawn in faint broken lines under a thin haze, a few swallows just above the ridge. Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height. A low wide panorama, the horizon a little above the middle, the main features strung from side to side across the middle band, only plain ground or water below and open sky above. --ar 3:1 --v 8.2 --raw --s 75 --c 0 --exp 0 --no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people, border, path, road, track, bridge, cart, rain, storm
```

### 2. The Banks

```text
A sheltered cove on a calm day: many small single-masted fishing boats all alike, with plain unmarked hulls and sails neatly furled, resting at their moorings far apart in a loose ring on still water across the middle of the picture, the water of the cove open and clear, a short bare stone quay on the shore at one side, a low headland across the distance with its crest drawn in faint broken lines under a thin haze, a few gulls just above the headland. Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height. A low wide panorama, the horizon a little above the middle, the main features strung from side to side across the middle band, only plain ground or water below and open sky above. --ar 3:1 --v 8.2 --raw --s 75 --c 0 --exp 0 --no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people, border, net, cage, waves, storm, rain
```

### 3. The Border

```text
Open upland grassland in clear daylight: many slender stone watchtowers all alike and whole, with crenellated tops, each standing alone far apart on both sides of a gently curving row of small plain knee-high boundary stones set far apart in the grass, the towers spread across the middle of the picture and none rising above the far hills, a ridge of rounded hills across the distance with its crest drawn in faint broken lines under a thin haze, a few crows far off just above the hills. Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height. A low wide panorama, the horizon a little above the middle, the main features strung from side to side across the middle band, only plain ground or water below and open sky above. --ar 3:1 --v 8.2 --raw --s 75 --c 0 --exp 0 --no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people, fire, smoke, beacon, flag, night, ruin, shadows, wall, fence, river, water
```

### 4. The Bridges

```text
A small stream winding from side to side across the middle of rolling chalk downs in clear daylight, crossed by narrow single-arch humped stone bridges with low parapets, their decks bare and open and only open grass at either end; low cottages all alike with small empty yards, set well back from the stream and far from the bridges; the bare rounded downs beyond with their farthest crest drawn in faint broken lines under a thin haze, two skylarks just above the downs. Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height. A low wide panorama, the horizon a little above the middle, the main features strung from side to side across the middle band, only plain ground or water below and open sky above. --ar 3:1 --v 8.2 --raw --s 75 --c 0 --exp 0 --no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people, border, mule, horse, donkey, ox, cart, wagon, wheel, wheelbarrow, road, track, path, fence, rain, flood
```

Revised on 2026-11-29. The first prompt asked for a cart beside each cottage, and all four of its results put a cart or wagon on the road at a bridge's end, which is the Bridges' own picture of a missing act. The carts are gone from the prompt and added to the `--no` list, with fences (the results also ran fences along the roads). To keep a picture already chosen, open it in Midjourney's editor, brush over the cart and anything else that sits at a bridge's end, and submit with this prompt.

### 5. The Saltmarket

```text
A quiet market square, a few loosely drawn flagstones around the stalls and the rest of the paving left bare: many small salt stalls all alike and all open, with plain canvas awnings on thin poles, each with a low white heap of salt on its counter, spaced along a wide gently curving lane across the middle of the picture; a long low arcade of wide round arches across the far side, lightly drawn, its openings left mostly white, its roofline under a thin haze, a few pigeons just above the roofline. Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height. A low wide panorama, the horizon a little above the middle, the main features strung from side to side across the middle band, only plain ground or water below and open sky above. --ar 3:1 --v 8.2 --raw --s 75 --c 0 --exp 0 --no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people, figures, border, coins, scales, checkerboard, sign, tag, label, cart, wagon, fountain, river, water
```

### 6. The link preview (for the web address)

```text
A wide river valley at harvest, with the river's bend in the middle of the picture and open sky above: a slow wide river curving through the middle distance, the river open and clear, striped fields of standing grain and sheaves, many small farmhouses all alike, a few of them inside the middle half of the width and more only faintly hinted toward the sides, which thin out to bare white, a long low ridge beyond with its crest drawn in faint broken lines under a thin haze, a few swallows just above the ridge. Pen and ink landscape drawing in black ink on pure white, open confident lines of even medium weight, shading only by sparse parallel hatching with white between the lines, uncluttered linework, large calm areas of bare white, every shape left open in outline, the drawing fades to white well before every edge, wordless, even daylight, seen from a gentle height. --ar 40:21 --v 8.2 --raw --s 75 --c 0 --exp 0 --no text, letters, words, numbers, signature, watermark, logo, frame, cartouche, color, grey, wash, gradient, texture, parchment, sepia, silhouette, fog, people, border, path, road, track, bridge, cart, rain, storm
```

The link preview is shown beside the link in chats and on social sites, which cannot follow light or dark mode, so it is flattened onto the light sheet (paper `#F2F5F7`, the faint grid, the drawing in `#536579`) at 1200x630, with its subject inside the central 630x630 for square thumbnails. It is used only on the web address: the claude.ai link shows claude.ai's own preview, which the page cannot set.

## Choosing among the four results

Pick the drawing that:

1. keeps its subject inside the safe middle area and fades to white at the edges, with no birds or rooftops clipped at the top;
2. has no letters, signature, frame, ruled border line, map key or compass;
3. has no large solid black shapes (each becomes a slab of ink, and a pale slab in dark mode): look at windows, doorways, arch openings and hulls;
4. shows nothing from the list of what the pictures must not show: look especially for a cart on or near a bridge, a net in the water, smoke or a brazier on a tower, a wall joining towers, a track joining two dwellings, a checkered square, water at the Border or the Saltmarket, a lone figure;
5. reads at phone width: shrink it to about 370 px wide and check it is still clear;
6. agrees with the eight in the words beside it: either eight houses, boats, towers, yards or stalls, or a view where they cannot all be counted. Reject a clear count of any other number.

Leftover marks can be removed with Midjourney's editor (Vary Region or the Edit Model) or by cropping.

## After the pictures

Each chosen PNG goes unchanged into `tools/stencil.html`, a small local canvas page that cuts it to 3:1 from its middle, scales it to 1440x480, turns it into a stencil (black, with the ink as transparency) and saves it as `covers/<place>.webp`, aiming for 25 to 50 KB and at most 80 KB (KB here and below are 1024 bytes, as the tool counts them). The link preview goes through the same page, cut to 40:21, scaled to 1200x630 and flattened onto the light sheet. The keys are `valley`, `banks`, `watch` (the Border), `bridges` and `saltmarket`. The page gains one CSS block and no markup, so the page fingerprints stay as they are; `tools/pages.sh` learns to copy images named in CSS and, for the web address, to add the link-preview tags; `page-smoke.js` gains a check that every place has exactly one cover under the size cap; the claude.ai link's files map gains the five covers. That is the next version, published only when asked.

What was made, on 2026-11-29: `tools/stencil.html` cuts and scales each drawing and writes the stencil; with eight ink levels (the drawings' fine grey hatching is otherwise the bulk of each file) the covers came to 65 KB for the valley, 40 KB for the Banks, 29 KB for the Border, 38 KB for the Saltmarket and 57 KB for the Bridges, all made at white point 235, black point 70 and gamma 1 except the Bridges: its second drawing (made with the revised prompt) has finer, paler lines than the others and read faintly at laptop width, so its greys were darkened (white point 240, black point 140, gamma 1.6). The link preview is `covers/og.jpg` (JPEG at quality 0.92, 162 KB), not a PNG: as a PNG the dense drawing came to 825 KB, and some chat apps are reported to skip a preview picture above about 300 KB. Its drawing stopped in a straight cut along the bottom and at both sides, so it was made with wider fades there (white point 232, black point 60, the sides fading over 12% of the width and the bottom over 35% of the height). The originals are kept in `covers/src/`, which git ignores.
