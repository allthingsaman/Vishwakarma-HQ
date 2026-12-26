# Spec EK-036: Two recordings at once, when one of them comes in parts

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: the code as it is today (tasks 032 to 035 may have touched the same files).
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
No new library, model or licence is needed. [EK-029](../../done/029-tutorial-and-podcast/spec.md) chose the way to line up (loudness of 10 bands over
the whole length, then the sound itself to the sample) and its trials hold: right to a tenth of a millisecond, and it refused every pair that did not
belong together. This task uses the same `line_up` for every pair of parts and adds the bookkeeping around it.

Two facts about real files, from how cameras and recorders work (check them on the owner's files, they are not measured here):
- A camera that splits a long take ("chapters") starts the next file at once: the gap is nothing, or a few pictures. The sound of the last file may
  end a little before or after its picture.
- A screen recorder that was stopped leaves a real gap. One that was *paused* leaves one file with a jump inside (phase 3).
- The time a file was made and the number in its name are a hint for the order, never proof: copying changes the one, renaming the other.

### The code today (`EditKaro/editkaro/`, lines of 26 Dec 2026)
- `alongside.py`
  - `main` (714): takes exactly two files; `ingest([files[0]])`, then `join`, then `go_on` (775).
  - `join` (533): line 537 stops when the project has more than one file ("parts one after another: not yet"). Uses `pj['sources'][0]` only. Writes project.json
    `"together"`: `kind, second {...}, names, shift, speed, checked, agree, pieces, how, sound, mics`.
  - `line_up(xa, xb, fps, same)` (202) raises `NoMatch` with the reason. `jumped` (236) already sees a pause inside a file and refuses. `by_hand`
    (292) uses his moment.
  - `second_at(tog, t)` / `first_at` (629, 634): one shift and one speed for the whole video.
  - `twins` (638): for every V1 clip the same stretch of the one second file; it reads the clip's `src_in` as "the first recording's second".
  - `media_of` (663), `lay` (669): one media entry for the second recording, `OTHER = 'o1'`; `m['sound']` of every raw media gets the first source's sound.
  - `make_voice` (399): one `alongside/together.wav`, as long as the first FILE. `steady` (466): one `alongside/second-even.mp4` for a recording with
    an uneven picture rate.
- Several files one after another already work for a normal video: `ingest.ingest(files)` makes `sources` with an `offset` each,
  `timeline.snap_pieces` gives every piece its `part` and a `src_in` in **that file's** seconds, `cut.py` makes the media `m1`, `m2` ... (one shared
  entry when a file is used in several stretches, `shared_file`), `ingest.write_audio16k` joins their sound.
