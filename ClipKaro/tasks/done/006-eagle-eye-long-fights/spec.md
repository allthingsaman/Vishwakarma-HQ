# Spec CK-006: Eagle Eye finds long fights too

- **Written:** 22 December 2026
- **Research last checked:** 22 December 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Two quick searches on 22 December 2026. These are from the search results; the papers were not read in full.
- Most work on finding highlights by sound looks for short, sharp bursts. No test on long fights in game streams turned
  up, so our own stream is the test.
- There is a public set of gun sounds recorded in a game, made to train gunshot detectors
  ([arxiv 2210.05917](https://arxiv.org/abs/2210.05917)). It could help if the marks need to get better one day.
- No comparison of sound models on gameplay turned up, so there is no reason yet to swap the one we use (YAMNet).

### The code today
All in ClipKaro at `3d96a7b`.
- `clipper/sound.py:48`: `BURST_CLASSES` (explosion, gunfire, crash). The marks are saved in `transcript/cues.json` as
  `bursts`, each `[start, end, kind, strength]`. Marks closer than 3 s are joined, and `hints.rare` keeps only the
  strongest few in every 10 minutes.
- `clipper/eagleeye.py:350` `signals()`: the sound part is `watch.loudness` (`clipper/watch.py:134`), which is how much
  louder a second is than the minute around it. Inside a long fight that number stays near zero.
- `clipper/eagleeye.py:431` `moments()`: picks the webcam moments, then the game moments, up to one per 2.5 minutes. It
  never opens `cues.json`. The CK-005 plan named these marks as a signal; the build left them out.
- `cut.py:274` and `hints.py:207` already read `bursts`, so the format is settled.

### The evidence
Project `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/` in ClipKaro. Everything below was measured on
22 December 2026 without changing any code.

| Way to find the missed scenes | New rows | What the frames show |
|---|---|---|
| Long loud stretches alone | 13 stretches nobody had looked at | about 3 are real action; the rest is menus, or rowing and sneaking under music |
| A loud stretch with a mark inside | 8 | 7 are action |
| **Every mark, no loudness rule** | **16** | **14 are action**: police shootouts, the hospital, the kayak chase |

- The two rows that are not action: a talk at the hospital bed (49:53) and a car rolling through trees (1:13:10).
- "New" means at least 20 s from every reader spot and every moment Eagle Eye shows today. Some of the 14 belong to
  fights that already have a clip, so expect fewer than 14 new clips.
- One person judged these rows by eye (Claude). The eventfinder helpers have not seen them yet.
- The hospital shootout gets 4 rows: 50:39, 51:06, 53:43 and 54:16.
- The other stream on disk, `output/gta-6-khelne-wapas-aa-gaya-vice-city-aft-v2961077708/`, has 0 marks in 4 hours.
  Friends talk over the game there. That the talk hides the shots is a guess; it was not tested.

## The plan
1. **`moments()` adds the marks.** After today's picks, read `bursts` from `transcript/cues.json`. Go through them
   strongest first. Skip a mark inside a break screen, or closer than `APART_S` (20 s) to a reader spot or a moment
   already picked. Each one left becomes a normal game moment: `where: "game"`, `by: "eagle"`, and a `why` such as
   "Eagle Eye: gunfire in the game's sound".
2. **A limit of their own.** At most a third of today's limit on top (`MARK_SHARE = 3`): 17 on this stream, which
   covers all 16. Today's picks are made first and never lose their place.
3. **The setting** `"eagle_eye_marks": true` in `settings.json` and `clipper/common.py`; `false` is the way back.
4. **Packets.** 52 + 16 moments is 68, and `PER_BATCH` is 30, so a third helper would start for only 8 moments. Try
   34 per helper, and keep 30 if the answers get worse.

`run.py zoom`, the eventfinder helpers, `run.py events` and the critic need no change: they get more of the same moments.
The picture scan does not change, so `SCAN_V` stays and old scans still work.

## Tests
- Unit tests in `tests/test_clipkaro.py`, class `EagleEye`, on made-up numbers:
  - a mark in a stretch with no sound jump becomes a moment;
  - today's moments are all still there when marks are added;
  - no moment from a mark in a break screen or within 20 s of a reader spot;
  - the limit holds with 100 marks;
  - no `cues.json`, an empty `bursts`, or `"eagle_eye_marks": false` gives exactly today's list.
- The check on real files, on a copy of the stream above: `run.py eagle <copy> --show` lists the hospital and the kayak
  chase. Then `zoom` and the helpers on the new rows only. Write down how many they call "clip".
- The same on a copy of the other stream: the list is the same with the setting on and off.

## Docs to update
`docs/usage.md` (the Eagle Eye part and the settings table), `docs/troubleshooting.md` (a missed moment),
`docs/architecture.md`, `docs/since-v1.1.md` (⬆, and ⚠ for the usage), `CHANGELOG.md`, `docs/test-list.md`, and the
docstring of `clipper/eagleeye.py`.

## Cost and risk
- **Claude usage:** an estimate from CK-005's measured cost ($1.28 and 0.16 M new tokens for 52 moments). 16 more rows
  are about $0.4 to $0.65 and 0.05 to 0.08 M new tokens, about 2 percent of that stream's run. Measure it before release.
- **Time on the laptop:** almost none. The marks are already saved by `fetch`.
- **Risk:** a shooting game may be full of marks. The limit keeps the list short, and the strongest marks go first.
- **Not covered:** a scene the sound model never marked, like the car crash at 1:23:36.

## Changes while building
- **Step 0 (22 December 2026):** one more search found no newer sound model that replaces the one we use, so the marks
  stay as they are.
- **15 new moments, not 16.** The surest marks go first, so 50:49 is taken before 50:39 and 51:06.
- **A mark's row is centred 3 s after its start** (9 s before to 9 s after). The usual row ends 6 s after, which cuts a
  shootout short.
- **"14 of 16 are action" was too kind.** That was Claude's own look, counting any shooting. The helper, which decides in
  a real run, called 4 of 15 clips. For comparison, CK-005's 52 moments gave 8 clips.
- **30 moments per helper stays.** Trying 34 needs its own paid test to save about $0.25 on a long stream.
- **The other stream** was checked by running `marks()` on its real `cues.json` (no marks, so nothing is added). The
  picture scan was not run for it.
