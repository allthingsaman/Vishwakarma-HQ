# EK-036: Two recordings at once, when one of them comes in parts

- **Status:** approved, building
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
