# Spec EK-020: Fixes from a film review edit

- **Written:** 23 Dec 2026
- **Research last checked:** 23 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Step 0 for the Resolve fixes only: read the scripting notes of the installed Resolve (its Developer folder) for the
render settings names of version 21 (the bitrate key, "Rate Control") and how a project is found by name.

### The code today
Every line below names its file; details are in the last project's `later.md`.

### The evidence
Local only: the film review edited on 22-23 Dec 2026 (EditKaro's `output/`, that project's `later.md`, `decisions.md` and `studio/corrections.jsonl`).

## The plan
**Phase 1, the edit's own files**
1. The storyboard: a still of a moving graphic is taken when the graphic is complete; clips are drawn as `export`
   will show them (bars cut, blur behind); a teaser line shows no graphic that stays out of the opening
   (`storyboard.py`).
2. Changed text or graphics get a file name with a short code of their content, as `resolve/fit/` does, so Resolve and
   the picture caches never show an old one (`polish.py` overlays, `graphics.py`, `critic.py` `on_screen`).
3. A graphic exactly as long as the shortest allowed is no longer dropped by rounding (`graphics.py` build).
4. The rating graphic gets a `"size"`; three words behind the head split left and right of it or `polish --check`
   warns (`graphics.py`, its page files).
5. `fit.py` `picture_box`: bars measured by rows that are mostly picture, so a logo in a bar does not stop the cut.
6. `broll --place`: the first and last 0.45 s of every clip checked on the sharp file for a flash of another shot, a
   black frame or an end card, and moved; the same shot chosen for two places is named (one sheet of all picks).
7. `mine/P8.source.txt` names where a hand-made file came from; `credits.md` uses it.
8. `broll --again` deletes only its own `judge-NN` files.
9. `critic.py` `fumble_left`: a stumble already cut is no longer called "still in".
10. `reader.py`: `"film"` as plain text is accepted. `assets.py`: a post with only pictures is fetched.
11. `move.py` / `cut.py`: no 0.25 s leftover piece when a part is split inside a sentence.
12. The planner writes "Your ..." on the cards the creator reads.
13. The learning round offers nothing from made-up projects: its findings named `lt` and `lt2` come from tests or
    demos; find how they got into the real findings and keep them out (`learn.py`, the tests' cache folder).

**Phase 2, Resolve and the helpers**
14. The button: a second build reuses the project of that name and adds "v1 my edit (2)"; `resolve` prints the real
    names (`EditKaro.lua` `pick_project`, `resolve.py`).
15. The Deliver page: set the rate control to a bitrate and the number asked (`export_kbps`), read it back, and say in
    the Console when Resolve did not take it (`set_quality`). The docs show the menu of version 21 ("Rate Control").
16. Before a long run alone: the skills check that helpers may write in the working folders; moving EditKaro's
    material to another drive adds that folder to the local permission file (`install.py`, the drive move).

## Tests
- Unit tests: one per fix, in the test file of its module, with made-up examples.
- The check on real files: the storyboard and `export` on a copy of the last project; one real build in Resolve by
  the owner (the two Resolve fixes can't be tested without it: `docs/test.md` gets the boxes).

## Docs to update
`docs/resolve.md` (the Deliver page of version 21), `docs/test.md`, `docs/usage.md`, `CHANGELOG.md`.

## Cost and risk
Two windows. Risk: the Resolve fixes depend on what its scripting accepts; when it accepts nothing, the honest
message is the fix.

## Changes while building
