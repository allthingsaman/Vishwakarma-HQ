# CK-006: Eagle Eye finds long fights too

- **Status:** waiting for yes
- **Project:** ClipKaro
- **Kind:** fix (proposed by Claude, from the owner's question)
- **Size:** one window
- **Asked:** 22 December 2026, in a chat about whether Eagle Eye can see gameplay better
- **Approved:** not yet. He said "yes, write up CK-006" on 22 December 2026: that is a yes to this write-up, not to building it.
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
