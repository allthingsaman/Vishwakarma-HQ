# EK-020: Fixes from a film review edit

- **Status:** done (24 Dec 2026, both phases; two checks need the owner's Resolve)
- **Project:** EditKaro
- **Kind:** bug fix
- **Size:** big (two phases, one window each)
- **Asked:** 23 Dec 2026, in the session after his full edit of a film review
- **Approved:** 23 Dec 2026: "I am approving this, your task and all"
- **Spec:** [spec.md](spec.md)

## What you want
The things that went wrong inside EditKaro during the edit, noted then and fixed now, so the next edit does not hit
them again. Nothing here changes how an edit looks.

## Why
Each cost time in the edit or showed something wrong. The list, with where each one is, is in the spec.

## Done when
- Each fix in the spec has a test that fails before and passes after.
- A second build in Resolve keeps one project and adds a timeline "v1 my edit (2)"; the Deliver page shows the quality
  that was asked for, or the Console says plainly to set it by hand and where.
- EditKaro's own tests pass (`python run.py test --full`), with a new test for what changed.

## The way back
The previous commit of each fix (one commit a fix).

## Not in this task
Speed (EK-016, EK-017), the library (EK-018), new defaults (EK-019).

## Result
- **Phase 1, the edit's own files (23 Dec 2026, EditKaro commits 207172b to 9a73dcb and the docs after them, on
  `develop`, one commit a fix):** all 13 fixes are built, each with a test that failed before and passes now.
  - Checked on a copy of the last edit: its storyboard (205 beats; its graphics and its clips with
    bars compared, old and new) and `export`:
    the same length; 12 clips that started or ended on a flash of another shot are mended, 4 shots used twice are
    named, nothing else changed. The edit itself was not touched.
  - Nothing changes how an edit looks unless asked: a rating's `"size"` and three words left and right of the head
    (`"split"`) are new choices, not defaults.
  - Not possible as written: the pictures of a post on X with only pictures. X answers "not allowed" for its data;
    EditKaro now gives the post's words and says what to do (the picture's own address works as a link).
  - Two made-up projects' rows were in the owner's findings (32 rows): taken out, with a copy of the library kept first.
  - Different from the spec: spec.md, "Changes while building". EditKaro's full tests pass.
  - Open: [ ] the owner's next edit: `docs/test.md` in EditKaro, "EK-020, phase 1".
- **Phase 2, Resolve and the helpers (24 Dec 2026, EditKaro commits 15cb30b and e8296de, on `develop`):**
  - **14, the button:** it opens the project of that name whatever its capitals, and adds "v1 my edit (2)". `resolve` prints
    the real names. The cause was a project the owner had named with a capital letter: Windows calls it the same name (it can't
    be made), Resolve another one (it can't be opened), so the button made "2" and "3".
  - **15, the Deliver page:** Resolve 21 with an NVIDIA card takes no bitrate from a script and gives no way to read it back. The
    Console and `resolve` now say what to set, where, and which "Estimated File Size" to look for; `final` says so when an
    export has more than 1.5 times the rate asked for.
  - **16, the helpers:** `python run.py access` names a folder where a helper would stop at a permission question; `--allow`,
    `install.py` and the move to another drive add EditKaro's own folders.
  - Checked with Resolve's own script engine and a stand-in Resolve, and against the owner's real project list (only read).
    The three tests for the button fail on the old one. EditKaro's full tests pass.
  - Open: [ ] two clicks in the real Resolve; [ ] the boxes' names and the file size on his Deliver page (`docs/test.md` in
    EditKaro, "EK-020, phase 2").
