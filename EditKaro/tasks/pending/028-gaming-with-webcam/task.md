# EK-028: Gaming videos: the game and your webcam

- **Status:** building: phase 1 done (the piece, the webcam, the cut)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (two phases, one window each)
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- EditKaro edits your **gaming videos** too, starting with a recording of your stream: one file, with your webcam already in a corner of
  the game.
- The game fills the screen and your webcam stays where it is. On a big laugh or shock your face comes up large for a moment.
- Loading screens, menus and long travel are cut. The game's own sound stays in scares and fights.
- What ClipKaro already knows about gaming videos is taken over.
- **The trial uses a short piece of a long stream**, never the whole 2.5 hours: that "will just use lot of time and usage". You send
  the link.

## Why
You make gaming videos as well. Today EditKaro expects one person talking to the camera: it would take the webcam's face for a
small speaker, blur or centre the wrong thing, and cut the quiet moments of a game as dead air.

## Done when
- `python run.py ingest "<link>" --from 1:02:00 --to 1:07:00` fetches only that piece.
- The trial, 5 minutes of your stream: the webcam found by itself, the boring stretches cut, your face large on real reactions, no word of
  yours lost, and the edit opens in DaVinci Resolve. You looked at it and said what to change.
- The last check on a second piece (5 to 10 minutes) that wasn't used while building.
- A talking-head video comes out exactly as before (a test).
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Settings `"gaming": false`, or "treat it as a normal video": the edit as today.

## Not in this task
Picking the best moments out of a whole stream (ClipKaro does that). Two separate files, game and webcam (EK-029 brings the matching).
Vertical clips.

## Result
