# Spec EK-055: eight small faults from the last stream videos

- **Written:** 2 Jan 2027
- **Research last checked:** 2 Jan 2027 (the code was read; nothing here needs a new library or model)
- **Code:** EditKaro, built on `develop` (e3cb0b3 or later)

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Start here (a fresh window)
1. Read [NEXT.md](../../../../NEXT.md), "Rules for every window". Work in your own copy of the code (`ek-055`).
2. This window needs no graphics card, except for point 3's one trial.
3. The notes the points come from, in the editor's own words: `D:/EditKaro/night-work/small-faults-notes/*.md`. Much in them is built already (31 December and 1 January, see `CHANGELOG.md`); only the eight points are open.

## Step 0: research again
Not needed beyond reading the code as it is on the day: everything here is EditKaro's own logic.

## What we know
### The code today
1. **Line on the face:** `editkaro/funplace.py` has the places of views and jokes (`on_the_way`, `notes`); the quiet place for a busy picture (`"joke_calm_place"`) is the pattern to follow: another usual place of the design, and `"where"` always wins.
2. **The judge's memory:** `editkaro/funjokes.py`, `judged()` compares the place by its word or line (`place`, `same_place`, `NEAR_S`). A joke that hangs on the next word has another place, so its answer is lost although the ideas are the same.
3. **Opening words:** `editkaro/teaser.py` and `teaserwords.py` write them from `transcript/words.json`. A second hearing exists: `editkaro/unclear.py` (`--listen`).
4. **The opening's trimmer:** `editkaro/opening.py`, `trimmed()`: every run of his words (`runs`) is kept whole when a hole begins or ends in it.
5. **Stops:** `editkaro/fun.py`, `stop_at()` and `quiet_from()` know his speech; `gameviews.near_words()` already reads when the game writes a line.
6. **Used before:** `editkaro/funlib.py`, `lately()` reads the table `fun_uses` of the library by project name; `fun.py` prints "was in ... too". On 2 Jan 2027 the table held 257 rows of four versions that were deleted that day.
7. **Spelling:** `editkaro/captions.py`, `_word()`: a word with `"fixed"` is shown as it was written and skips `respelled()`. Checked on 12 finished videos: "kuchh" and "ismen" are left only at corrected words. "paagal" and "bhaagy" are missing from `RESPELL_MORE`.
8. **Ready or not:** `editkaro/autopilot.py`, `check()`: the line about the opening's look asks every video, also one from before the look existed.

### The evidence
Local only: the finished stream projects in `D:/EditKaro/output` (read only; copy the small files: json, txt, npz).

## The plan
A commit after every point, each with its test.
1. Move a written line to its design's next usual place when a large face stands there at that second; `polish --build` says it. Setting `"joke_off_face": "new"`.
2. `judged()`: the same ideas, and the second differs by less than 5 s, and no cut of the picture lies between: the answer stays.
3. Words that stand large in the opening: odd ones (the same word three times or more in a row, a word over one second, a low probability) are heard again by the second model, only those seconds. Both agree: taken over. They differ: named in
   `stream <video> --opening`, never changed silently. Setting `"teaser_hear_twice": "new"`.
4. `trimmed()`: a run of up to three small words (`data/ordinary_words.txt`, the small ones and "bhai", "are", "kya") is no reason to keep seconds the fresh look called empty, unless it is the part's own line (`"line": true`). Setting `"teaser_small_words": "new"`.
5. `stop_at()`: the end of a game line that is on the picture at that second counts like the end of his sentence, within the same limit (`MAY_MOVE_S`). Setting `"stop_after_game_line": "new"`.
6. `lately()` leaves out a project whose folder is gone and that has no finished video kept elsewhere (`finished-videos`, `final`); `fun --forget-version <project>` writes it down for good. Nothing else in the library is forgotten.
7. A corrected word gets the house spelling where the correction was Claude's; one that the owner typed himself (`unclear --fix`, the watch page) stays letter for letter. `RESPELL_MORE`: paagal = pagal, bhaagy = bhagya. "Ismen" at the start of a sentence too.
8. `for_new` decides whether the opening's look may be asked for.

## Tests
- In the test files that exist: `test_funjokes`, `test_opening`, `test_teaser`, `test_spelling`, `test_fun`, `test_autopilot`. Made-up examples only.
- On copies of the two last stream videos: `polish --check` and `--build` before and after, letter by letter, except at the places named above.

## Docs to update
`docs/usage.md` (the settings), `docs/knowledge/gaming.md` where a rule of the editor changes, `CHANGELOG.md`, one line in `CLAUDE.md` (not explained there: the helpers read it).

## Cost and risk
- About 2 to 3 hours, about 2 million tokens. No download. The graphics card for a few minutes (point 3).
- Risk: point 4 could take a word he wanted. So only small words, never the part's own line, and the cut says what it took.

## Changes while building
