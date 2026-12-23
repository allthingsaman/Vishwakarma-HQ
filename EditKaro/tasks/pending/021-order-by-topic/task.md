# EK-021: Story order: arrange a video by topic, with a trailer-style opening (only when asked)

- **Status:** approved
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
