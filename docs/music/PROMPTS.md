# Music: the Suno prompts

Written 2026-12-01, for the music agreed after v0.4.0: one optional instrumental piece per place, made by you in Suno and played in the slot `sound.js` has had since v0.3.0 (`TRACKS`, every entry `null` when this was written). The valley's piece was made on 2026-12-02, by another route than the one planned here (a written score that Suno performed, instead of a worded prompt): "What was made", near the end, records it (and the Banks' piece, made the same day by the same route), and the prompts below are kept as written (but for three corrections made on 2026-12-02: each prompt's title is now described and not printed, and the line on when a piece starts and the end of step 11 were put right), because they still say what each of the other four places should sound like; but expect those places to need the valley's route too (a score, performed by Suno's v6-wild model through its connector), whatever the settings sections say. It follows the brief in `docs/motion-sound/SPEC.md` section 4.7, with two changes explained below: the Saltmarket's instruments and the file format. Two drafts were reviewed from three sides (the page's rules and its code, Suno's current behaviour, and the terms and the steps after download) and merged into this one. What it says about Suno was read on 2026-12-01 from Suno's own help pages, terms, pricing page, blog and release notes, and from dated guides and small tests by other people (listed at the end, with their addresses). Where those disagree, or Suno says nothing, the text says so and says what to check on screen.

The plan in one line: short Style prompts that name only the musicians, what each plays, the key, the tempo and the level; Suno's Instrumental switch on and the Lyrics box empty; one short Exclude list; the same settings for all five; and the length and the ending fixed after download.

## A few words used here

- **Home note:** the note a piece feels settled on (the first note of its key). Each place's cue sounds are built on one home note, and its music rests on the same one.
- **Middle C:** the C near the middle of a piano. **Range:** how high or low an instrument plays.
- **Legato:** notes joined smoothly, with no gap or accent between them. **Tremolo:** one note or chord repeated so fast that it blurs into one continuous sound. **Free time:** music with no felt beat, moving at its own pace.
- **BPM:** beats per minute.
- **Major, dorian:** two kinds of scale. Dorian is a minor scale with its sixth note raised by a half step, which keeps it calm rather than mournful.
- **Cents:** hundredths of a half step. A tuner shows how many cents a note is off.
- **LUFS:** how loud a recording sounds overall, averaged the way ears hear. The more negative, the quieter; a step of 10 dB sounds roughly half or twice as loud. **dBTP (true peak):** the highest point the sound wave reaches, measured between the samples too. **LU:** the spread between the quieter and the louder parts (the loudness range).
- **Ducking:** the page lowering the music for a moment while one of its own sounds plays.

## How the music will sound on the page

- **Off until the Sound button.** Nothing is requested until a piece is registered in `TRACKS` and the reader has turned sound on, on every visit. While a place has no piece, nothing at all happens for music there.
- **Where:** in the Opening, a day, Leaving and the Chronicle. Never in the Afterwards: the piece fades out over 3 s as the Afterwards begins, and the Chronicle starts it again from the top after a fresh wait.
- **When:** only after the reader has stayed in one place for 20 to 40 s, chosen at random and counted afresh after every change of place. (If sound is turned off and on again during that wait, or in the silence between two playings, the piece starts when what was left of the old wait or a new one runs out, whichever comes first.) So the first bars land at an arbitrary moment: over a good day or a bad one, a season's end, Leaving or the Chronicle's count. **On iPhones and iPads** the browser is expected to refuse to start the piece once that wait is over (`sound.js` notes this for iOS, 20 s or more after the Sound click). The piece is then held, silent, and starts inside the reader's next click or key, often the click that makes a plan or closes a day, so its first seconds come together with that click's own sounds. That is one more reason for an opening that is only the low note fading in.
- **How it begins and ends:** from 0:00, fading in over the first 6 s. It fades out over 8 s, starting 8 s before the file ends or at 2:22, whichever comes first. So at most the first 2:30 is ever heard, and the last 8 s of what is heard are always under the fade.
- **Then:** 45 to 120 s of silence, and the same piece again from the top. It never loops seamlessly, so no loop point is needed. A piece of 1:30 to 2:30 comes round every 2.25 to 4.5 minutes, many times in one Life.
- **Other changes:** moving to another place fades the piece out over 2.5 s, and that place's own piece starts after a fresh wait. Sound off fades it out in 0.4 s; sound on again waits afresh and starts from the top. A tab sent to the background fades it in 0.25 s and pauses it, and it resumes where it was with a 0.8 s fade-up. A file that fails to load, or stalls, ends music silently for the rest of the visit.
- **How loud:** the file should measure about -16 LUFS. The page plays it 16 dB lower (`gainDb: -16`), at about -32 LUFS before the page's master volume, which takes off another 3 dB: about -35 LUFS at the speakers, some 5 dB above the place's bed of air and water (about -40 there, measured a little differently). The arrival notes peak at -22 dB on the same scale as the -32, so they stand clear of the music's average level, though the music's own loudest moments come closer. The bed is lowered in Leaving, in the Chronicle and after two idle minutes; the music is not, so it must stay unobtrusive there too.
- **Under the page's own sounds:** every cue (a plan click, each note of a reveal, a page turn) drops the music by 6 dB in 0.04 s and brings it back over 0.7 s. Long, smooth, slowly moving music hides this dip; a regular beat or a repeated rhythm audibly pumps with it.
- **What the ear already learns from the cues:** the number of arrival notes is the number of hands that came; each note's pitch and its place between left and right name the neighbour; a low thump means your own hand was turned back; a season's end is a low bell on the home note followed by up to five high chimes; the count is two notes. The music must never be mistaken for any of these, nor hide them.
- **No title or credit is ever shown on the page.** The same piece plays whatever happens: it belongs to the place, not to the play.

## What the music must not do

The music follows the page's rules (SPEC section 1). The Style box describes only what should be heard, the Exclude box keeps out the commonest intruders, and the listening checklist below catches the rest. The music must not:

- **Judge.** The same piece plays over every outcome, so it holds one mood and one level from the first bar to the last: no build, swell, climax, sudden drop, sudden silence, key change, big final chord, fanfare, triumph or lament. Any turn of mood would land at a random moment and read as a comment on what just happened.
- **Say whether a missing act was luck or a choice.** Nothing may evoke a place's agent of luck (the valley: mist or flood at the ford; the Banks: a turning tide race; the Border: a watchman, or a shadow at the line; the Bridges: a balking mule; the Saltmarket: a stall boy) or its one picture of a missing act (the Banks: a net in your water; the Border: a fire on their tower; the Bridges: their cart coming on; the Saltmarket: a slash on their price; the valley has none, so no sudden hole in the music either). Nothing in the music travels, drifts, hesitates or stutters, and nothing changes as the days pass: no rain, storm, fog on water, deepening dark or night.
- **Sound what the page keeps silent.** Missing acts, the sister's dealings, the gauges, the town paying, the wheels locking, the seal and the count's outcome make no sound. So no coins, no clash, no stamp or flourish.
- **Mimic or mask a cue.** So: no percussion of any kind; no bells or chimes of any kind (glockenspiel, celesta, music box, vibraphone); no single plucked or struck notes standing out in the middle range where the arrivals sit (about 200 to 700 Hz: from the A below middle C up to the E an octave and a fifth above that A); no whooshes, risers or sound effects; no clicks, knocks or ticks; and no solo instrument placed hard to one side or moving across, because left and right name neighbours: every instrument centred.
- **Speak.** No singing, humming, choir, oohs, chanting, spoken words or vocal samples: they add words or people the page does not show.
- **Make a contest of it, or borrow another place.** No battle, march, chase, duel, epic or trailer feel. Each place keeps its own instruments and its own home note, and there is no water at the Border or the Saltmarket.
- **Sit in another key.** The cues are tuned to standard pitch (A = 440 Hz), each with a small detune of up to a quarter of a half step, up or down, set by the day and the lane, never by what happened. Each prompt asks for a key whose home note is the place's first cue note, so every arrival, the season-end bell, the Leaving notes and the count fall inside the music's harmony. A piece a half step off would sour every cue.

| Place | Cue notes | Home note | Key asked for | Tempo asked for |
|---|---|---|---|---|
| valley | D E F# A B | D | D major | about 66 BPM, a gentle lilt |
| Banks | A C D E G | A | A dorian (with F sharp) | free time, about 60 BPM |
| Border | E G A B D | E | E dorian (with C sharp) | free time, about 54 BPM |
| Bridges | C D E G A | C | C major | 80 BPM, a walking pace |
| Saltmarket | G A B D E | G | G major | about 76 BPM, no felt beat |

Every place's five cue notes lie inside the key asked for, which is why these keys were chosen. The Banks and the Bridges share the same five notes but rest on A and on C; the Border and the Saltmarket share theirs but rest on E and on G. The cues use neither form of the sixth note at the two minor places, so dorian's raised sixth costs nothing and keeps them calm. The Saltmarket's tempo stays clear of the footsteps in its background (about 128 a minute) and of half that.

## Settings for the whole set

- **Model: v6.** Since 9 September 2026 Suno has only its v6 models: v6 (the main one, paid plans), v6-wild (deliberately less predictable, paid plans) and v6-mini (lighter, every plan). Every earlier model is retired. Suno names no default, and the model picker at the top right of the Create form keeps the last one chosen, so check that it says v6 at the start of each sitting. No newer model had been announced up to Suno's latest blog post (24 November 2026); still, make all five in one sitting, or at least one week, so the model cannot change between them.
- **Mode: Advanced.** The Create form has Simple, Advanced and Sounds. Advanced is what older help pages call Custom: the mode with the Style box, the Exclude box and the sliders.
- **Instrumental: on, and the Lyrics box empty.** Turn it on before typing anything else (one guide reports that switching it on can clear the Lyrics box). In one small test of twelve v6 takes with Instrumental on, none had a voice; but those takes were made through another company's service, not on suno.com, and were mostly dance music, so check the valley's first takes for any voice. Put nothing in the Lyrics box: no section tags such as [Intro] or [End] (on v6 they are requests at best, and the ending is settled after download anyway), and never sentences or words in round brackets, which guides report Suno sings. Whether the Lyrics box hides when Instrumental is on is not documented for v6; it does not matter here.
- **Variety: Off (0).** Suno's help says the Variety control rewrites your style text on each take and that setting it to 0 keeps full control of it. It is reported to start at Normal. In one tester's counts, every take at Normal (30 of 30) came back rewritten, and 52 of 54 at Off kept the text word for word.
- **Weirdness 35%, Style Influence 70%.** Both reportedly start at 50%. Lower Weirdness keeps results safer; higher Style Influence keeps them closer to the text. These sit within what two guides suggest; nobody has measured them. What matters most is that they are the same for all five.
- **Max Mode: on, for all five,** if the form shows it. Suno says it uses more credits and recommends it for songs over two minutes and for consistency through a song; the form's own label is reported to say twice the credits (about 20 a generation instead of 10). Some listeners report v6 mixes going dull after about 2:30 without it.
- **Duration: Custom, 2:30,** under More Options, if the form shows it. Suno documented a Duration setting only in a release note for the previous model (20 July 2026); third parties report it on v6 as Auto, or Custom from 0:10 to 6:00. Treat it as a target, not a promise; one source says Custom may stop the music abruptly at the set time. That does not matter here, because the piece is cut by ear at an earlier phrase end (After the music). With no Duration setting, leave it on Auto.
- **Exclude Styles** (under More Options; older help says Advanced Options): Suno's help says to list the instruments or elements you do not want. Write bare nouns separated by commas, never "no drums". Exclusions shift the odds; they do not filter, and they cannot outweigh a prompt that asks for the thing. The same seven words open all five lists, and each place adds two. Keep each list to ten words or fewer; if a take comes out strange, drop the two place words first. When one sound keeps coming back, add its exact name, one word at a time, from the second-round list below.
- **The Style box** takes up to 1,000 characters on v6 (Suno publishes no limit; others measured it). Each prompt here is one place sentence, then the set sentence and the ending sentence, which are the same in all five: about 710 to 800 characters. They say only what should be heard: which musicians, how many, what each plays and how high, the key, the tempo and the level. Guides report that "no drums" written in the Style box can be ignored or even read as a request, so every unwanted thing goes in Exclude. The prompts use no genre words, because Suno's own genre pages tie "ambient" to pads, glassy textures and a wordless voice, "cinematic" to rising brass, drums and choir, "lo-fi" to a beat, and "folk" to a singer, a fiddle and hand percussion. The word "drone" is avoided too (Suno's ambient page counts drones among ambient's core sounds), so each prompt says "a long low D" or the like. The word "instrumental" is left out as well: guides report Suno reads it as a band without a singer, not as these few musicians. No artist, song or film is named; Suno blocks such names or strips them out.
- **Key and tempo** go in the Style box as plain words. In the one measured v6 test (the same twelve takes), the tempo landed within 3 BPM in 11 of 12, but the asked-for key came out on top in only 7 of 12, and two more had the right home note in the other mode (minor for major). So each keeper's home note is checked with a tuner before it is downloaded (checklist item 6).
- **Leave alone:** the magic wand (it suggests and rewrites styles, shaped by "My Taste", which is on by default and can be turned off in the avatar menu); Voices and Personas (they are for singers); Cover, Extend and audio uploads (they would carry one piece's tune or sound into another place); and MIDI files. Since 4 November 2026 Create can start from a MIDI file, which would fix the notes and timing, but at launch only in Simple mode on v6-wild, not with the Advanced mode and plain v6 used here, so it is not used.
- **One thing holds the set together:** the set sentence and the ending sentence are the same in all five Style boxes, and every setting above is the same for all five. Nothing else is shared: no reference track.
- **Make the valley first.** It tests the form on screen: whether Duration, Variety and Max Mode are where described, and whether the first takes hold to the text. Two generations, so four takes. If none is close, change one setting at a time (first Style Influence to 80%, then Weirdness to 25%), note it, and use the final values for all five. Then make the other four with exactly the same model, mode, settings, set sentence and ending sentence.
- **How many takes.** Each generation makes two takes. On v6, two takes of one prompt differ more than a small change of wording does, so judge a prompt on at least four takes before rewording it. If none of the four passes the checklist, add the intruding sound to Exclude and generate twice more. With Max Mode, two to four generations a place is about 200 to 400 credits for the set, a small part of Pro's 2,500 a month.
- **Check each take's details:** with Variety at 0 the stored style should be exactly what you pasted, and the Exclude words should show with a minus sign. Suno's filter has been seen to mistake an ordinary word for an artist's name and swap it; if any word was changed, say so and the prompt will be reworded.
- **Downloads.** Listening is unlimited; downloads are not (Pro 20 a month, Premier 60, Platinum 120, none carried over). Choose by ear in Suno and download only each place's keeper, once, taking the WAV (paid plans, on suno.com rather than the phone app) and the MP3 in the same download: a song counts once whatever formats you take, and downloading it again is free. Download it whole: a crop made in Suno is saved as a new song, and its download would most likely count again, so note the stop time instead (checklist item 9).
- **Privacy.** New songs are Link Only: off your profile, the home page and search, but anyone with a song's link can play it. Suno documents no setting that hides a song from everyone. Do not Publish them. On each song you keep, open More Actions, then Visibility and Permissions, and switch Remix off (it is on by default). Keep the songs' Suno links out of the public repository (After the music, step 1). The titles are only labels in your library and never appear in the game, and the prompts hold nothing personal. Suno keeps a licence to everything made on it and has said it trained v6 partly on what its members made; no opt-out is documented.
- **Terms** (Suno's Terms of Service, last revised 10 August 2026, in force since 3 September 2026, read 2026-12-01).
  - Under the heading for Pro and Premier accounts, Suno assigns you its rights in what you make on those plans; songs made on the Free plan stay Suno's even if you subscribe later. That clause does not name Platinum, though the pricing page lists commercial use for every paid plan: if Platinum is your plan, ask Suno to be sure before downloading.
  - Commercial use needs a permitted download through Suno's own download channel while you subscribe; recording or stream-ripping what plays is forbidden. Suno's help names video games among the uses open to subscribers, and nothing requires a credit to Suno.
  - On metadata the terms say two things side by side. You must not remove or alter any fingerprint, watermark or metadata Suno adds "for the purpose of concealing or misrepresenting the provenance" (or the plan or status) of the song. And you may edit, process or convert the format of a song you are allowed to use, where that use is incidental. So trimming, levelling and converting your own download are allowed; stripping its marks to hide where it came from is not. Downloads now carry hidden "made with Suno" content credentials, which the conversion will probably drop. The originals are kept unchanged and the README says the music was made with Suno, so nothing about its source is hidden. The terms do not define "incidental"; if you want that settled in writing, ask Suno support (support@suno.com) before publishing.
  - A remix (a song another member makes from yours through Suno's remix feature, or one you make from theirs) can never be used commercially, even when downloaded. So start only from your own songs, and keep Remix switched off.
  - The repository is public, so anyone can copy the files. Suno's own help says music made purely by AI may not be protected by copyright (in the US at least), and a code licence chosen later would not cover the music.
- **Paste the prompts in yourself.** Suno's terms forbid robots and scraping, and its one official automated route is a connector still in beta. Generating and downloading are done by hand, by you, in the web app; no assistant, browser automation or connector drives Suno, and nobody else needs your login.

The set sentence, the same in all five Style boxes:

```text
Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony.
```

The ending sentence, last in all five Style boxes:

```text
Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

The Exclude core, at the start of all five Exclude lists:

```text
vocals, humming, choir, drums, percussion, piano, bells
```

The second-round words, added one at a time only when that sound keeps coming back (keep the list to ten words; drop a place word first if needed):

```text
crescendo, swell, riser, key change, synthesizer, pads, crowd
```

For the Bridges also `mandolin`, `whistling`, `polka`, `march` and `sea shanty`; for the Saltmarket also `lute`, `dulcimer` (not when trying 5b) and `crowd`.

The settings, the same for all five:

```text
Model v6 | Advanced | Instrumental on | Lyrics empty | Variety Off | Weirdness 35% | Style Influence 70% | Max Mode on | Duration Custom 2:30 (if shown)
```

## The five prompts

Each place gives its title (only a label in your library: a place number and its instruments, with no scenery and no word that is also an artist's name, since nothing Suno publishes says whether the title steers the music), the whole Style box, the whole Exclude box, the reasons, and what to listen for. The Lyrics box, the Instrumental switch and the settings are the same for all five (above).

### 1. The valley (make this one first)

**Key: D major, over a long low D.** The valley's cue notes are D, E, F sharp, A and B; its season-end bell is a low D, and its Leaving and count notes are D and B. **Arrivals:** a woody tone, from the D above middle C up to the B above it. **Bed:** wind in the middle range and a high stream, leaving room for a low cello and for a violin above the wind.

Title: the place's number and its instruments, in a few plain words.

Style:

```text
String trio in D major, about 66 BPM, with a gentle lilt that is felt rather than beaten: a cello holds a long low D underneath, a viola holds long, quiet harmony notes, and a violin carries a slow, plain melody high in its range, every note bowed. Plain and pastoral, clear and unhurried, like a long working afternoon in late summer fields. Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony. Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

Exclude Styles:

```text
vocals, humming, choir, drums, percussion, piano, bells, harp, pizzicato
```

Why: the brief asks for pastoral strings. Every note is bowed, so nothing sounds like the woody arrivals, and the plucked sounds pastoral music likes (harp, and pizzicato, which is strings plucked with a finger) are excluded because they would. The cello's low D sits under the wind in the valley's background and the violin's line above it, in the gap between that wind and the stream. A gentle lilt and a violin, where the Banks has neither, keep the two string places apart. Nothing is muted, since a veiled string sound could read as mist at the ford, and the prompt never mentions water, mist or the harvest, so no river sounds, misty wash or thanksgiving hymn is invited.

Listen for: water, splashes or birdsong; a misty wash or shimmer; harp runs or other water figures; any bell; plucked or tapped notes (pizzicato, piano, marimba); a waltz or a dance; a hymn or a harvest celebration; a wistful autumn turn; a sudden gap in the music.

### 2. The Banks

**Key: A dorian, over a long low A.** The cue notes are A, C, D, E and G; the season-end bell is a low A. The Bridges has the same five notes but rests on C; the low A is what makes this place home. **Arrivals:** a buoy bell, from the A below middle C up to the G above middle C. **Bed:** the loudest of the five, a low breathing swell below about 500 Hz and a constant hiss above it.

Title: the place's number and its instruments, in a few plain words.

Style:

```text
Low string trio in A dorian, with F sharp, slow and in free time with no felt beat, about 60 BPM: a double bass holds a quiet long low A underneath, one cello holds long open fifths above it, and a second cello carries a slow, plain melody high in its range, every note bowed. Wide, airy spacing; cool, still, clear and plain. Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony. Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

Exclude Styles:

```text
vocals, humming, choir, drums, percussion, piano, bells, pizzicato, harp
```

Why: the brief asks for low strings with sea air. The air comes from wide, open spacing; the sea is never named, so Suno is not invited to add waves, gulls, a sea song or a lament for the drowned. The tune sits high in the cello's range, above the buoy arrivals and above the swell, so it neither hides the arrivals nor sinks into the background; the double bass and the open fifths sit below as a quiet floor that must not heave with the swell. Every note is bowed, because a plucked bass note sounds like the Banks' oar knock, and harp is excluded because its plucks ring like the buoy bell. Free time at one level keeps the melody from rising and falling like a tide, which is the Banks' luck.

Listen for: waves, gulls or wind; a swelling and ebbing like a tide; any bell or foghorn; plucked bass notes; a rowing rhythm; a sea song or a stomp; the tune sinking down among the low notes; a sad, sinking turn (if a tuner shows F rather than F sharp on long notes, the take is in the sadder minor mode: keep it only if it still sounds calm).

### 3. The Border (file key `watch`)

**Key: E dorian, over a long low E.** The cue notes are E, G, A, B and D; the season-end bell is a low E. The Saltmarket has the same five notes but rests on G. **Arrivals:** a short wood-block knock, from the E above middle C up to the D nearly an octave higher. **Bed:** upland wind in the middle range with a faint whistle near the top of a flute's range; the woodwinds stay low, under the wind, and clear of the whistle.

Title: the place's number and its instruments, in a few plain words.

Style:

```text
Woodwind trio in E dorian, with C sharp, very slow and in free time with no felt beat, about 54 BPM: a contrabassoon holds a very quiet long low E underneath, while a bassoon and a bass clarinet take turns with long, slow, slurred phrases low in their range, leaving long stretches where only the low E sounds. Cool, wide and level, calm in clear daylight. Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony. Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

Exclude Styles:

```text
vocals, humming, choir, drums, percussion, piano, bells, brass, saxophone
```

Why: the brief asks for sparse low winds. They stay low and slurred (joined, never tongued), so no note starts with a knock like the wood-block arrivals, and the contrabassoon's low E keeps sounding between phrases, so the music never drops into silence. Brass is excluded because the Border's own sound rule is no fire, horn or bell, and a horn call reads as an alarm or a watchman's signal; saxophone because a low reed at a slow tempo drifts towards night. The prompt asks for daylight and one level throughout, because the Border's light never deepens.

Listen for: any horn, trumpet or bugle; drums or a march; ticking, a heartbeat pulse or suspense; a darkening or thickening towards the end; short tongued or knocking notes in the middle range; key clicks or breath noise; crackle, flapping or gusts; a far-back voice or a synthesizer pad in the long stretches; bagpipes; a saxophone or night-time jazz; relief, triumph, a lament or a peace anthem; any water; a sad, sinking turn (a tuner showing C rather than C sharp means the sadder minor mode: keep the take only if it still sounds calm).

### 4. The Bridges

**Key: C major, over a long low C.** The cue notes are C, D, E, G and A; the season-end bell is a low C. The Banks has the same notes but rests on A; the bass on C and the major colour make this place its own. **Arrivals:** a plucked string, from middle C up to the A above it, exactly where a guitar's melody notes would sit. **Bed:** a burbling stream in the middle range and a quiet low wind, leaving room for a guitar's low strings.

Title: the place's number and its instruments, in a few plain words.

Style:

```text
Acoustic trio in C major at 80 BPM, an even, easy walking pace: an acoustic guitar strums quiet, unbroken chords on its low strings, the same light stroke on every beat; a concertina carries a simple, plain tune in long, smooth held notes; and a bowed double bass holds long low notes on C. Plain, open and sunny, one even amble across summer chalk downs. Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony. Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

Exclude Styles:

```text
vocals, humming, choir, drums, percussion, piano, bells, banjo, fingerpicking
```

Why: the brief asks for walking-pace folk guitar, with one change the cues force: the Bridges' arrival is itself a plucked string in the guitar's middle range, so picked single notes there would sound like hands arriving. The guitar only strums unbroken chords on its low strings, the same light stroke on every beat (an alternating bass-and-chord strum can sound like hooves), and the tune goes to a concertina (a small squeezebox with a reedy, held tone). No time signature is given, because two beats to the bar invites a polka or a march. The word folk is left out because Suno reads it as a singer with hand percussion, and banjo and fingerpicking are excluded. The pace never pushes ahead (their cart coming on) and never stops and starts (a balking mule).

Listen for: picked single guitar notes in the middle range; a boom-chick strum, clip-clop or any trotting rhythm; creaks, whip cracks, jingles, tambourine or whistling; a polka, a march or a sea shanty; banjo, or a western or bluegrass drive; speeding up, slowing down, or stopping and starting; a clash; a triumphant ending.

### 5. The Saltmarket

**Key: G major, over a long low G.** The cue notes are G, A, B, D and E; the season-end bell is a low G, the G below middle C. The Border has the same five notes but rests on E. **Arrivals:** a small bright bell, from the G above middle C up to the E a sixth above it; the plan cues are coin and chalk sounds. Nothing struck or ringing may meet them. **Bed:** a murmur in two narrow bands, a low room tone, and bursts of footsteps about two a second.

Title: the place's number and its instruments, in a few plain words.

Style:

```text
Duo in G major, about 76 BPM, calm and even, with no felt beat: an alto flute carries a plain, unhurried melody low in its range in long, smooth phrases, over a viola da gamba holding a long low G and a few slow, plain harmonies. Neutral and matter-of-fact, the calm of a quiet square in warm light. Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony. Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

Exclude Styles:

```text
vocals, humming, choir, drums, percussion, piano, bells, harpsichord, whistling
```

Why: the brief named a hammered dulcimer, but a dulcimer is metal strings struck with hammers. Its single strikes ring like the Saltmarket's bell arrivals and coin cues, and its lowest notes like the season-end bell, so every strike could sound like a hand arriving or a season ending. The first try therefore has nothing struck: an alto flute (a larger, darker flute) plays the tune low in its range, mostly below the arrivals, over a viola da gamba (an old bowed relative of the cello, with a reedier tone). A recorder was considered and dropped, because it reads as a child's instrument and so as the stall boy, the Saltmarket's luck. Harpsichord is excluded because it is the viol's usual partner in old music, and whistling because it belongs to the stall boy too. The word market is left out so that no crowd, haggling or coins are invited, and the tempo keeps well away from the background's footsteps.

Listen for: coins, jingles or chalk scratches; bells, chimes, glockenspiel or harpsichord; a playful, mischievous or childlike tune, or whistling; sharp stabs, sudden stops or a falling slide; a fair, a jester, a feast or a medieval dance; a crowd; footsteps, or a beat that locks with them; a solemn anthem or a sorrowful turn; night; any water.

### 5b. The Saltmarket with the dulcimer (optional second try)

To hear the brief's dulcimer anyway, use this instead of 5, with the same title plus `b` and the same Exclude box. It adds one sentence: a dulcimer kept to a quiet rolling blur, far back. Reject any take in which a single strike stands out, or a low note rings on its own (that is the season-end bell's sound).

```text
Duo in G major, about 76 BPM, calm and even, with no felt beat: an alto flute carries a plain, unhurried melody low in its range in long, smooth phrases, over a viola da gamba holding a long low G and a few slow, plain harmonies. A hammered dulcimer adds only a quiet, continuous rolling tremolo, far back in the mix. Neutral and matter-of-fact, the calm of a quiet square in warm light. Only the musicians named, recorded clean at a natural distance in a small quiet room, every instrument centered in a wide, even stereo image. One calm mood and one quiet level from the first bar to the last: consistent volume, flat dynamics, long legato phrases, slow changes of harmony. Begins from near silence with the long low note alone; ends by thinning back to that low note alone, then fading to silence.
```

## Choosing among the results

Listening in Suno is unlimited, so choose there and download only the keeper. Listen to each take all the way through at a normal volume, once on headphones and once on the speakers you play the game on. Pick the take that:

1. has no voice anywhere: no humming, oohs, breathy choir pad or word, however faint or far back, including in the last minute;
2. has no percussion, bell, chime, click, knock, tap, whoosh, riser or sound effect, no key clicks or breath noise, and only the instruments asked for;
3. has no single plucked or struck notes standing out in the middle range (around and just above middle C), where the arrivals sit; joined, held notes there are fine;
4. stays at one level and one mood from start to end: no swell, build, climax, sudden drop or silence, key change or big final chord. Jump to three random points: none should sound like a climax, a farewell, an alarm or a celebration. In Suno's waveform the shape should be an even band with no bulge;
5. would sit as well under a bad day as under a good one: it neither cheers nor mourns at any point;
6. rests on its place's home note (D, A, E, C or G). Hold a tuner (a phone tuner, or a tuner web page) to a long low note: it should name that note, with the needle within about 10 cents of the centre. A take on the wrong note is unusable; a take on the right note in the other mode (minor for major) passes only if it stays calm;
7. keeps one tempo: no speeding up, slowing down, or stopping and starting (and at the Saltmarket, nothing near two beats a second);
8. keeps every instrument in the middle and spread wide: no solo instrument hard to one side or travelling across;
9. starts quietly, with only the low note entering in its first 10 s (no rising phrase, no entry of the tune, no hit at 0:00), and has a place between 1:30 and 2:28 where a phrase comes to rest on the low note: write that time down;
10. sounds clean: no metallic shimmer, warble or hiss in the highs, no clicks in quiet passages (they cannot be removed afterwards), and no muddy dulling in the second half (if every take dulls, try Suno's Remaster at Subtle, which makes a new version to download instead);
11. still sounds fine the third time in a row: no catchy tune that will nag on the tenth hearing;
12. shares no tune or lead instrument with a place already chosen, and could not be mistaken for any of the other four places;
13. shows nothing from its place's "Listen for" list;
14. shows, in its details, the stored style you pasted, unchanged.

Fixing a take that is nearly right: Replace Section (Pro and Premier) remakes a highlighted passage as two alternatives, and Remaster at Subtle remakes the sound and mix while keeping the structure; both work on your own song. A piece can also simply stop before a bad passage, if that still leaves 1:30.

## After the music

**Yours** (steps 1 and 2): choosing, downloading and handing over. **The build's** (steps 3 to 13): the work on the files, the page and the checks, done when the files arrive and published only when you ask.

1. **Download and hand over.** Download each keeper once, the WAV and the MP3 together, and hand over both with the stop time. With them goes a short plain-text record: the date, the model, the mode, every setting, the exact Style and Exclude text, the style Suno stored, which take, the song's Suno link and the stop time.
2. **Optional: ask Suno.** If you want the word "incidental" in the terms settled in writing (Settings, Terms), ask Suno support whether a trimmed, re-levelled AAC copy of your own download, with the original kept and Suno credited, is fine. If Platinum is your plan, ask about the ownership clause at the same time.
3. **Keep the originals private.** `music/src/` is added to `.gitignore` (beside `covers/src/`) before any file lands there. The downloads and the record go into it unchanged, for example `music/src/valley-suno.wav` and `music/src/valley-suno.mp3`, so the originals (with their content credentials) and the Link Only addresses never reach the public repository.
4. **Look at what arrived.** Suno publishes no formats, so read them: plain `afinfo music/src/valley-suno.wav` shows the sample rate, the bit depth and whether the samples are whole numbers or floating point, and on the MP3 the bit rate.
5. **Measure, with nothing installed.** macOS's own `afconvert` measures loudness as it writes a file, and `afinfo` prints the result:

   ```sh
   afconvert -f caff -d LEI24 --soundcheck-generate music/src/valley-suno.wav music/src/valley-measure.caf
   afinfo music/src/valley-measure.caf
   ```

   Under Loudness Info, `aa itu loudness` is the overall loudness in LUFS, `aa itu true peak` the true peak in dBTP, `aa ebu loudness range` the loudness range in LU, and `aa ebu max short-term loudness` the loudest 3 s. This was tried on this Mac on 2026-12-01 with a test tone, so treat it as close, not certified. As a rule of thumb (not a measured standard), a piece that holds one level has a loudness range of about 6 LU or less, with its loudest 3 s no more than about 4 dB above its overall loudness. A take far outside that has a swell in it, whatever it sounded like.
6. **Trim, fade and level.** A small script, `tools/music.py` (Python's standard library only, as `checks/page/preview.py` is; written when the first file arrives), works on the WAV after `afconvert -f WAVE` has made it plain 32-bit samples (`-d LEI32` for whole numbers; `-d LEF32` if step 4 showed floating point, so that peaks above full scale are lowered before anything is rounded, not clipped). It:
   - cuts the start to just before the first sound, so that the page's 6 s fade-in lands on music rather than silence;
   - cuts the end at the stop time from checklist item 9, at 2:28 at the latest, so the page's 150 s limit never cuts it;
   - fades in over 0.5 s and out over 5 s to true silence (the page's own 8 s fade-out covers the same ending);
   - applies one fixed gain so that the result measures -16 LUFS with its true peak at -1 dBTP or below, using `afconvert`'s measurement; if the peak limit stops the gain short of -16 LUFS, it stops there and the difference goes into `gainDb`;
   - writes `music/src/valley-edit.wav` and changes nothing else (no equalising, compression or noise reduction).
7. **Convert to AAC.** macOS cannot write MP3, and nothing may be installed, so the page gets AAC (the sound format of `.m4a` files), which the slot and `tools/pages.sh` already accept:

   ```sh
   afconvert -f m4af -d aac -b 160000 -s 0 music/src/valley-edit.wav music/valley.m4a
   afinfo music/valley.m4a
   ```

   `-s 0` makes the bit rate constant: tried on a test tone on 2026-12-01, it gave 160 kbps, while the same command without it gave a lower, varying rate. At 160 kbps AAC is generally rated at least as clean as the 192 kbps MP3 the brief named; 2:28 comes to about 3 MB. Safari, Chrome, Edge, and Firefox on Mac, Windows and Android play AAC; Firefox on Linux relies on the system's own decoders and may not, in which case the page simply plays no music there.
8. **Check the `.m4a`.** Measure it as in step 5 (AAC can raise the true peak a little); the five should agree within about 1 dB. Then `afinfo -i music/valley.m4a` should show no title, artist, comment or link: the conversion carries none of the original's tags, and nothing personal may go into the public repository.
9. **Register** each piece in `TRACKS` near the top of `sound.js`, for example `valley: { src: 'music/valley.m4a' }`. The file names are the place keys: `valley`, `banks`, `watch` (the Border), `bridges`, `saltmarket`. `gainDb` is -32 minus the file's measured loudness and must be 0 or below; at -16 LUFS that is the default -16, and the entry needs only its `src`. `sound.js` stays plain ASCII; every `src` string in it, comments included, must match the music rule; its comments pass the page's banned-word scan, hold no web address and no Suno title; and the closing `};` of `TRACKS` stays on its own line.
10. **Checks.** Two parts of part 15 (`checks/page/motion-sound.js`) need adapting before any place is registered, not only the valley:
    - the test-track checks register a test piece by replacing the text `valley: null` in `TRACKS` (three places in the file), so they fail once the valley has a piece; they should replace the valley's entry whatever it holds;
    - the no-track check (the line that reports "with no track" Audio, fetch and XHR) plays Lives in every place with the working `sound.js` and expects no Audio at all; once any place has a piece, a Life that stays in a music view past the wait makes one. It should run on a copy of `sound.js` with `TRACKS` set back to `null`, as the test-track check already copies the file.

    `page-smoke.js` already holds every `src` to the file rule. A new shell part of `checks/run-all.sh`, using `afinfo`, should require that each registered file exists, is AAC or MP3, lasts 150 s or less and is under about 6 MB. Then `checks/run-all.sh v0.4.0` must pass with every fingerprint unchanged: the music adds no markup.
11. **Hear it in the game.** In the local preview, with sound on, stay in each place past the wait and play a few days, a season's end, Leaving and the Chronicle. Every arrival note must still be countable over the music; the dip under each cue must not pump; the season-end bell and the Leaving notes must agree with the music's home note; and nothing may sound like a comment on a result. Listen to two whole Lives before changing any level. On an iPhone, check how the piece sounds when it starts with a click. The local preview can be opened only on the Mac itself, and its plain Python server does not answer the part-by-part requests Apple's browsers may make for sound, so listen on a phone, and in Safari if the piece is silent there locally, from the web address once step 13 has put it up.
12. **Write it down.** The README gains a `## Music` section beside `## Pictures` (made with Suno, from the prompts in this file; no Suno song titles or links), a `music/` row in the folder table saying that `music/src/` is ignored, and, beside its licence line, a sentence that the music files are not covered by any code licence chosen later. `docs/README.md` lists this file. SPEC 4.7 gains "as built" notes: AAC `.m4a` at 160 kbps instead of MP3 at 192 kbps, and `audio/mp4` instead of `audio/mpeg` (also in its open question 9). This file gains a "What was made" section with the dates, settings and measurements, without the Suno links.
13. **Publish, only when asked.** Pushing to `main` already shows the files to anyone, and git keeps every version for good, so commit only the final five files, once (after Suno's answer, if you asked in step 2), with the tag that publishes them (the next would be v0.5.0). `tools/pages.sh --push` copies each registered file to the web address and refuses to build if one is missing. The claude.ai link's publish gains each `music/<place>.m4a` in its files map as `audio/mp4`, which is untested: try one short file first, as SPEC open question 9 asks. If it is refused, or does not play inside the claude.ai frame, music plays on the web address only and the claude.ai page stays quietly without it. Five files of about 3 MB each fit the per-file limit.

**If Suno ever says no to converted copies.** Then the ending is made in Suno instead: in the Song Editor, crop the keeper at its stop time and drag a short Fade Out on the last section (Crop Song needs Pro or Premier and desktop web, and saves a new song), and download that new song's MP3, which is one more download per place. Whether the editor's fade reaches the download is not stated, so listen to the file. Before publishing it unchanged as `music/<place>.mp3`, check what it carries: `afinfo -i` on it and `strings -n 6` on it searched for `suno`, `http` and `@`, plus Suno's own checker at suno.com/suno-credentials. If any name, handle, song link or ID shows, do not publish it; ask Suno instead. Its level then comes from `gainDb` (-32 minus its measured loudness), and the same file check (150 s or less) applies.

## What was made

### The valley (2026-12-02)

**The route changed twice.** The plan above was for you to paste each prompt into Suno by hand. Instead:

1. **Suno's own connector.** Suno offers an official connector for assistants, which you added to Claude and signed in to with your own paid account. The build then sent the prompts and settings itself, asked before every spend, switched Remix off on every take and left every song at Link Only. Nothing was scraped and no browser was driven, which the terms forbid.
2. **A written score.** The worded prompt for the valley (prompt 1 above, then two variants) gave twelve takes on v6 with Max Mode on, and none passed the checklist: a choir pad, a voice in the first 18 s, pizzicato, a harp, humming, two takes in the wrong key (D minor and F major), four that failed to generate at all, and one for strings alone that swelled between 0:45 and 1:12 and sounded wistful. Exclude did not keep voices or plucked notes out, and the one take for strings alone swelled, though the prompt asked for one quiet level. So the tune was written out instead. Suno's v6-wild model can perform a MIDI file (a score a computer can read) that is uploaded with a short description; in that mode there is no Style or Exclude box, and the score sets the tune, the key, the tempo and the length, though Suno still arranges it in its own way (see "How far it follows the score" below).

**The score.** It was written in code, for violin, viola and cello, in 6/8 and D major: the cello holds the low D, the viola plain two-note harmonies below the D above middle C, the violin the tune from the A an octave above the one above middle C (880 Hz) upward. Before any upload a small checker held it to thirteen rules taken from "What the music must not do": one tempo; 125 to 148 s long; no volume or expression controllers; every note in D major; every note at nearly the same strength; each instrument within its range; no note shorter than 1.8 s starting in the arrivals' range (about 196 to 700 Hz); the low D sounding for at least 85% of the piece; no silence before the end; the low note alone for the first 6 s; the low D or A alone for the last 8 s; at most five notes at once; and under 5% of the time on minor harmony. The scores, the writer and the checker are kept with the downloads in `music/src/`, outside the repository.

**Three scores, six takes.**

| Score | Tempo | Takes | What came back |
|---|---|---|---|
| The first | 44 beats a minute, a quarter of the tune in long held notes | 2 | One for strings alone, in D major, 2:25: you judged it still too wistful. The other was tagged as harp. |
| The same tune, quicker | 56 beats a minute, almost no long holds | 2 | Both failed: one added a reed instrument, the other a choir-like pad and a large swell. |
| A new, brighter tune | 64 beats a minute, no long holds, more of the major third (F sharp) and almost none of the sixth (B) | 2 | Both, by Suno's listening tool, for strings, plainly in D major, with only a slight swell. You chose the second. (What its notes turned out to be is under "How far it follows the score".) |

The description sent with the third score, in full:

> A string trio (violin, viola and cello) plays this score exactly as written: the same notes, the same rhythm and the same tempo, with nothing added and nothing left out. A light, easy, flowing 6/8 lilt that keeps moving at the score's own tempo, 64 dotted-quarter beats a minute (96 quarter notes). The violin carries the tune high and clear, the viola holds plain harmony notes beneath it, and the cello keeps a low D under everything. Clean, straight tone with light bow strokes and almost no vibrato, in a plain, light chamber manner. Bright, sunny, contented and plain, like a working afternoon in summer fields. One even level from the first note to the last, ending as plainly as it began. D major throughout. It begins with the low D alone and ends by thinning back to the low D alone. Recorded close and dry in a small room, every instrument centred. Instrumental only: just these three bowed string instruments and nothing else.

Two things learned about descriptions: say what is wanted and never what is not (an early one that said "no harp" came back tagged as harp), and expect a string section where a trio was asked for.

**How the takes were judged.** The build cannot hear. Suno's connector has a listening tool that answers questions about a take, and it was asked the checklist's questions (which instruments, any voice, the key, any swell, where the rests fall). It calls every slow string piece "wistful", so the mood was yours to judge: you listened and chose.

**How far it follows the score.** The thirteen rules were checked on the score, not on the recording, and Suno arranged what it was given. After you chose the take, it was measured from the download note by note (each pitch followed by itself, each side separately), twice over, by separate checks that agreed:

- **What is the score's:** the key, the tempo (a bar every 1.87 s) and the length; and the tune for thirteen of its sixteen phrases, about 6 s later than written. The first phrase comes in at 0:16.4, and in the last two (from about 2:02) some notes are changed and half a bar is dropped. The tune sounds strongest an octave lower than written (about from the A above middle C to the A above that), and its notes are held, as bowed notes are.
- **The accompaniment is not held.** Where the score has long notes, the recording plays a broken chord of short notes in nearly every bar, each starting suddenly and then dying away: the low D with the D and A above it on the bar line, then a note on most of the eighths that follow. Followed pitch by pitch below the tune (196 to 415 Hz, the lower part of the arrivals' range), about 320 sudden starts were counted, about 270 of them after the first 15 s; about three in four are 6 dB down within 0.3 s, and about half within 0.15 s. The plainest is a short F sharp, sounding at 185 Hz and as strongly at 370 Hz (the pitch of the valley's third arrival note), on the third eighth of nearly every bar of D harmony: at 370 Hz it falls about 15 dB in 0.15 s, much as an arrival note does. A G beside it does the same in the bars of G harmony, and the D above middle C (the first arrival note's pitch) starts afresh in most bars and rings longer.
- **The opening is busier than the rest.** It does not begin with the low D alone: several notes sound together from 0:00.4, and the first 7 s hold about two dozen sudden starts in the arrivals' range, about half of them dying away within 0.15 s. The loudest such notes of the whole piece are here: a D above middle C at 0:01.8 and 0:05.3, and an E at 0:05.4.
- **The bass does not stay on the low D.** It starts afresh at each bar and dies away before the next, moves to a low G under the eight passages of G harmony, and to a low A under the two passages of A harmony (near 0:55 and 1:40) and four times in the opening.
- **Left and right.** The deepest part of the low D (73 Hz) is about 11 dB stronger on the right, and the low G and A about 3 dB; from about 130 Hz up the two sides agree within about 1 dB, band by band.
- **What the measurements cannot say:** whether the short notes are plucked or bowed very short, which instruments play them, or whether any voice is present. They fit the first of two answers Suno's listening tool gave when asked about this (light, harp-like plucked notes recurring through the piece), not the second (a smooth tune with no note standing out). A first, coarser count by the build (85 sudden starts, taking the whole range at once) missed most of them, because the tune hides single notes there; the figures above replace it.

**What this means.** On the measurements the take does not meet checklist item 3 (no single plucked or struck notes standing out where the arrivals sit) or item 9 (only the low note in the first 10 s), though your ear passed it for its mood. In the page these notes are quiet beside a cue: a typical one peaks near -39 dB and the loudest near -30 dB, where the main part of an arrival note peaks near -24 (-22 with its second part), and the page lowers the music a further 6 dB under each cue. Whether a short F sharp or D in the music can be taken for a hand arriving is yours to judge in the game (step 11); nobody building this can hear it. Starting the piece a few seconds in (`--start` in `tools/music.py`) would spare the opening's loudest notes but not the short notes that recur in every bar; those would only go with another take, made from a score or a description that leaves the accompaniment out or holds it. One such take was tried and set aside: see "A second try" below.

**The kept take, as downloaded** (one download credit, WAV only): 2:21.6, 48 kHz, 16-bit stereo, 27.2 MB. It measured -15.82 LUFS overall, a true peak of -4.75 dBTP, a loudness range of 2.9 LU, and its loudest 3 s 2.1 dB above the whole, inside the rule of thumb in step 5. In 10 s steps its level rises about 3 dB between the first half minute and the rest, and the right channel is about 1 dB louder than the left. It begins with a click 0.02 s long (peak -30 dB) and then 0.4 s of silence, which the fades cover. The file carried a comment naming Suno, the time it was made and the song's ID, and a block of content credentials (C2PA) at its end.

**What was done to it.** `python3 -I tools/music.py make <the download> valley`, with its defaults: nothing cut from the start (the sound begins at 0:00, and the page's own 6 s fade-in covers it), the end left at 2:21.6, a fade in over 0.5 s and a fade out over 5 s, and one gain of -0.19 dB. No equalising, compression or noise reduction. The result, as AAC at a constant 160 kbps:

| File | Length | Size | Loudness | True peak | Tags |
|---|---|---|---|---|---|
| `music/valley.m4a` | 141.6 s | 2,865,756 bytes | -16.01 LUFS | -4.92 dBTP | none (the encoder's own gapless-playback note only) |

Made again from the same download, the edit WAV came out the same byte for byte each time it was tried, but the Mac's AAC encoder does not always give the same bytes for the same sound (some runs gave 2,865,755 bytes, with the same loudness and true peak), so a re-make need not match the file in place.

The conversion writes a new file from the samples alone, so the comment, the song's ID and the content credentials are not in it; a plain `afconvert` of the download carried none of them either. The download itself is kept unchanged, and the README says the music was made with Suno.

**In the page.** `sound.js` registers `valley: { src: 'music/valley.m4a' }` (`music/valley.mp4` since v0.5.1); at -16 LUFS the default `gainDb` of -16 is right, so the entry needs nothing else. In the local preview (in the Claude app's own browser pane, which is built on Chromium; no other browser was tried), with sound on, the page asked for the file once after its wait, played it without an error and kept it playing from the Opening into day 1.

**The checks, as built.** Step 10 above was done a little differently. Part 15 now reads what the working `sound.js` registers: in a place with no piece it allows no `Audio` at all, and in a place with one, at most one, of that file. Its test-track checks rewrite the whole `TRACKS` block in a copy, so they no longer need the valley to be empty. Twelve checks were added. Six of the slot: with no piece anywhere nothing is asked for; a piece for the valley is heard nowhere else; the slot's defaults can be read; a piece registered by its file name alone is heard as those defaults have it (not before the shortest wait, once by the longest, faded in to its level, faded out and paused at its end); a piece is let go when another place is chosen; and each registered piece is for a place there is and is heard as its own entry has it. And six faults planted in copies, which must each be caught: a piece played in every place, a slot that forgets its defaults, one that waits a tenth of the wait, one that plays at full level, one that never fades out or stops, and one that carries a piece into the next place. Part 15 needs every registered wait to be longer than 1 s. The new part 16, `checks/page/music-files.py`, refuses an entry the page itself would refuse, holds each registered file to its length, size, level and evenness, allows it no tag of any kind (it reads the file's own structure), keeps `music/` to the registered files, and fails if git stops ignoring `music/src/` or tracks anything in it. Part 15's own log fingerprint changes whenever a piece is registered, because its log names the registered files.

**What it cost.** 150 Suno credits in all (120 on the twelve worded takes with Max Mode, 30 on the six takes from scores) and one download credit. The second try below cost 10 more.

**Published.** On 2026-12-02 you asked for it to be published, as v0.5.0 (step 13), with the valley's piece alone; the other four files will be added as they are made.

- **The web address** served v0.5.0 with the piece: the file there was the tagged file byte for byte, sent as `audio/mp4`, and it answered requests for a part of the file. In the Claude app's browser pane the page asked for it once after its wait and played it with no error.
- **The claude.ai link** carried v0.5.0 without the piece. Its host serves only some kinds of file, and `.m4a` is not one of them (for sound and video it takes `.mp3`, `.wav`, `.ogg`, `.mp4` and `.webm`). The file was first refused as `audio/mp4`; sent again declared as `video/mp4`, it was accepted, but the whole page then would not load ("Couldn't load this artifact"), for about three minutes, until the link was published again without it. So on that link the page was as on the web address but played no music: it asked once for a file that was not there and stayed quiet.
- **Learned:** try a new kind of file on a private test page first, as the design's open question 9 asked, and never send a file under a type that is not its own. To give the claude.ai link music, the slot would have to take a kind of file that host serves (the same AAC sound in a file named `.mp4`, or an MP3), which means a small change to `sound.js`, its checks and `tools/pages.sh`, and a test on a private page first. That was done the same day, as v0.5.1:
- **v0.5.1.** A private test page was published first, holding a short test tone and the piece as an `.mp4` file written two ways (the `.m4a` file renamed, and the same sound encoded as a true MP4 file). You opened it and pressed its button: the page loaded, it reported all three files loading and playing, and you heard the tone and the music. So the slot now also takes a file named `.mp4` (`sound.js`, `page-smoke.js`, part 15, part 16 and `tools/pages.sh`), `tools/music.py` writes `music/<place>.mp4` as a true MP4 file, and the valley's piece is `music/valley.mp4`: the same edit, the same AAC settings, 141.6 s, 2,865,756 bytes, -16.01 LUFS, true peak -4.92 dBTP, and no tag list at all. `music/valley.m4a` is gone from the folder. The steps above still say `.m4a`, as they were written. After the release: the web address serves v0.5.1, with `music/valley.mp4` byte for byte the tagged file, sent as `video/mp4` (which a sound player accepts), and the browser there loaded it and played it, muted, for three seconds without an error. The claude.ai link, published again with `sound.js` and the `.mp4` file, loads as before and holds the file. The build cannot hear, and could only open the link in a background tab, where the page rightly holds its music back; you then opened the link, turned sound on in the valley and confirmed that the piece plays there.

**Still open.** You have not yet heard it in the game: step 11 is yours (two whole Lives before any level is changed, and a phone, which now means the web address). Listen for three things above all: whether every arrival note is still easy to count over the music; whether the short notes that recur in every bar of the music (an F sharp and a D most of all) could be taken for a hand arriving; and whether the piece's first seconds get in the way. If the short notes are a problem, the valley needs another take. In Safari and on a phone, note also whether the piece ever cuts out and does not come back until a reload: the page ends the music for the visit when the browser reports that the download paused for about 3 seconds, which a slow connection can cause without anything being wrong. The Banks, the Border, the Bridges and the Saltmarket have no piece; they will most likely need scores too. (The Banks' was made the same day, from a score: see "The Banks" below.)

### A second try, for a held accompaniment (2026-12-02)

You asked for one more generation, to keep the mood and lose the short notes. The kept take stayed in the page meanwhile, and in the end you kept it.

**What was looked up first.** Suno's own pages say that with a score the description decides how closely the file is followed (its one example of exact playing says to use the notes "exactly as they appear" in the file), that the file is the song's skeleton and the description shapes everything else, and that the only model a score can use, v6-wild, is its less predictable one. Other people's tests since November agree with what was measured here: the tune is kept and an arrangement is built round it. Nobody was found who reports getting a held accompaniment from a score. On Suno's own instrument pages the words used last time (light, lilt, flowing, keeps moving, light bow strokes) sit beside picking, plucked notes and pulse, which is the likeliest reason for the broken chords.

**The fourth score.** The tune is the third score's, note for note. Everything under it that could be turned into a broken chord is gone: the cello holds the low D and the viola holds the A above it, and nothing else. Each bows afresh only once in 15 s, in turn, never on a bar line and always under a note of the tune. There are no chord changes below the tune, so the bright third (F sharp) is heard only when the violin plays it, 29% of the tune's time. It passes the same thirteen rules.

**The description**, in full, with every word that names motion kept to the violin, nothing said as a "no", and no figure for the tempo:

> Contented chamber music in D major for a string trio of three players: one violin, one viola and one cello. It is a clear violin melody over two long held notes, and every note is bowed, sustained and legato. Use the notes exactly as they appear in the MIDI file, and hold each note for its full written length. The cello sustains one long low D and the viola sustains one long A above it. Both are played in very long, even bows, each bow joined smoothly to the next, so that the D and the A sound together continuously, tied across the bars, under the whole melody. Each long note begins smoothly and keeps the same even tone to its end. These two long-held notes are all that the viola and the cello play, and the cello's low D is always the lowest note. All the movement is in the violin: it carries the melody high and clear above the other two, legato, in smooth, joined notes that move along at the file's own tempo. Bright, sunny, contented and plain, like a working afternoon in summer fields. A clean, straight bowed tone in a plain chamber manner. One even level from the first note to the last. D major throughout, at home on the low D. It opens with the cello's low D alone for seven seconds; then the viola's A joins it, and then the violin begins. At the end the violin's melody finishes first, the viola's A ends next, and the cello's low D sounds alone for the last nine seconds. Recorded at a natural distance in a small quiet room, every instrument centred. Only these three bowed string instruments are heard.

Three plans were drafted (this one; held chords with the harmony kept; the old score with new words), one was chosen and two skeptics went through it before anything was sent. The word "drone" was taken out at that stage: on Suno's pages it also means pads, pipes and a plucked Indian drone.

**The two takes** (10 credits; Remix off, Link Only, not downloaded), as Suno's listening tool describes them, which is not proof:

| Take | What it reports |
|---|---|
| 1 | Bowed strings only, no voice, D major, 2:24. Under the melody mostly sustained notes of 3 to 4 s, about five starting in twenty seconds, "with a few softer plucked notes". A low bowed note alone at the start and for the last 8 s. It calls the level swelling towards the middle and the mood melancholic and sombre (it has called every string take here wistful). |
| 2 | Fails: a flute-like wind, and plucked, arpeggiated strings with about thirty note starts in twenty seconds. |

**The decision.** You chose to stay with the take already in the page, the third score's second take. The fourth score's two takes were not downloaded or measured; they stay in your Suno library, Link Only, with Remix off. So the valley's piece keeps its accompaniment of short notes, with your knowledge of what was measured. Whether those notes ever get in the way of the arrival notes is still to be heard in the game (step 11).

### The Banks (2026-12-02)

**The route.** The valley's: a score written in code and performed by Suno's v6-wild model through its own connector, with a description, the Instrumental switch on and a plain title (the place's number and its instruments). The worded prompt 2 above was not sent, but the piece keeps its plan: a double bass on a long low A, one cello holding an open fifth above it, and a second cello with a slow, plain tune high in its range, in A dorian with F sharp. It took one generation of two takes, 10 credits, asked for first; both takes have Remix off and stay at Link Only.

**The score.** It was written to what the valley's measurements taught. Suno had turned the valley's harmony notes into broken chords, so this score has nothing under the tune but three held notes, and it leaves the range of the Banks' arrival notes (the buoy bell) empty:

- 60 beats a minute and 141 s, for two cellos and a double bass.
- The double bass holds the low A (55 Hz) from the first second to the last. The second cello holds the A above it and the E above that (110 and 165 Hz), an open fifth, from 0:07 to 2:12. Each bows afresh about every 16 s, in turn, so that one or the other starts a new bow about every 8 s.
- The first cello carries the tune from 0:12 to 2:07: 81 plain notes between the C above middle C and the A above that (523 to 880 Hz), each 1 s or longer and joined to the next, in ten phrases. Each phrase comes to rest on a long E or A, nine of the ten by rising to it.
- Between the held notes and the tune nothing sounds: 196 to 466 Hz is empty, which is the buoy notes (220 to 392 Hz) and a whole step either side.

Before the upload a checker, the valley's adapted to this place, held the score to 27 rules. They are the valley's in the Banks' key (but for its rule on minor harmony, which has no meaning in a minor key), and more of the same kind: only the three instruments; held notes only on A and E, below the buoy notes' range, each 6 s or longer; the bass's A the lowest note throughout; no F natural anywhere; F sharp for at least 5% of the tune's time and C for under 10%; A and E for at least half of it; the tune coming to rest by rising far more often than by falling; and the tune equally busy in every 20 s. One of the valley's rules is changed on purpose. The valley's score could start no note shorter than 1.8 s between 196 and 700 Hz, the arrival notes of all five places together. Here nothing at all may sound between 196 and 466 Hz, which is stricter where it matters for this place, and the tune above that must be joined notes of 1 s or more; 25 of its 81 notes are shorter than 1.8 s and lie between 523 and 700 Hz, which the valley's rule would have refused. The score, the writer and the checker are kept in `music/src/`, outside the repository.

**The description**, in full. It follows the valley's second try: every word that names motion is kept to the tune, and nothing is said as a "no".

> Calm chamber music in A dorian for a low string trio of three players: two cellos and one double bass. It is a plain, slow cello melody over three long held notes, and every note is bowed, sustained and legato. Use the notes exactly as they appear in the MIDI file, and hold each note for its full written length. The double bass sustains one long low A. The second cello sustains the open fifth above it, a low A and the E above, as one long double stop. All three are played in very long, even bows, each bow joined smoothly to the next, so that the low A and the open fifth sound together continuously, tied across the bars, under the whole melody. Each long note begins smoothly and keeps the same even tone to its end. These long-held notes are all that the double bass and the second cello play, and the double bass's low A is always the lowest note. All the movement is in the first cello: it carries the melody high on its A string, clear above the other two, legato, in smooth, joined notes at the file's own unhurried pace. Cool, still, clear and plain, settled and at ease, in clear, level daylight, with a wide, open space between the low notes and the melody. A clean, straight bowed tone in a plain chamber manner. One even level from the first note to the last. A dorian throughout, with F sharp, at home on the low A. It opens with the double bass's low A alone for seven seconds; then the second cello's open fifth joins it, and then the first cello begins. At the end the melody finishes first, the open fifth ends next, and the double bass's low A sounds alone for the last nine seconds. Recorded at a natural distance in a small quiet room, every instrument centred. Only these three bowed string instruments are heard.

**The two takes**, as Suno's listening tool describes them, which is a hint and not proof:

| Take | Length | What it reports |
|---|---|---|
| 1 | 2:21 | Bowed strings only; no voice, percussion or plucked notes. A high lead it calls violin-like, with vibrato. The low notes held, two or three starting in twenty seconds, but a bass that "moves with the harmony". Swelling with the phrases, and fuller from 1:15 to 2:05. |
| 2 | 2:17 | Bowed strings only; no voice, percussion or plucked notes. A high violin lead with vibrato. The low notes held, at most one starting in twenty seconds, and the bass staying on A. Gently swelling and relaxing with the phrases, with "a gentle triple-like pulse". |

It called both takes A minor with F natural (take 2's tune, measured later, has F sharp) and both subdued or sombre, as it calls every slow string piece. Asked again about the first notes and the opening, it gave answers that disagreed with each other. You listened to both and chose take 2.

**The download** (one download credit, WAV only, with your yes): 2:17.4, 48 kHz, 16-bit stereo, 26.4 MB. It measured -16.07 LUFS overall, a true peak of -2.65 dBTP, a loudness range of 3.3 LU, and its loudest 3 s 4.1 dB above the whole, just over the rule of thumb in step 5. Like the valley's it carried a comment naming Suno, the time it was made and the song's ID, and a block of content credentials (C2PA).

**How it was measured.** Note by note, as the valley's was in the end: each pitch followed by itself in steps of 5 ms, the two sides separately and together, with how far each note has fallen 0.15 s and 0.3 s after its start. A sudden start is a rise of 10 dB or more inside 0.05 s to a peak over -40 dB; it dies away if it is 6 dB down 0.3 s later. Test notes planted in a copy showed what this can see. A plucked note that dies quickly is found on all five buoy pitches down to -30 dB (about -46 in the page). A ringing, harp-like one is found down to -36 dB on the three pitches where the take is silent (C, D and G), but on the A and the E, under the steady overtones of the held notes, it was missed at every level tried, up to -24 dB (about -40 in the page). The levels below are the download's; the page plays them about 16 dB lower.

**What keeps the rules, from 0:30 to 2:10:**

- **The tune is the score's,** at its written pitch, 0.16 s after the score on the best fit and within about 1.3 s of it in every phrase. Of the 66 notes of phrases 3 to 10, the part kept, 58 are the strongest of the tune's pitches at their own time (phrases 5 to 7, from about 0:56 to 1:31, less surely: 18 of their 25); of the whole tune's 81, 73.
- **Its notes are held and joined.** 0.3 s after its start a tune note is, at the median, as strong as when it began, and there is no gap at any of the 80 joins.
- **The buoy notes' range is all but empty.** Between 196 and 466 Hz there are 3 sudden starts in these 100 s; the valley's take has 321 in its 141 s. Two of the three die away: a G below middle C at 0:36 and at 1:24, peaking at -37 and -38 dB, which is about -53 in the page, some 28 dB under the main part of an arrival note. With a weaker test (a rise of 6 dB) there are 26, of which 7 die away, the loudest at -31 dB (about -46 in the page); they fall where the low notes start afresh. Of the five buoy pitches, the C, the D and the G are silent, and the A and the E carry the held notes' steady overtones, near -50 in the page.
- **One level.** A loudness range of 2.4 LU, the loudest 3 s 1.7 dB above the whole, and no hole: no quarter second is 6 dB under the median. Three seconds (0:36, 1:00 and 1:16) stand 3 to 4 dB above the median second, each at a fresh start of the low A.
- **The key.** 97% of the sound lies on the notes of A dorian, with F sharp in the tune and no F natural. Over the whole, left and right agree within 1 dB in each band.

**What does not, in the same part:**

- **The low notes are held but not even.** The A at 110 Hz starts afresh nine times between 0:32 and 1:39, on a grid of 8 s, where the score bows afresh; none was found after 1:39. Six of the nine rise 10 dB or more inside 0.05 s. They peak between -11 and -16 dB (at the median about -29 in the page) and settle by about 5 dB within a second and 7 dB within two. The double bass's A at 55 Hz is not continuous: it starts every 16 s (0:36, 0:52, 1:08, 1:24, 1:39) at about -14 dB and fades by about 10 dB over the next two seconds, so the strongest low note is nearly always the 110 Hz one. The season-end bell is on that same 110 Hz, at -26 dB in the page; it is struck and rings away, where these hold on. And the Banks' bed of low water sound rises and falls on its own slow cycles, the quicker of them about 9 s long.
- **It does not open on the low note alone,** and by the valley's stricter rule 25 of the tune's notes are too short (see the score above).

**What was cut away, because it breaks the rules outright:**

- **The first 12 s are not the score's.** Two loud gestures (at about 0:01 and 0:07), each a low stroke with a handful of short notes above it that fall 15 to 30 dB within 0.3 s, as plucked notes do, and near silence between them. The second holds an F natural. The loudest quarter seconds of the file are here.
- **0:12 to 0:30** holds the tune's first two phrases, with the two strongest fresh starts of the low A (at 0:20 and 0:28, 5.6 and 7.7 dB above the median second). With them in, the loudest 3 s of the piece are 4.2 dB above the whole, over the 4 dB that part 16 allows; a version that starts at 0:30 has neither.
- **The ending is the reverse of what was asked.** The low notes fade from 2:03 and are gone by 2:13, while the tune's last high A is held alone until 2:14.

**What the measurements cannot say:** which instrument leads (Suno's tool hears a violin, not the cello asked for, and the valley's lead is a violin: checklist item 12), whether it plays with vibrato, the mood, or whether any voice is present.

**The decision.** You were told all of the above and chose to use the take from 0:30 to 2:10 only.

**What was done to it.** `python3 -I tools/music.py make <the download> banks --start 30 --end 130`: the 100 s from 0:30 to 2:10, a fade in over 0.5 s and a fade out over 5 s, and one gain of +0.47 dB. No equalising, compression or noise reduction. So the piece begins on the last four notes of the tune's second phrase (the end of an A, then E, G and a held A), under the page's own 6 s fade-in, and has phrases 3 to 10 whole; it ends fading on the tune's last held A, with the open fifth still under it. The result, as AAC at a constant 160 kbps in an MP4 file:

| File | Length | Size | Loudness | True peak | Range | Loudest 3 s | Tags |
|---|---|---|---|---|---|---|---|
| `music/banks.mp4` | 100.0 s | 2,025,607 bytes | -16.01 LUFS | -4.11 dBTP | 2.6 LU | 1.7 dB above the whole | none |

**In the page.** `sound.js` registers `banks: { src: 'music/banks.mp4' }`, with the default `gainDb` of -16. In the local preview (the Claude app's own browser pane, built on Chromium; no other browser was tried), with the Banks chosen and sound on, the page asked for the file once, 35 s after the Sound button, played it without an error to its end at 100 s and stopped; the console showed no error. At 100 s, with the page's rest of 45 to 120 s, the piece comes round every 2.4 to 3.7 minutes.

**What it cost.** 10 Suno credits and one download credit.

**Published.** On 2026-12-02 you asked for it to be published, and it went out as v0.5.2, with the Banks' piece beside the valley's. Asked whether to listen to the cut in the local preview first, you chose to publish now.

- **The web address** serves v0.5.2: the file there is the tagged file byte for byte, sent as `video/mp4`, and it answers requests for a part of the file. In the Claude app's browser pane, with the Banks chosen and sound on, the page asked for it once, 33 s after the Sound button, and played it with no error.
- **The claude.ai link** was published again with the new `sound.js` and `music/banks.mp4` (the link's ninth version). It holds both files as tagged, and its page loads as before. The build cannot hear, and did not try the piece inside the claude.ai frame, so whether the piece plays in the Banks there is yours to confirm, as you did for the valley's.

**Still open.** Nobody has heard the cut in the game: step 11 is yours, in the Banks. You chose the take by ear from its whole length in Suno, not from the 100 s the page plays. Listen for four things above all:

- whether the low A's fresh starts, about every 8 s through the first 70 s of the piece, sound like a bow changing, like a heave (the Banks' luck is a turning tide, and its bed rises and falls about every 9 s), or like the season-end bell, which is on the same note;
- whether every buoy note is still easy to count over the music;
- how the piece sounds when it begins on the tune instead of on the low note alone (checklist item 9), on an iPhone most of all, where it starts inside a click;
- whether its lead could be taken for the valley's (checklist item 12).

If the low starts are a problem, the Banks needs another take, from a score whose held notes are not bowed afresh, or are bowed afresh far less often.

## Where the Suno facts come from

Read on 2026-12-01. Most of Suno's help pages carry no date.

- Suno, v6 launch post and release note, 2026-09-09: https://suno.com/blog/introducing-v6 and https://suno.com/release-notes/introducing-v6
- Suno help, v6 questions (retired models, Variety, Max Mode, credits): https://help.suno.com/en/articles/13924481 ; models: https://help.suno.com/en/articles/13924737 ; the model picker: https://help.suno.com/en/articles/13924993 ; song length: https://help.suno.com/en/articles/13924929
- Suno release notes (Duration, 2026-07-20; the MCP connector, 2026-10-28): https://suno.com/release-notes?products=web
- Suno blog, Start Songs with MIDI, 2026-11-04: https://suno.com/blog/MIDI-in-create ; the blog index: https://suno.com/blog
- Suno help, Exclude Styles: https://help.suno.com/en/articles/3161921 ; the sliders: https://help.suno.com/en/articles/6141377 ; My Taste: https://help.suno.com/en/articles/11362561 ; Voices: https://help.suno.com/en/articles/11362433
- Suno help, Song Editor (fades, crop, Replace, Extend): https://help.suno.com/en/articles/6141505 ; Crop Song: https://help.suno.com/en/articles/3166529 ; Replace Section: https://help.suno.com/en/articles/3271873 ; Remaster: https://help.suno.com/en/articles/8105281
- Suno help, download formats and limits: https://help.suno.com/en/articles/13926081 and https://help.suno.com/en/articles/13926209 ; pricing: https://suno.com/pricing ; the download policy post, 2026-08-10: https://suno.com/blog/suno-updates-tos
- Suno content credentials and checker: https://suno.com/suno-credentials
- Suno help, song visibility and remix permission: https://help.suno.com/en/articles/2565761 and https://help.suno.com/en/articles/5675265 ; moderation of names in prompts: https://help.suno.com/en/articles/3198209
- Suno help, commercial use (video games named): https://help.suno.com/en/articles/9601665 ; copyright of AI-made music: https://help.suno.com/en/articles/2746945 ; ownership by plan: https://help.suno.com/en/articles/2416769
- Suno Terms of Service, last revised 2026-08-10, in force 2026-09-03: https://suno.com/terms
- Suno genre pages: https://suno.com/music-library/genres/ambient and the same address ending cinematic, lofi or folk
- HookGenius, v6 guide with counted Variety tests, 2026-09-09, updated 2026-11-25: https://hookgenius.app/learn/suno-v6-guide/ ; character limits measured on v6, 2026-09-09: https://hookgenius.app/learn/suno-character-limits/
- WeRaveYou, tempo, key and loudness test of twelve v6 instrumental takes made through a third-party service, 2026-11-18: https://weraveyou.com/2026/11/suno-v6-house-techno-dnb-trance-tempo-test/ ; v6 launch features, 2026-09-09: https://weraveyou.com/2026/09/suno-v6-models-features-editing-sampling-advanced-mode/
- TrackGleam, loudness of 337 Suno downloads, 2026-09-29: https://trackgleam.com/learn/suno-song-too-quiet
- MusicRadar, users on v6's sound, 2026-09-17: https://www.musicradar.com/music-tech/im-cancelling-my-subscription-suno-users-slam-its-v6-update-as-muffled-generic-soulless-garbage
- Music Business Worldwide, report that v6 was trained partly on members' songs, 2026-09-22: musicbusinessworldwide.com (its article on v6's training data and the record labels' lawsuit)
- Other guides (September to November 2026) for solo instruments, exclusions, tags, endings and slider starting points: unmeasured, and treated here as suggestions to test.
