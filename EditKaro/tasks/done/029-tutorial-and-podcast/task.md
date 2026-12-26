# EK-029: Two recordings at once: tutorials and podcasts

- **Status:** done (26 Dec 2026, all three phases; his own two recordings are the check that stays open)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (three phases, one window each)
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- You give two recordings of the same moment: **camera and screen** (a tutorial) or **two cameras** (a podcast). EditKaro lines them up by
  itself.
- **Tutorial:** the screen is full while you show something, with your face small in a corner. Your face is full for the opening and your
  opinions.
- **Podcast:** the person who talks is on screen, the other one for a strong reaction, both when both talk or laugh.
- Every recording gets its own track in DaVinci Resolve, so you can change any choice there.
- After gaming (EK-028): "go with first gaming ... then you could go with tutorial and podcast".

## Why
EditKaro plays several files one after another. It can't play two at the same time, so tutorials and podcasts can't be edited with it.

## Done when
- "These two belong together: <camera>, <screen>" lines them up within one picture, at the start and at the end.
- A cut removes the same moment from both.
- A tutorial and a podcast, 5 minutes each, edited from start to end and looked at by you.
- When it can't line them up, it says so and asks for one moment that is in both. It never guesses.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Give one file: everything is as today. Settings `"auto_views": false` lines them up and leaves the choice of view to you in Resolve.

## Not in this task
Three or more cameras. A live stream. Making a missing camera with AI.

**Since 25 Dec 2026 ("make a task on that along with task 8, and let's do that"):** all three phases are built now, with recordings EditKaro makes itself (one video split in
two, shifted, one slowed a little; a talk that is free to use). His own two recordings are the check that stays open.

## Result
Built on 25 and 26 December 2026 (EditKaro commits 1dd330a, e2fac0c, a1588d5, 3101dbe and the small ones after them, on the branch `ek-029`).

**What works:** "these two belong together: <camera>, <screen>" (or two cameras), from the two files to the finished edit: lined up, cut together, the
views chosen, the storyboard, the saved video and the files for DaVinci Resolve.

**Phase 1, together in time.** Lined up by their sound over the whole length, then checked at the start, in the middle and at the end.
- Tried with shifts from 0.4 seconds to 11 minutes, a dull microphone with an echo, and noise twice as loud as the voice: right to a tenth of a
  millisecond. A clock that runs 0.1 % fast (more than real ones do): 2 milliseconds off, a twentieth of a picture.
- **It refused, and asked for one moment that is in both:** the screen of another moment, a screen without sound, noise four times louder than the
  voice, and another conversation of the same two people with the same microphone.
- A sentence that goes is cut out of both at the same moment.

**Phase 2, a tutorial.** The camera is EditKaro's own sample, the screen was made for this trial (a made-up notes program, its sound a dull copy of
the camera's, started 4.2 seconds earlier); 1:32 became 53 seconds.
- The screen while something happens on it, with you small in a free corner; your face for the opening, while you only talk, and for the goodbye. The
  screen comes closer (133 to 160 %) where the typing is.
- An e-mail address, a key and a phone number on the screen were found and blurred by themselves, and listed on the storyboard.

**Phase 3, a podcast.** A free talk between two people (5:20), cut into two "cameras" with one microphone; one started 6.3 seconds later and its clock ran
0.02 % fast. The video is 4:51.
- 22 moments of the saved video were compared with the original film: the second camera is as exactly in time as the first.
- Who talks: EditKaro asked one question ("Who talks at 2:15?", with a picture of both). After the answer 99 % and 100 % of the moments written down by hand
  were right. With a microphone for each person there is no question (tried with made-up sound only).

EditKaro's full tests pass (1,672, 1 skipped, none failed, 512 s), with 69 new ones for this.

**Decided for you while you were away** (say it, and it changes):
- What is private on your screen is blurred by itself; "leave E2 visible" shows it. The other way: ask first.
- The camera decides the cut. The clearer sound of the two is used by itself, and with a microphone each, everyone's own one.
- You in the corner: 30 % of the height, bottom right when it is free ("make me larger", "top left").
- A small voice model was added (26 MB, free also for videos that earn money), because the picture alone was right only 72 % and 52 % of the time.

**Not perfect:**
- The tutorial tried here is 53 seconds long, not 5 minutes: that is how long the sample is.
- The podcast was tried in English only.
- A private word the text reader can't read is not found, so look at your screen on the storyboard too.
- A recording in several parts can't be paired yet (since EK-036 it can).
- When you change a view yourself in Resolve, "learn from my edit" doesn't see it yet.

**To check:** [ ] the two finished videos and the storyboards in `D:/EditKaro/review-26-dec/3-tutorial-and-podcast/`; [ ] your own two recordings, a tutorial
or a podcast; [ ] such an edit in DaVinci Resolve: the second recording on V2, you in the corner on V3, a switched-off clip shown with **D** (Resolve
was not opened for this).
