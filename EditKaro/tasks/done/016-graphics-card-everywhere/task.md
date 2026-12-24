# EK-016: The graphics card everywhere, and a faster full edit

- **Status:** done (24 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature (speed)
- **Size:** big (in phases, one window each)
- **Asked:** 23 Dec 2026, in the session after his full edit of a film review
- **Approved:** 23 Dec 2026: "I am approving this, your task and all"
- **Spec:** [spec.md](spec.md)

## What you want
In your words: "we are going to use graphic card at all the places where it can be used, because we want to optimize
the time duration for the edit. Currently it is like 4 to 5 hours without the review and re-edit, but I want to make it
less. I know better graphic card perform better, but still a entry level graphic card should do better."

- Every step that can run on the graphics card runs there by itself, when the card is free.
- EditKaro measures every step of an edit, so we see where the time goes and can prove each gain.
- Steps that don't need each other run at the same time, without overloading the laptop (14 GB memory).

## Why
Measured on the last full edit (a 23-minute recording, 131 B-roll places, an entry-level NVIDIA card):
- about 1 h 20 min from the recording to the storyboard before B-roll (part of it waiting for answers);
- the B-roll search: 4 h 15 min, about 2 h 6 min of it the card looking at pictures (that part moved to the card
  during the edit and became about 4 times faster; before, the card sat at 0 %);
- judges and the critic: about 1 h 10 min; each rebuild after a change: about 8 min (4 of them listening to the joins).
Four models still run on the processor only (cleaning the voice, the search by meaning, the sound check, hands and
face), and most of the small video jobs (the blurred copies, the teaser, the stills) decode and encode on the processor.

## Done when
- `python run.py timing <project>` lists every step of that edit with its minutes, and which ran on the card.
- `python run.py gpu` lists every model and video job with "card" or "processor", and why when it is the processor.
- On the same recording, the steps moved to the card give the same answers as before (a test compares them) and the
  whole edit, without the internet part, is at least 30 % faster than the numbers above.
- EditKaro's own tests pass (`python run.py test --full`), with a new test for what changed.

## The way back
One setting per group, all on by default: `"vision_gpu"` (there already), `"models_gpu": false`, `"video_gpu": false`,
`"steps_together": false`. Each gives the processor path back.

## Not in this task
The B-roll search's waits for the internet (EK-017). A better card or a paid cloud computer. Resolve's own export speed.

## Result
- **Phase 1, the stopwatch (23 Dec 2026, EditKaro commits d572564, 7a71e5f, 6bcbc90, 8b5de3a and the docs after it, on `develop`):**
  - `python run.py timing <project>` lists every step of an edit with its minutes, how often it ran, and card or processor;
    under it the time steps side by side saved, the time a page waited, the time between the steps, and breaks. EditKaro
    measures by itself from now on; edits made before have no times.
  - `python run.py gpu` lists all 14 models and 11 video jobs with "card" or "processor" and why: 9 of 25 are on the card
    today. It starts the models that should be there, so the list is what really happens.
  - `editkaro/card.py` is the one place a step asks for the card; phases 2 to 4 build on it. **Nothing moved to the card yet and
    nothing is faster yet:** that is phases 2 to 4.
  - Checked on Windows, on a copy of one minute of a real recording: the old and the new code gave the same gestures,
    blur stills and picture fingerprints, to the bit. The Linux path is tested with made-up sessions only.
  - Different from the spec: spec.md, "Changes while building". All tests pass, with 14 new ones.
- **Phases 2 to 4 (24 Dec 2026, EditKaro commits 25ad5c7, 728e686, cd1c6b5, 997fe8b and the docs after them, on `develop`):**
  - **Measured on Windows, on a copy of the last edit (16 minutes, 4K 60 fps), old and new code on the same files:** the reader, the
    export, the last checks and the critic took 21 min 42 s before and 13 min 26 s now, 38 % less. The internet part and the time helpers
    think are not in these numbers.
  - The results are the same: every picture compared (242 for the reader, 205 for the storyboard, 395 for the critic, 12 black-and-white
    clips) and the Resolve timeline bit for bit; hands and face the same in all 7,031 pictures compared.
  - `python run.py gpu` lists every model and video job with "card" or "processor" and why; `gpu --try` measures the small models again.
  - `python run.py together <project>`: the last checks at the same time, when they fit into the memory.
  - All tests pass, with new ones for each part (`tests/test_card.py`, `tests/test_together.py`, `tests/test_finalcheck.py`).
  - On Linux only the tests with made-up sessions ran; nothing was measured there.
  - Open: [ ] the owner's next edit measured from start to end (`timing`), against the 4 to 5 hours of before (`docs/test.md` in EditKaro).
