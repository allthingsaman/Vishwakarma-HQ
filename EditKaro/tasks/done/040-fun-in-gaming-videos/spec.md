# Spec EK-040: The fun layer of a gaming video

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Which memes and sounds are popular in India **this month** (they get old in weeks), and where they can be fetched in good quality.
2. Check that the facts below still hold, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.

## What we know
### Research
- A web search (26 Dec 2026) finds sellers of "meme packs" and lists, but no serious breakdown of how gaming videos use memes. **The channels
  themselves are the source.**
- Two videos of channels he named were looked at (first 3 minutes, a picture every 2 seconds, and the most replayed moments, 2 a second). Channel-2's
  video from the newest game: opens with 12 seconds of the best moments and "coming up...", black, a title card, then the video; a chapter card for each
  challenge; an emoji on a warm glow with his face large; its **most replayed moment is a joke caption**: a fail in the game, both laugh (large), a
  white flash, his face alone and very large for about 5 seconds with one line everybody knows from school, the picture pulsing. Channel-1's video from a
  live stream: single words of what he says pop up at the bottom (about every 15 seconds, one word, white or coloured), the player cut out of his room
  over the game, his face a little larger on a reaction, no full-screen meme in the first 3 minutes.
- So "fun" is more than clips: joke captions, single words, flashes, the large face, emojis, sounds and chapter cards. Only looking and listening to
  whole videos gives the numbers.
- YouTube gives the **most replayed** curve of a video with many views (`heatmap` in yt-dlp's info): 100 values over the length.

### The code today
- `polish.py`: `sfx`, `text`, `graphics` (kind `emoji`, by his face), `videos`/GIFs over the picture, music; `sounds.py` (a starter set and
  his folder), `gifhunt.py` (GIF sources with his keys), `teaser.py` (black and white, "COMING UP"), the TV break, `facemoves.py`, `gameviews.py`.
  Settings `meme_folder`: one folder per emotion.
- The polish input of a gaming video says little about sounds: the draft project has `sfx: []`.
- `stream.py --to N` takes one number.

### The evidence
`output/stream-20-dec-10min/polish.json`: 0 sounds, 0 texts, 3 cards, 7 face moves.

## The plan
### Phase 1: learn (nothing changes in edits)
1. `funwatch.py` (a builder's tool): for a video, the most replayed places, every sudden change of the picture that is not a game cut (flash, freeze, a
   picture over the game, a full-screen insert), words on the screen that are not the game's, and every sound that is not game or voice (onset, how long,
   how loud against the voice). Packets of pictures (2 a second) around each for the helper.
2. The `editkaro-style-analyst` helper names each: kind, feeling, what happened in the 3 seconds before, what it says or shows, how long, how loud.
   Eight videos of the channels in EK-030's private notes, one or two per channel, those made from streams first.
3. `docs/knowledge/gaming.md` gets a part "The fun": numbers a minute per kind, the delay after the event, the length, the size, what never happens.
   No channel's name. The most replayed moments against the rest: what do they have in common?

**Done when:** the numbers are there from at least 6 videos and 60 fun moments.

### Phase 2: the shelf
4. `fun.py`: `python run.py fun` lists it, `--find "<feeling or words>"`, `--add <file or link>`, `--out <id>`. Files in the cache on D
   (`fun/<feeling>/`), a row each in the library's database: feeling, words, length, loudness, kind (clip, green screen, picture, sound), source, date.
5. Filled with 60 to 100 items seen in phase 1 or popular now: green-screen clips from YouTube, stickers from the GIF sources, free sound collections.
   A helper looks at each one's pictures: right feeling, clean cut, no watermark, no gore, nothing about religion, caste, politics or a tragedy, nothing
   sexual. His own folder comes first.
6. A sound is cut to its hit and brought to one loudness; a green-screen clip becomes a clip with a see-through background (for Resolve: ProRes 4444).

