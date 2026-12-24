# CK-006: Eagle Eye finds long fights too

- **Status:** done
- **Project:** ClipKaro
- **Kind:** fix (proposed by Claude, from the owner's question)
- **Size:** one window
- **Asked:** 22 December 2026, in a chat about whether Eagle Eye can see gameplay better
- **Approved:** 22 December 2026: "yes, CK-006 is approved, build it"
- **Spec:** [spec.md](spec.md)

## What you want
In his words: "for gameplay videos we give Claude an eye type of thing, so it can actually work on footage also, not
depend on transcription only." He asked whether there is a better way to do it, and to take it if there is.

So:
- A long fight or shootout is found even when it is loud from start to end and nobody talks.
- Eagle Eye uses the gunfire, explosion and crash marks ClipKaro already makes from the game's sound.

## Why
Eagle Eye (CK-005) listens for sudden jumps in the sound. A long fight has no jump inside it: it is loud all the way.
On his stream of 20 December 2026 (project `lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360`):
- The hospital shootout (52:59 to 56:27) was in no clip, and nothing pointed at it. Eagle Eye ranked it 117th of 254
  moments and shows only the best 39 of them.
- The kayak chase that ends in WASTED (43:44 to 45:28) was missed the same way.
- ClipKaro had marked gunfire inside both scenes. Eagle Eye never reads those marks: 20 of the 30 marks in that stream
  were near nothing anyone looked at.

The hospital scene was added by hand the same day, as clip 44.

## For example
Lucia puts a gun in the bleeding Jason's hands and they shoot their way out of the hospital for three and a half
minutes. You hardly speak. Today ClipKaro walks past it. After this task it shows the scene to its helpers, and they
decide if it is a clip.

## Done when
- On that stream, `python run.py eagle <project> --show` lists moments inside the hospital shootout and the kayak
  chase, without anyone pointing at them.
- Every moment Eagle Eye shows today is still shown: the new ones come on top, at most a third more.
- `python run.py test` passes, with new tests for the marks.
- A stream without any marks gives exactly the moments it gives today.

## What it costs
About 2 percent more Claude usage on a stream like that one (an estimate; it gets measured before release). Almost no
extra waiting: the marks are already made.

## The way back
`"eagle_eye_marks": false` in settings.json brings back v3.4's moments. "no eagle eye" still turns all of it off.

## Not in this task
- **A crash the sound model did not mark.** On the same stream a head-on car crash (1:23:36) has no mark, so this will
  not find it.
- **Streams with friends talking over the game.** His four-hour stream of 18 December has no marks at all, so nothing
  changes there. The spec says why; making the marks better is its own task.
- Reading a game's own screen (a boss's health bar, the police stars). It works per game only. It can come back if he
  streams a boss-fight game.
- A local AI model that describes the video: the ones checked so far need more than this laptop's 4 GB graphics card.

## Result
22 Dec 2026. ClipKaro commit `908bf22` on `develop`, pushed. It is part of v3.4.1, released on
`develop` the same day (`6b371e4`).

- On his stream Eagle Eye now shows 67 moments instead of 52: all 52 of before, and 15 from gunfire and crashes in the
  sound. Three are in the hospital shootout and one is in the kayak chase.
- A fresh helper looked at the 15 and called 4 of them clips: 3 parts of the hospital shootout and 1 garage fight, which
  had been added by hand before (clip 36). It said no to the kayak chase: too unclear on the frames.
- So on this stream the one new find is the hospital shootout, the scene this task was about.
- Cost: about 0.06 M tokens for the 15 moments, about 2 percent of that stream's run.
- His four-hour stream with friends has no marks, so nothing changes there.
- `python run.py test`: 274 tests pass with the start-to-end one (3 new).
- To watch: the crash at 1:23:36 still has no mark, as the task said.