- A part can already be a stretch of a file: `in`, `duration`, `file_duration` (`move.py`, EK-028's `--from --to`).
- Everything that knows one second file, or one first file:
  - `twoviews.py`: `raw_at` / `frames_of` / `spans` (62, 71, 88) and 459, 625, 850 read V1's `src_in` as the first recording's time; `there_only`
    (288) already shows the other one where one isn't running; `lay` (521), `_tracks` (587); `views.json` and the private list are keyed by those
    seconds.
  - `screenlook.py`: `run(pdir, second)` (388) writes `alongside/screen.npz` and `private.json` for one file.
  - `whotalks.py`: 334-372, 486, 518, 556: one first file, one second file, one shift.
  - `sidebyside.py`: `runs` (316) joins pieces only of the same source, which is right.
  - `export.py` (`picture_for`, `media_for`, `more_lanes`), `learn.py`, `seen.py`, `teaser.py`, `render.py`, `voice.sound_of`: look for `'o1'`,
    `OTHER` and `together.wav`.

### The evidence
Nothing local: the message in `join` says it can't. The free talk and the sample that EK-029's trial used can be split again for this one.

## The plan
**The heart of it: a map instead of one number.** `together["map"]` is a list of *stretches where both run*: `{"first": <file of the first side,
0-based>, "second": <file of the second side>, "from", "to" (seconds in the first's own file), "shift", "speed", "checked", "agree", "how"}`, and
`together["seconds"]` lists every file of the second side (the first of them stays under `"second"`, so older code and old projects read on). One
function reads it: `where(tog, file, t) -> (second file, its second) or None`, and `back(...)` the other way. A project without `"map"` gives one
stretch from its `shift` and `speed`: **a pair of two files writes exactly what it writes today**. The map speaks of files, not of parts, so a passage
moved elsewhere (`move`) keeps working without extra code.

### Phase 1: every part finds its place, and the cut is right
1. **A picture of today first:** a test that pairs two made-up files and keeps `project.json`, `timeline.json` and the list of clips; it must stay the
   same after every step.
2. **The command.** `pair "<camera 1>" "<camera 2>" --with "<screen 1>" "<screen 2>"`. Without `--with` and with exactly two files: as today. With
   more files and no `--with`: `looks_like` sorts them into camera and screen; when that is clear, print the full command and go on; when not (a
   podcast), stop with the command to fill in. The skill's words: "these belong together: ... and ...".
3. **Lining up many to many** (`lineup_all`, new, in `alongside.py`):
   - Decode one file at a time, keep its `curves`, let the sound go (an hour is about 230 MB as numbers): never all of them in memory. `finish`
     decodes the two it needs again.
   - Look for the windows of every second file in the curves of all first files; each pair with at least `FEWEST` agreeing windows goes through
     today's `line_up`. A second file may lie over two camera files, and the other way round: each overlap is its own stretch with its own shift and
     speed.
   - **Neighbours check each other:** one screen file over camera files 1 and 2 tells the gap between them. A gap below minus one picture, or parts
     that swap places, means something is wrong: refuse that pair. The clock's speed must be the same for two stretches of the same two devices
     (within 0.0002), else say it.
   - **The order:** when the sound shows another order than the one given, stop and print the right order with the command. Nothing is reordered silently.
   - **Not found:** say which file, and why in the words of `NoMatch` (silent, under 8 seconds together, nothing in common). The rest stays lined up
     and is kept in project.json. Two ways on, both printed: one moment for that file, `--same "camera 2 0:42 = screen 1 10:12"`, or
     `--leave-out "<file>"`. The old `--same "0:42=0:12"` stays for two files. Exit code 2, as today.
4. **On the timeline.** `twins` cuts at the edges of the map and gives each clip the media of its own second file: `o1`, `o2` ... (`o1` alone for one
   file). Where the map says None there is no clip: `there_only` shows the first one, as today. Ids are looked for with one helper
   (`is_beside(media)`), never by the text `'o1'`.
5. **The sound.** Whose sound (`first|second|both`) is decided **once for the whole video**, over all stretches, so the voice doesn't change in the
   middle. One `together-<n>.wav` per first file (one file: `together.wav`). Where the chosen microphone wasn't running, the other one plays, brought
   to the same loudness, with a soft change of 20 ms. `lay` gives each raw media its own.
6. **Even pictures:** `steady` per second file (`second-even-<n>.mp4`).
7. Run through once: cut, `render`, `export`, and read the Resolve files back: every O1 clip's file and second, compared with the map.

**Done when:** made-up parts (see Tests) are within one picture at the start and end of every stretch; a sentence cut over a file's edge is gone from
both; the picture of today is unchanged.

### Phase 2: where only one was running, and everything that looks at the pictures
1. **The second one alone.** A stretch in which no camera file runs but the second one does (you stopped the camera, the screen went on): when
   somebody talks in it for 2 seconds or more it becomes a part of the video. It is an ordinary source with `in`, `duration`, `file_duration` and
   `"side": "second"`, put between its neighbours, so its words are transcribed, cut and captioned like all others. Without speech it is left out, and
   the message says so ("41 s of the screen without a word: left out; keep it with ..."). Before the first and after the last camera second: as today
   (left out), but said.
2. Its V1 clip is the second recording itself; the view there is always "the screen" (or that person). No punch-in on a face, no corner picture, no
   blur of the room there: check `seen.py`, `polish.py`, `gestures.py`, `reader.py` with a source that has no camera. Another size or picture rate
   than the first: an even copy at the project's rate, framed as `views` frames the screen.
3. `screenlook.run` for every second file (`screen-<n>.npz`, one list of private things with numbers that run on: E1, E2 ...). `whotalks` over all
   files, in recording time; where one side wasn't running it counts as silent and its person can't be shown.
4. `twoviews`: the seconds in `views.json` and `private.json` become recording time (old files are read as before, they are the same for one file). A
   view never bridges a file's edge by less than `LEAST_S`: the picture doesn't flicker there.
5. The words for him: `views` and the storyboard say "0:00-3:10 both, 3:10-4:05 only your camera (the screen recording was stopped)". The critic's
   input says the same, so it doesn't report a missing screen.

**Done when:** the made-up tutorial with both kinds of holes goes from the files to a saved video and to the Resolve files; every private thing in the
second screen file is blurred too.

### Phase 3: a pause inside one file
1. `jumped` finds it already. Now find the exact place: between the last window that fits the first shift and the first that fits the second one,
   compare the sound itself in small steps (0.25 s) and take the last moment that still fits. The bit that can't be told (at most 3 seconds) shows the
   first recording only and is said.
2. The difference tells who paused. The second one paused: a hole, shown as "only your camera". The first one paused: phase 2's "the second one alone".
3. Several pauses: again on each side of the split, at most 10. No clear place, or parts under 8 seconds: ask for one moment, as today.

**Done when:** a file with one pause and a file with three are lined up within a picture on every side; a file that lost pictures here and there is
refused with the reason, as today.

One commit after every numbered step. One phase per window.

## Tests
`tests/test_alongside.py` (it has `talk` and `heard_by_other`, which make two different-sounding copies of one made-up talk) and `tests/test_views.py`.
- **Parts:** camera cut at 40 % with a gap of 0, of 3 pictures and of 90 seconds; screen in three files, the first starting 11 minutes before; one
  side's clock 0.02 % fast; a file over two others. Each stretch within one picture at both ends.
- **Never a guess:** a file of another talk; a silent file; a file of 5 seconds; swapped order (says the right one); an overlap that can't be (gap below zero).
- **Two files give what they gave:** the picture of today, and an old project.json without `"map"`.
- **The cut:** a line that starts in camera file 1 and ends in file 2; `keep`, `remove` and `move` across an edge.
- **Alone:** words only on the screen's sound are in the transcript and in the video; silence is left out and named.
- **The pause:** one and three pauses, on either side.
- **The check on real files:** the sample and the free talk of EK-029, split and shifted by ffmpeg in a scratch folder. Then the owner's own recording.

## Docs to update
`docs/usage.md` (the lines on `pair`, "One file each" goes), `docs/user-guide.md`, `BE-SMART-USER.md`, `docs/resolve.md` (the tracks),
`docs/architecture.md` (`"map"`), the edit-video and full-edit skills (the words he says and the question for one moment), `run.py`'s help,
`CLAUDE.md` (EK-029's "One file each."), `CHANGELOG.md`.

## Cost and risk
- Three windows. No downloads, no new package, no new setting. Little Claude usage in use: nothing here asks a model.
- **Heavy:** lining up 2 × 3 files of an hour each reads them all once; keep it to one file at a time and say how far it is.
- **Biggest risk:** a place in the code that still reads `src_in` as "the first recording's time" and is right for file 1 only: wrong picture, no
  error. Way to find them: `grep` for `src_in`, `second_at`, `'o1'`, `OTHER`, `sources'][0]`; a test per place with two files whose seconds overlap
  (both start at 0).
- **Repeated sounds** (the same jingle in every part) can match a wrong place: the neighbours' check and the start, middle and end check catch it.
  When they disagree, ask.
- Resolve has only been checked by reading the files back; the owner's look is needed.

## Changes while building
- Research repeated on 26 Dec 2026, nothing better found. Looked at: a new small package that lines up whole files, one shift each
  (https://pypi.org/project/polysync/, https://github.com/jianshuo/polysync), one for many cameras by their sound
  (https://github.com/mprib/caliscope/discussions/496), a method for many recordings of one event
  (https://ccrma.stanford.edu/~njb/research/icassp2012-multicamera.pdf), and how editors do it file by file
  (community.adobe.com, topic 1421194). None finds a pause inside a file. No new package.
- `views.json`, `private.json` and `talk.npz` count all files of a side one after another, each from an even second, not in recording time: then his answers
  survive a moved passage.
- The code is in two files of its own, `lineup.py` (finding places) and `inparts.py` (the project), not in `alongside.py`.
- Two files that share half a second or less meet in the middle (a recorder that starts the next file early); the spec said one picture.
- A stretch needs 12 seconds of sound that agrees; only at a file's edge, beside a known neighbour, 2.5 seconds. Three seconds of a wrong place can sound alike.
- A paused camera: the screen's stretch covers the whole unsure bit, so no word is lost there. A paused screen: the unsure bit shows the camera, as the spec says.
- A few seconds after a pause at the end of a file (under 12) are told, not lined up by themselves; one moment then sets them.
- Three extra answers: `--by-itself`, `--keep`, and the right order for either side.
- A cut that was made for other parts is kept aside (`cut.before-pair-....json`), not used.
