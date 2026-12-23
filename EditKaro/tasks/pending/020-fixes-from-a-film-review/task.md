# EK-020: Fixes from a film review edit

- **Status:** approved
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
