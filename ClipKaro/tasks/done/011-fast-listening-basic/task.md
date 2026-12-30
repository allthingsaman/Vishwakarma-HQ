# CK-011: Fast listening in basic mode

- **Status:** done
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 29 December 2026, in the talk about gaming clips
- **Approved:** 29 December 2026: "Basic get the fast way."
- **Spec:** [spec.md](spec.md)

## What you want
In his words: "standard and advanced stays exactly as they are. Basic get the fast way."

- **Basic (quick) mode** listens to a long Hindi or Hinglish video the fast way, to find the moments.
- **The picked clips are heard again the careful way**, so their captions are as good as today.
- **Standard and advanced mode do not change at all.**

## Why
Writing down the words is the longest wait on a long stream. EditKaro has a fast listener. On his 2 h 34 min GTA 6
stream it would take about 16 minutes in place of about 40.

It is not good enough for the other modes: on the 44 picked clips, 28 of 125 lines that a second model had confirmed
were missing (22 %), mostly shouts at the big moments.

## Done when
- In basic mode his 2 h 34 min stream is written down in under 20 minutes on his laptop.
- No caption is ever made from the fast words: a test holds this.
- Standard and advanced give the same transcript as before, by the same steps: a test holds this.
- He is told in the report that basic listened the fast way and can miss a moment.

## The way back
`"basic_listening": "careful"` in settings.json.

## Not in this task
- Fewer words lost by the fast listener itself.
- English videos: they already use a fast way in every mode.

## Result
Built 30 December 2026 on ClipKaro `develop` (commits `1d4fa1c`, `5b9d201`), not released yet. 318 tests pass.

- **His 2 h 34 min stream in basic mode** was written down in 13.5 minutes (the limit was 20).
- **The picked clips are heard again carefully.** For 33 clips that took 22 more minutes. In all, about a third less
  waiting than the careful way; fewer clips save more.
- **No caption from the fast words:** tests hold this. **Standard and advanced:** same steps as before, a test holds
  this.
- **Basic can miss moments:** 25 of the 44 earlier clips were found again (5 of them only as spares), 19 were not.
  One rough reading; see [spec.md](spec.md).
- **Noticed, not changed:** on automatic language choice this stream is taken for English. It was run with the language
  set to Hinglish.