### Phase 3: placing
7. polish.json gets `fun`: `{"id", "kind": "clip|sticker|emoji|sound|joke|word|flash|freeze|replay", "anchor", "item" or "words", "where", "dur", "db", "feeling",
   "why"}`. `joke` = one line in his words over his large face with a flash and a pulse; `word` = one word he says, popping up; `replay` = the fail again,
   slower, with a sound.
8. Rules in code: the hit comes 0.1 to 0.6 s after the event (measured in phase 1 wins); the game is turned down under it, his voice never; not over a
   line of his that is needed; not over his webcam or the game's words; at least 4 s between two; the same item once a video; none in a sad or serious
   scene; the whole within the measured numbers a minute.
9. The polish input lists for each scene: the events (fail, death, chase, surprise, laugh, a funny sentence) and three fitting items from the shelf.
10. Everything on its own track in Resolve, so one can be deleted with one key. The storyboard shows each with "No meme here".
11. **The opening** of a video from a stream: a teaser of 10 to 20 seconds from the 3 or 4 strongest moments, ending just before the best one is solved,
    black and white with "COMING UP", the TV beep, then the video starts where the story starts.
12. **The length:** `--to 10-15` (the default for a stream): the scenes strong enough to stay decide. Below 10 minutes of good scenes: say so and make what is
    there; above 15: the weakest go. The reason in one line.

### Phase 4: the viewer
13. After polish, a fresh helper sees the finished video in pictures and words, as somebody who never heard of him: for each minute "stay or leave", the
    funniest and the weakest moment, jokes that don't land. Two rounds of repairs, then the usual critic.
14. A trial on the stream of 20 Dec, built new, next to the draft he liked.

**Songs:** YouTube silenced parts of his streams because of music. A scene with a song from the game's radio gets a note and is not chosen when there is
another as good.

## Tests
`tests/test_fun.py`: rules of step 8 (a made-up video), the shelf's rows, one item once, the taken-out item stays out, `"gaming_fun": false` gives exactly
today's polish, the length between 10 and 15 by scenes, the teaser's order. No test goes online.

## Docs to update
`docs/usage.md`, `docs/user-guide.md`, `docs/knowledge/gaming.md`, `docs/architecture.md`, `docs/research.md`, `docs/test.md`, the playbook's gaming part, the skills
`edit-video` (a stream) and `polish`, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
- **Size:** big: four phases. The learning needs helpers that look at pictures (about one per video).
- **Risk: too much.** Fun that comes every five seconds is tiring. The numbers of phase 1 are the ceiling, not the goal.
- **Risk: a claim** for a film's clip. Each item's source is written down (credits.md), and it can be swapped.
- **Downloads:** about 1 GB of videos to learn from (small pictures, deleted after), the shelf about 0.5 GB.

## Changes while building
- **The video waits (a "stop").** The plan laid a meme over the game with the sound turned down. The studied videos stop the game instead, and a meme with its own words would
  cover his. So a full-picture meme, one that talks, a freeze and a black cut are put between two pieces of the game, where the preview and the Resolve files are built.
  `timeline.json` never holds their time, so every other time in the edit stays valid, as with the opening.
- **The shelf is a JSON file with links** in the cache on D, not a table in the library's database: it belongs to this computer, and the library stays about footage.
- **Drawn with Pillow and OpenCV,** not by the browser engine: works without Node.js.
- **Kinds:** meme, emoji, joke, words, flash, freeze, black, sound. Not built: `replay` (the fail again, slower): none of the eight videos did it.
- **Limits a minute** are a little above the measured ones (memes 0.8 against 0.3 at most in the videos), because he wants the videos as funny as they can be. The rules about
  *when* are the measured ones.
- **No fun in the teaser:** none of the eight did that, and "COMING UP" is there already.
- **No note about songs:** YouTube has already silenced the claimed songs in his streams, and EK-034's look leaves those parts out.
- **Where the memes came from:** YouTube refused downloads that night, so clips came from Dailymotion, stickers from GIPHY, sounds from free collections. No clip with a politician, a
  child, religion or a tragedy.
- **The helper that watches** got its own page (`editkaro-viewer`), at most two rounds.
