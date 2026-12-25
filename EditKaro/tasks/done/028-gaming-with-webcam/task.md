# EK-028: Gaming videos: the game and your webcam

- **Status:** done (25 Dec 2026, both phases)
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
**Phase 1, the piece, the webcam, the cut (25 Dec 2026, EditKaro commit 0452ee0, on the branch `ek-028`):**
- `ingest "<link>" --from 1:02:00 --to 1:07:00` fetches only that piece, and every time shown is the stream's own.
- The webcam was found by itself in all three pieces, and a character's face in the game was never taken for yours.
- Silence is judged with the game. The calm 5 minutes became 3:51 (three rides and one empty stretch out); a 4-minute gunfight stayed whole.
- A talking video is cut exactly as before (a test compares it).

**Phase 2, the views (25 Dec 2026, EditKaro commits 22580b5 and 9fe09f1):**
- Your face comes large for 1 to 3 seconds on a real reaction; what the game's characters say meanwhile stays readable under it.
- The game comes closer on what you point at with your words, and "Attempt 2" shows when you try again after a fail.
- The storyboard says the view of every beat, and where a reaction stayed small and why. The critic knows four new mistakes.
- EditKaro's full tests pass (1,415, 1 skipped, 142 s).

**The last check, on 8 minutes nobody had built on (a hospital, a chase, a motel).** Your reactions were written down by eye first:
- 4 strong ones: all 4 were found. Three are large in the edit; the fourth comes 3 seconds after another one and stays small (at most two a minute,
  8 seconds apart).
- 2 small smiles: both missed.
- 2 of the 6 offers were wrong (hands at your face, pointing while you talk). Both were turned down when the pictures were looked at.
- **It found two real faults.** Your large face hid two very short lines of the game, and a closer picture cut one line off. Both were corrected
  afterwards, so for those two this piece is no longer an honest test. The first new video is.
- **A chase was called a quiet ride** (8 seconds). The pictures showed it, so it stayed. Not corrected.

**Not perfect:** a shock is seen far less surely than a laugh; a large face from a 318-pixel webcam is soft; what you say while the game talks is written
down roughly, so a wrong word can stand in the captions.

**To check:** [ ] the video and pictures in `D:/EditKaro/review-25-dec/7-gaming/`; [ ] a gaming edit in DaVinci Resolve (your large face is a clip on V5, the
blurred game on V2); [ ] the size of your face (settings `gaming_face_size`).
