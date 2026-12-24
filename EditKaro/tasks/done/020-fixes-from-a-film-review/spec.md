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
**Phase 1 (23 Dec 2026)**
- **1:** the size of a clip's black bars is measured once and remembered (`resolve/fit/boxes.json`), so the storyboard, the
  critic and `export` agree and none measures twice.
- **2:** effects got the code in their names too, and the preview's and the storyboard's own "did anything change"
  checks see it: a changed graphic asks for a new yes. Old files are not deleted at a build (an older timeline in
  Resolve plays them); they go with `cleanup`. Projects built before keep their names while nothing changes.
- **4:** both: `polish --check` prints a NOTE for three words behind the head, and `"split": true` puts them left and right
  of it. The head's width is the share the other graphics already keep free (0.14 of the picture's width on each side),
  not measured again. With no room on one side, or in a vertical video, the words stay as before and the build says so.
- **6:** a module of its own, `clipedges.py`, with a setting (`"clip_edges"`). EditKaro's own shot finder was too slow for
  it (2 minutes for 150 clips) and wrong on 60 fps uploads that repeat frames, so it reads small pictures of the edges
  only (about 40 s the first time, 1 s after). A clip is moved inside its shot; when the shot is too short, it is made
  shorter, only next to the face; else it is named. A cut between two very similar pictures can be missed.
- **9:** the cause was word numbers that moved when the captions' spelling was changed; times are used now. The spoken
  instructions had the same fault and are mended too.
- **10, a post on X with only pictures:** not fetched. X's page data answers 403 without a login; its public embed
  gives the words only. A login or a paid key was not added for this.
- **11:** in `move.py` only; `cut.py` was right.
- **13:** the rows came from tests started without the test command's switches. The switches now sit in the tests
  themselves; `learn <name> --forget` takes a made-up video out, never one that is still in `output/`.
- **Seen on the way, not in this task:** two test classes (`test_search_memory`, then `test_editkaro`'s
  `BrollSourceNames`) fail when run in that order by hand; the test command runs them in an order that passes.

**Phase 2 (24 Dec 2026)**
- **14:** the cause was not the button's order of steps but capitals in the name (see the Result). The names `resolve` prints are
  read from Resolve's own project files, only looked at.
- **15, not possible as written:** "set the rate control to a bitrate and the number". Resolve 21.2.1's scripting notes
  (27 Nov 2026) have only `VideoQuality`; its own record of a real export shows that the NVIDIA encoder keeps rate control and
  bitrate in a list of its own, which that setting does not reach. A preset file could carry them, but its format is written down
  nowhere, and a wrong one could change other settings. So the second half of "Done when" is what was built: said plainly.
- **15, more:** `final` measures the finished export too, so a file four times too big is never a surprise at the upload.
- **16:** Claude Code allows a change only when both the link and the place behind it are allowed
  ([its permission rules](https://code.claude.com/docs/en/permissions)): that is why the helpers stopped after the move.
  `access --allow` runs only with the owner's yes during an edit; `install.py` does it by itself.
- **The button's log** was not written since Resolve 21.2.1 on Windows; it now tries every way that version offers.
