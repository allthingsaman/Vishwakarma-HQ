# Spec EK-052: a stream video's teaser shows its biggest moments, and its jokes are understood and as many as before

- **Written:** 2026-12-31
- **Research last checked:** 2026-12-31
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer since "Research last checked": how gaming channels open a video (the first 15 seconds), and whether a small model can find "the moment something big happens" in a clip.
2. Check that the facts below still hold, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- EditKaro's own study of gaming videos (`docs/knowledge/gaming.md`, "From a stream to a video" and the table of entertainment videos): the opening is 3 or 4 seconds from later, nearly without colour, stopped before
  the answer; in the hits it is the event itself (the crash, the scream), not the talk about it. This was known; the helper's job text did not ask for it.
- Nothing new was searched for this spec (31 Dec 2026): the faults were found in the files. Step 0 does the search.

### The code today
- The opening of a stream video comes from the `editkaro-stream-reader` helper's choice (`choice.json`, `"opening"`: an `id`, `at`, `to` and `say`, a quote) and is passed on by `stream.py` (`opening_lines`, printed as
  `"opening": {"kind": "cold_open", "parts": [...]}` for cut.json). The helper is asked for "two to four short moments ... that make a stranger stay", and it answers with quotes: so the times are the times of lines.
- `gameplay.py` (EK-051) already knows where strong play happens without words, and the scan of the game knows where the picture changes fast. Neither is asked for the opening.
- The teaser's look (`teaser.py`: black and white, "COMING UP") draws no words of what is said.
- The joke judge (`funjokes.py`, `fun <project> --judge`; the `editkaro-joke-judge` helper) gets for each moment "what happens", the words before and after, two pictures and the ideas. "What happens" is the
  writer's explanation: the judge knows more than a viewer. It may answer "none"; in the night of 30 December it never did (27 of 27 kept).
- How many moments get a joke is the editor's own choice in the polish skill (step 2b); there is no second look at empty stretches.

### The evidence
On the owner's computer: `D:/EditKaro/output/stream-gta5-ep2-10-15min/` (`timeline.json` `"cold_open"`: four parts, all lines; `polish.json` `"fun"`: 47; `polish/jokes/judged.json`: 27 rows, none thrown out), and the
`polish.json` of the eight earlier stream videos (75 to 105).

