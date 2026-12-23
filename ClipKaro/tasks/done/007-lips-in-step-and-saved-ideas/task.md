# CK-007: Lips and voice stay together, and "more clips" shows every good idea

- **Status:** done
- **Project:** ClipKaro
- **Kind:** fix (both faults found by Claude while making clips)
- **Size:** two small fixes in one window
- **Asked:** 23 December 2026, in the chat where ClipKaro clipped the owner's film review
- **Approved:** 23 December 2026: "yes, fix ClipKaro", then "yes, fix the saved-ideas list too"
- **Spec:** [spec.md](spec.md)

This record was written after the fixes were built, at the owner's wish. Small fixes normally need no task.

## What you want
- The lips and the voice match in every clip, also right after a cut.
- "More clips" offers every good idea that is still left, in its best version.

## Why
- **Lips and voice.** Two of the first eight clips of that review had a picture 0.38 and 0.47 seconds shorter than their
  sound. The lips ran ahead of the voice after a join, or the last moment was missing. Of 108 clips on the laptop, 4 had it.
- **Saved ideas.** Six good ideas were left after those eight clips. The list showed only two of them, and next to them
  the unimproved versions of two others.

## Done when
- A piece whose camera changes near its edge comes out with picture and sound of the same length.
- `python run.py more <project>` on that review lists all six ideas, each in its improved version.
- No project on the laptop loses an idea it showed before.
- `python run.py test --full` passes, with new tests for both.

## The way back
The commit before. Both were faults, so there is no setting.

## Not in this task
- Making the two older clips with the lips fault again: they were already posted or scheduled, and the owner said no.

## Result
23 Dec 2026. ClipKaro commits `ba29808` (lips and voice) and `b48e276` (saved ideas) on `develop`, released as v3.4.2
(`e5b63ed`).

- **Lips and voice:** the new test fails on the old code (40 pictures instead of 50) and passes on the new. The six clips
  made after the fix have picture and sound of the same length.
- **Saved ideas:** compared before and after on 39 projects: 97 ideas offered became 104. Seven hidden ones came back
  and none was lost. All six ideas of that review are clips now.
- `python run.py test --full`: 278 tests pass (4 new).
