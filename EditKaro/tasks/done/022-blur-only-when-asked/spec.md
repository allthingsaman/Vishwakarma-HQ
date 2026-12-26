# Spec EK-022: The background blur only when you say yes, and with the best model

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- **Today's model:** Robust Video Matting (ResNet-50, ONNX, through DirectML). Its code is GPL-3.0; EditKaro only downloads
  the model file.
- **Best candidate: [MatAnyone-E](https://github.com/Shuyun-Wang/MatAnyone-E)** (ICLR 2027, last changed 23 Dec 2026). Its
  [paper](https://arxiv.org/pdf/2610.35724), table 2 and 9: at 1920 x 1080 it needs 1.66 GB of card memory (about 1 GB
  compiled), 3 GB at 1440p, 6.1 GB at 4K; 19.8 pictures a second on an RTX 3090. It says it keeps thin hair better, and
  makes about half the error of SAM2Matting on one benchmark (MAD 1.62 against 3.16). Its own numbers: not measured here.
- **Second: [SAM2Matting](https://github.com/FudanCVL/SAM2Matting)** (ECCV 2026), the small one: 3.6 GB at 1080p in its paper,
  so tight on a 4 GB card.
- **MatAnyone 2:** the two papers disagree on its memory at 1080p (5.5 and 13.7 GB). Too big either way.
- **Licences:** MatAnyone-E: S-Lab 1.0, SAM2Matting: CC BY-NC. Both non-commercial. So such a model is **never the default of
  the public repo and never shipped in it**: it is switched on in `settings.local.json`, downloaded from its makers, and
  EditKaro prints its licence line once. The owner chose this for his own computer.
- Both need PyTorch with CUDA (several GB) and a mask of the first picture. Today's model can make that mask.
- **By hand in DaVinci Resolve 21.1** (its installed manual): Magic Mask v2, Lens Blur, CineFocus and the IntelliTrack point
  tracker are marked "Studio Version Only". Power Windows with the window tracker, and the effect "Defocus Background", are
  not marked; the effect needs a mask, from a Power Window in the free version. Not tried yet in the free version.
- **Blur added after he edited by hand:** Resolve's scripting has `MediaPoolItem.ReplaceClip(filePath)` ("replaces the
  underlying asset"). Its README says the functions cover the free and the Studio version, and that Studio ones fail in the free
  one; it doesn't say which this is. A blurred copy with the same length and timing as the recording could be swapped in under
  his edit. Not tried.

### The code today
- `bgblur.py`: `wanted()` (line 747: `"auto"` = a busy room), `export_note()` (773), `minutes_for()` (765), `talking_spans()`
  (484: everything on V1, also under full-screen clips), `make()` (572: one file per stretch, kept, so a second run makes only
  new stretches), `test()` (847: before and after in one picture, the 4 longest clips), `SPEED` (68).
- `export.py` 1062-1066: the reminder to blur a busy room.
- Time per picture, measured on his card (`docs/research.md`, section 18): the model 0.063 s a look (every other picture), the
  outline 0.059, the blur 0.026, the packing 0.010; 0.104 in all. Only the model runs on the card.
- No row in `blur.json` says "keep this scene sharp".

### The evidence
Local only: EditKaro's `output/*/blur/blur.json` and `output/*/timeline.json`. On the last 16-minute edit 6.9 of 15.8 talking
minutes lie under full-screen clips: about 1 h 05 to 1 h 15 of blurring instead of 1 h 47 (worked out, not timed).

## The plan
**Phase 1: only when asked, only where it shows**
1. Settings `"background_blur": "ask"` is the new default; `"auto"`, `"always"` and `"off"` stay. `wanted()` is true for `"ask"`
   only after his yes (project.json `"background_blur": true`). `export_note()` says nothing about a busy room under `"ask"`.
2. `blur <project> --offer`: picks one hard moment (a raised hand, hair against the room, the most movement: `gestures` has
   them), writes `blur/BEFORE.jpg` and `blur/AFTER.jpg` and a close-up of the edge, and prints the minutes. A plain wall:
   it says so, and nothing is asked.
3. `visible_spans()`: `talking_spans()` minus what full-screen V2 clips hide (half a second kept on each side) and minus the
   scenes he named (project.json `"blur_keep_sharp"`, times or line numbers). In the copy, the hidden parts are packed
   **unblurred**, without the model: his clips on V1 stay in one piece. `missing()` tells when a hidden part became visible.
4. The question: in the full-edit and storyboard skills after "approved"; in the edit-video skill (the clean cut has no
   storyboard) before `resolve`. "Blur it" or "no blur" in his first message is the answer, and nothing is asked. After a yes:
   `blur`, `polish --build` (the held last frame), `export`, then `resolve`.
5. After a no, one line: in the free version, a Power Window around him, tracked, with Defocus Background; soft edges, no
   automatic mask; Magic Mask is Studio only.

**Phase 2: the best model, on the card**
6. A trial on three 10-second pieces of his recording (hair, fast hands, the neck and what hangs near it):
   today's model, MatAnyone-E at 1080p and, if it fits, SAM2Matting. Stills side by side for him; seconds a picture and card
   memory for each. PyTorch goes into a folder of its own next to the other models, never into `.venv`.
   PyTorch is for the trial. If the winner can be turned into an ONNX file with the same picture, EditKaro runs that and PyTorch is
   deleted again: about 100 MB more on his computer instead of several GB, and nothing more for anyone else (the owner asked on 25 Dec
   what several models do to EditKaro's size: only the one that is used stays).
7. The winner behind `"background_blur_model"` (default: today's). The first mask from today's model; a new one when he leaves
   the picture and comes back. Out of card memory: today's model, and one line that says so.
8. The outline and the blur on the card too, if the pictures come out the same (compare as EK-016 did) and it is faster.
9. Before the long run, both models' outlines are compared at 12 hard moments. Where they differ much at hair or hands, a
   close-up is shown to Claude first, and to him when it is unsure.
10. A trial in his Resolve of `ReplaceClip` on a copy of a project. If it keeps his cuts and zooms: a second script, "EditKaro
    add blur". If not, the docs keep saying: decide before you edit by hand.

## Tests
- `tests/test_effects.py`: nothing blurred under `"ask"`; the yes; the spans with a full-screen clip, a small picture, a shot
  without him and a named scene; the two JPGs; a model that fails falls back.
- Update the tests that expect the old default (`test_effects.py`, `test_handoff.py`).
- On a copy of the last edit: the minutes it says against the minutes it takes (`timing`).

## Docs to update
`README.md` ("The background blurred"), `BE-SMART-USER.md` (the reason: about 6 minutes per minute of 60 fps talking, so decide
once at the end), `CLAUDE.md` (two places), the owner's `CLAUDE.local.md` (its line "apply the blur filter by default", in his
words), `data/editing-playbook.md` rule 27a, the edit-video, full-edit and storyboard skills, `docs/usage.md`,
`docs/user-guide.md`, `docs/knowledge/broll-research.md`, `docs/research.md`, `docs/test.md`, `run.py`'s help, `CHANGELOG.md`.

## Cost and risk
Heavy jobs: the trials (one at a time, on the card). Downloads of several GB: ask him first, and check the free space.
- If he shortens or moves a clip in Resolve, the room under it is sharp there. He knows and chose it.
- The better model may be slower on his card than today's 0.104 s a picture: he sees both the stills and the minutes, then chooses.

## Changes while building
**Phase 1 (25 Dec 2026)**
- **Step 0:** searched again on 25 December: nothing newer that changes phase 1.
- **The AFTER picture is a real blur, not a still.** `--offer` blurs 3 seconds the way the copy is made. So the picture is what he gets, and the
  minutes come from the speed of his computer at that moment. It takes 2 to 2 and a half minutes. The hard moment: of 12 spread over what the
  edit shows of him, and his gestures, the one where the model is least sure along his outline.
- **It saves less than guessed:** about 87 minutes instead of 114 on the 16-minute edit (the guess was 65 to 75). The edit has 135 separate
  stretches of him, and the half second kept on each side of every clip adds 2.7 minutes of video to the 9.0 in which he is seen.
- **`visible_spans()` became its own file, `editkaro/seen.py`.** A hidden stretch under 1 second is blurred with its neighbours. A shot without him
  counts from 2 seconds. A named scene ending within 0.75 seconds of a cut goes to the cut. A stretch with nothing to blur is not copied:
  its clip shows the recording.
- **A bug found:** a phone's pictures don't come at exactly 60 a second, and the old way of reading could start a stretch one picture late, so
  the picture ran one frame ahead of the voice. New copies are read by the recording's own clock. Old copies stay valid and are not made again.
- **Two options more:** `--yes` (a yes given early, kept until the end) and `--keep-sharp "L12-L18"` (writes `blur_keep_sharp`).
- **`resolve` exports again by itself** when the answer came after the export.
- **The new tests are in `tests/test_blur.py`,** not in `test_effects.py`. The old tests of the default now set `"auto"`.
- **`"auto"` and `"always"` blur all of his talking, exactly as before,** also under the clips. `"background_blur_visible_only"` set to `true` or
  `false` wins over that; not set, only `"ask"` leaves the hidden parts out.
- **For phase 2:** `outline()` in `bgblur.py` is the one place where another model goes in. But the small cuts in his hair and arm come from the
  step after the model, which cuts away whatever matches the learned wall (seen by switching that step off at two moments). A better model alone does
  not mend them.

**Phase 2 (25 Dec 2026)**
- **The trial (step 6)** ran on pieces of 5 to 45 seconds, four models and versions. MatAnyone-E won; SAM2Matting was as good and 2.5 times slower. As
  three ONNX files (109 MB, 1280 x 720) it needs no PyTorch and 1.4 GB of the card. At 1920 x 1080 it took twice as long and looked the same.
- **The better model starts from one good moment of each recording,** not from the first picture of every stretch: it keeps its first
  picture in memory to the end, so a bad first one spoils everything after it.
- **The small cuts were the wall step, for both models.** The new rule: where the model is sure of him (0.9 and more), the wall never cuts. Today's model
  loses 28 to 99 % fewer pixels of him at the six pieces measured, the better one 90 to 100 %.
- **Step 8, both ways measured.** The outline and the blur are faster alone on the card (15 ms against 22), but not in the whole run (71 to 74 ms a
  picture against 55), because the model needs the card at the same time. They were written again for the processor instead (62 to 22 ms).
  Laying the room over the picture did move to the card (29 to 17 ms).
- **Step 9 found a real fault:** the better model did not see a hand that came in from the side. A small check at every picture (skin colour, outside the
  outline, not the learned wall) now asks today's model, and gives the hand back. A dark sleeve alone in the picture is not given back.
- **When the comparison runs:** at the start of every recording, from the real run's own models, about 20 seconds. It writes a close-up only where they
  differ in something that matters, and never stops the run.
- **Left out: his black watch in front of a black backpack.** The idea gave 12 patches of him and 162 of the room in 480 pictures.
- **Vertical video:** the model takes 16:9 only. A vertical recording is done by today's model, and one line says so.
- **Found by trying a vertical recording:** the blur worked on it nearly twice as big as it is, and learning the wall took 10 GB of memory. Since
  1.1.5, so for today's model too. It is worked on at its own size now: 9 seconds in 1 min 45 s.
- **Every way the better model can fail was tried in a real run:** no room on the card, the card stopping in the middle, files missing, a
  vertical recording. Today's model did it each time, and the next run made only those parts again.
- **Step 10 was not tried** (it needs DaVinci Resolve open). The steps wait in EditKaro's `docs/test.md`.