## The plan
1. **The opening by what is seen** (`stream.py`, the stream reader's job text, setting `"stream_teaser": "seen"`): an opening part names `"seen"` (what happens in the picture in these seconds) and, when he reacts,
   `"reaction"`; its times are set on the event: code moves a part chosen by a line to the nearest strong moment of the same scene (`gameplay.py`, the game scan) and keeps his reaction after it when his face or voice
   answers within a few seconds. A part where nothing happens in the picture is refused with one line that says why.
2. **A look before the build** (`python run.py stream <project> --opening`): a small sheet of pictures for every part, read by a fresh helper who is told nothing: "what do I see? would I stay?". A part that shows only
   a man talking or waiting is sent back once.
3. **Words in the teaser** (`teaser.py`): a line with unsure words, or one under loud game sound, gets its words drawn (the look of the video's own words); his strongest line of the opening too. At most one line at
   a time; `"teaser_words": false` = none.
4. **The judge as a stranger** (`funjokes.py`, the judge's job text, `"joke_stranger": true`): the judge's input drops "what happens"; it gets the two pictures and the last words heard. A new answer "I don't get it"
   counts as "none". The writer's explanation stays in the file for the editor, never for the judge.
5. **Jokes from the picture, always** (his wish with the yes, 31 Dec 2026; the polish skill, 2b, a step of its own between "go through the transcript" and "for each"). Today the first pass goes through the transcript, and clips are
   looked for by *his* words; the best jokes of his liked videos came from something else (`polish.json` of three of them: somebody in the game who did nothing gets a name and a voice, comes back three times, and writes last on the
   end card; the game's own small message nobody saw; two rows of a score between him and a bus).
   - **By the picture:** one fresh helper gets picture sheets of the finished cut (a picture every few seconds, closer where the game scan saw something happen), the game's own words on screen, and **no transcript**. It lists what is
     funny, unlucky, absurd or beautiful to see, with the second, who or what it is, and which of them come back (a running joke needs three). New input: `fun <project> --look`, answer `polish/jokes/seen.json`.
   - The editor joins both lists. One place, two candidates: both go to the judge as ideas of the same moment, not marked which is from the picture. The better one wins, also against his own line.
   - `polish --check` says when `seen.json` is missing in a video made to entertain (a line, not a stop); in "basic" mode the look is left out. `"fun_from_picture": false` = as before.
   - Each entry keeps `"from": "picture"` or `"words"`; `--count` tells both numbers, so his next review shows which kind he likes.
6. **The second look** (the polish skill, 2b; `fun <project> --quiet`): after the first pass code lists every stretch longer than the longest quiet stretch of his liked videos (measured from their files, not a fixed
   number); the editor goes through each: a moment found, or one line why there is none. `fun <project> --count` prints this video's pieces beside the earlier videos'. No number is a rule.
7. **The video of 30 December again:** the opening (the fall itself, the blast with his reaction, words on the first line), the joke at his name out or made clear, the quiet stretches. On the watch page; his feedback
   there decides.

## Tests
- `tests/test_stream.py`: a made-up stream (Ramayan scenes): an opening part chosen by a line is moved to the strong moment of its scene; a part with a still picture is refused.
- `tests/test_teaser.py`: a line with unsure words gets its words; `"teaser_words": false` draws none.
- `tests/test_funjokes.py`: the judge's input holds no "what happens"; "I don't get it" throws the joke out.
- `tests/test_funjokes.py`: the input of `--look` has no word he said; two candidates of one place reach the judge unmarked; `"fun_from_picture": false` = the input as before.
- With the four settings set back, a stream project builds letter by letter as before.

## Docs to update
`docs/knowledge/gaming.md` (the opening: the event itself), `docs/usage.md` (the four settings, `--opening`, `--look`, `--quiet`, `--count`), the edit-video and polish skills, the two helpers, `CHANGELOG.md`, one line in `CLAUDE.md`.

## Cost and risk
- One window. The remake of the video is the heavy part (polish builds, a preview): about as long as a round of fixes, not a new edit.
- A stricter judge can throw out good jokes: the count is shown beside the earlier videos', so a thin video is seen at once.
- Moving an opening part off the line can cut a word in half: the part keeps whole words, and the check of step 2 hears it once.

## Changes while building
- *The opening:* strong moments come from a new measurement of its own (`opening.signals`), not from `gameplay.py`: that one looks for good play without words, not for the second in which something breaks. Same numbers for a whole stream and for a video.
- *A flat measurement decides nothing* (a card game, a black picture): then nothing is moved and nothing refused. A choice made before EK-052 (its input asked for no `"seen"`) is only moved, never refused for the missing word.
- *The look before the build* uses the helper that is there (`editkaro-video-judge`, JOB: OPENING) instead of a new one. It also runs on autopilot, and `autopilot --check` names it when it is missing.
- *Words in the teaser:* only his own lines. In the test video two of the four parts were lines of the game's characters; they are recognised by the game's subtitles, and English while the game talks is nobody's.
- *The judge* gets only the words before the joke (the spec: "the last words heard"), not the ones after it, and no name of the scene and no story of the video either: both were the reader's explanation. The trend line ("people say this a lot right now") stays: a viewer knows it.
- *`--judge --again` is new:* judged answers are kept for ever, so a video judged before EK-052 needs a way to ask once more. The old answers are laid aside, not deleted.
- *The look at the picture:* the words on the screen are read on the pictures themselves (the game's scan keeps only its subtitles); that is how the small phone message in the corner is found. At most about 170 pictures (a longer video: further apart).
- *Quiet stretches:* measured with the middle (median) of the longest quiet stretches of the earlier videos, 18 s today, not with the longest of all: one video has a single stretch of 34 s, and with that nothing would ever be listed. Without an earlier video: 20 s
  (`docs/knowledge/gaming.md`, "Within 20 seconds something happens").
- *Answers to quiet stretches* are kept in polish.json `"quiet": [{"line": "L45", "why": "..."}]`; `polish --check` says how many are open (a line, not a stop).
- *Tests:* the ones for the picture are in a new file, `tests/test_funseen.py`; the way back in `tests/test_way_back.py`.
