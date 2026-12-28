# EK-036: Two recordings at once, when one of them comes in parts

- **Status:** done (26 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (three phases, one window each)
- **Asked:** 26 Dec 2026, in the list of what to improve before and after 2.3.0
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
Today "these two belong together: <camera>, <screen>" needs exactly one file for each side. Real recordings are often not like that:
- the camera splits a long take into several files by itself;
- you stop the screen recording and start it again in the middle.

EditKaro should take them as they are: "these belong together: camera part 1, camera part 2, and the screen part 1, part 2, part 3".
- Every part finds its own place, by its sound, against the other side.
- Where only one of the two was running, only that one is shown.
- It never guesses. When a part doesn't fit anywhere, it names that part and asks you for one moment that is in both.

## Why
[EK-029](../../done/029-tutorial-and-podcast/task.md) lines up two recordings, one file each. With more files it stops and says "not yet". Joining the
files yourself first costs time and disk space, and the join is often a little off.

## Done when
- A camera in 2 files and a screen in 3 files become one edit, in time within one picture at the start and the end of every part.
- A sentence that is cut goes out of both sides, also right beside the place where one file ends and the next begins.
- Screen recording off for a minute: your face is shown there. Camera off while you go on talking on the screen: the screen is shown there and your
  words are kept.
- A part from another day is refused by name, with the question for one moment. The other parts stay lined up.
- Parts given in the wrong order: EditKaro says the right order and asks. It doesn't change it silently.
- A pause inside one file (you pressed pause and went on) is found and handled the same way, or asked about.
- With one file for each side, everything is as it is today: the same edit, to the picture.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for all of this.

## The way back
Give one file for each side: nothing changes there. `pair <project> --alone` forgets the second recording, as today.

## What needs you
- One real recording in parts: 3 minutes are enough. Film yourself, stop and start the screen recording once, stop and start the camera once.
- A look at that edit in DaVinci Resolve.

## Not in this task
Three cameras at the same time. Two recordings without any sound in one of them (there you give the moment, as today). Mending a recording that lost
pictures while its sound went on: the sound can't show that.

## Result
Built in three phases. Say "these belong together: <camera 1>, <camera 2> and <screen 1>, <screen 2>".
- Tried on EditKaro's own sample (real speech, 92 seconds), cut by ffmpeg into parts, the second recording dull, softer and with noise:
  - 2 camera files and 3 screen files, a clock 0.02 % off: every stretch within 3.3 thousandths of a second at its start and its end (one picture is 33).
  - The camera stopped for 15 seconds while he talked on, a paused screen, a paused camera: found by itself, most stretches within 2.7 thousandths of a second,
    the worst 18.7 (up to 21 of that is how ffmpeg cut the test file's sound: still inside one picture). 11 seconds of talk heard where the camera was off.
  - The place of a pause: within 0.04 seconds, or, in 2 seconds of silence, the unsure stretch it names holds the real place.
  - Another recording, and two files that lie 9 seconds over each other: refused, not guessed.
- How long: an hour for each side without a pause 36 seconds as before and 16 more for the new look (a busy computer); an hour with a pause 50 seconds.
- Tried on made-up talk, from the files to the saved video, read back picture by picture: two camera and three screen files; the camera off for 18 seconds; one
  pause on either side. Every picture that can be read is the right one of the right file, and what is private in the second screen file is blurred too.
- One file for each side gives the same project, cut and tracks as before (a test keeps today's result).
- A file of another day, a silent one, one that lost pictures here and there: refused by name with the reason.
- Research page: `docs/research.md`, the last section.

Done when: every box is met by tests with made-up recordings. Not tried: his own recordings, and DaVinci Resolve (the files for it were read back only).

**Decided for him while he was away** (say it, and it changes):
- Nothing at all is made when the order is wrong (he gets the right command).
- What the screen recorded before the camera started and after it stopped is left out, and said, with the line that keeps it.
- Two seconds of talk or more without a camera: in the video by itself. Less: left out and said.
- "Leave E2 visible" is asked again when other files come in: E2 may be another thing then, and what is seen once is seen for good.
- One file each and the screen's sound chosen while the screen was not running: as before there is no sound there, but now it warns. **I would change this**:
  his first words are lost when the screen's microphone is the clearer one and he started the screen later. The part that fills such a hole is built
  (`inparts.voices`); using it for one file each changes something that works, so it needs his yes.
