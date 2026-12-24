# Spec CK-007: Lips and voice stay together, and "more clips" shows every good idea

- **Written:** 23 December 2026, after building (this is the record of what was done)
- **Research last checked:** 23 December 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.

## Step 0: research again (always, before any code)
Done as part of finding the fault: the same ffmpeg commands were run on the laptop's ffmpeg 7.1.5, with and without the
fix. No outside library or model is involved.

## What we know
### Research
- In ffmpeg 7.1 the `setpts` filter no longer passes the frame rate on. `tpad`, which holds a frame still, needs a frame
  rate to know how many frames to add. Without one it adds nothing and gives no warning.
- The laptop got ffmpeg 7.1.5 on 6 November 2026, so only clips made after that can have the fault.

### The code before
- `clipper/cut.py`, `edge_hold_filter`: when the camera changes in the first or last half second of a piece, one frame
  is held still so no flash is seen. It used `setpts` and then `tpad`, so the held frame was silently left out.
- `clipper/more.py`, `ideas`: the critic names ideas s1, s2 and so on, and starts again at s1 in every round. The list
  compared a clip's name from the last round with names from the round before, so a finished clip could hide another
  idea. When one idea had two repairs, the weaker one could replace the better.

### The evidence
The owner's film review of 23 December 2026, and 39 projects with saved ideas, all in ClipKaro's `output/` on the laptop.

## The plan
1. `edge_hold_filter` gets the frame rate and puts `fps=` right before `tpad`.
2. `ideas` treats a name as valid only inside its own round, and looks up where a repaired idea came from in the rounds
   before it. An idea counts as cut only when a clip really shows some of it.
3. An idea from an older round whose name is taken again is listed as `r1-s5`. `cut --check` knows those names.

## Tests
- `tests/test_clipkaro.py`, class `EdgeFlash`: a real small render that counts the frames.
- `tests/test_clipkaro.py`, class `MoreClips`: three tests with made-up rounds, repairs and names.
- On real files: the list before and after on 39 projects, and the lengths of picture and sound in the new clips.

## Docs to update
`CHANGELOG.md`, `docs/since-v1.1.md`, `docs/architecture.md` and `docs/test-list.md`. All done.

## Cost and risk
No extra Claude usage and no extra waiting. Clips without a camera change near an edge are cut exactly as before.

## Changes while building
None.
