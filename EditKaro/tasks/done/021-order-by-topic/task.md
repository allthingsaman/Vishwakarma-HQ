# EK-021: Story order: arrange a video by topic, with a trailer-style opening (only when asked)

- **Status:** done (24 Dec 2026; his ear on the joins waits for his next video)
- **Project:** EditKaro
- **Kind:** feature (optional, off unless asked)
- **Size:** one window
- **Asked:** 23 Dec 2026, in the session after his full edit of a film review
- **Approved:** 23 Dec 2026: "I am approving this, your task and all"
- **Spec:** [spec.md](spec.md)

## What you want
In your words: "if user want it, then it only can use it on the video, because sometimes user don't want AI to
rearrange ... we will keep this as an optional feature."

- When you ask for it, EditKaro puts a video in order by topic: a thought added later joins its topic, recordings made
  in several parts become one story, the strongest topic can come first.
- With it, a short trailer-style opening from several lines of the video, then your TV beep.
- You see the new order as a short list and say yes before anything is cut.
- Its name: **Story order** (his choice, 23 Dec 2026: "you could use story order").

## Why
The last video was recorded in four parts with later thoughts about earlier topics. It was arranged by hand: one
stretch at a time with `move`, and the opening with a list of hook lines. You liked the result ("The order you make, I
like that"). Doing it by hand took about an hour and many small steps.

## Done when
- `python run.py arrange <project>` writes the offered order (topics, which lines move, the opening lines) and prints
  it as a short list; nothing changes until `arrange <project> --approve`.
- Without the ask, no edit is ever rearranged (a test: a full edit of a made-up recording keeps its order).
- `arrange <project> --undo` gives the recorded order back.
- EditKaro's own tests pass (`python run.py test --full`), with a new test for what changed.

## The way back
Off by default (`"arrange": false`); `arrange --undo` for one video.

## Not in this task
Rearranging without his yes. Rewriting or generating speech. Sounds between the opening's lines (a later idea).

## Result

Built on 24 Dec 2026 (EditKaro commits 718fd17 and 2c3375b, on `develop`).
- `python run.py arrange <project>`: his list in at most 12 lines (which topic plays when, which later thoughts join it with the time
  in his own recording, the opening's lines), and the lines for Claude to check. `--approve` plays it and makes the cut again; `--undo`
  gives the recorded order back.
- Without the ask nothing is ever rearranged (a test). Settings `"arrange": false`.
- **On a copy of a real 24-minute recording in four parts:** the offered order agrees 95.5 % with the one made by hand (the recorded order:
  92.2 %); all 3,540 kept words were there after the yes; the undo gave back exactly the same 74 clips. The yes takes 12 seconds,
  the reading of the topics about 2 and a half minutes and 60,000 tokens.
- EditKaro's tests pass, 16 of them new (`tests/test_arrange.py`).
- Open: [ ] the joins by ear and the list on his next video in parts (`docs/test.md` in EditKaro, "Story order").
