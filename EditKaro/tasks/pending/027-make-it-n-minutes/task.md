# EK-027: "Make it 10 minutes"

- **Status:** approved
- **Project:** EditKaro
- **Kind:** feature (optional)
- **Size:** one window
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
Optional, only when you ask for it in your message: "edit this video, make it 10 minutes".

An example: the clean cut is 16 minutes. EditKaro shows a list of what could go, the least important first, each with its length and
the reason, and the length the video would have:

| | What | Where in your recording | Why it can go | Then the video is |
|---|---|---|---|---|
| ✓ | Rama's exile told a second time | 7:40 in your 22:10 video | said before, at 3:05 | 14:50 |
| ✓ | the third example of Hanuman's strength | 12:02 | two stronger ones stay | 13:25 |
| ✓ | the side story about the TV series | 15:30 | leaves the subject | 11:30 |

You untick what must stay. Then the short version is made, and **the full version stays too**.

If 10 minutes would mean losing a real point, it says so: "11:30 is the honest limit".

## Why
A video can be clean and still too long. Choosing what to lose takes a creator the longest, and today EditKaro removes only
mistakes, never a point.

## Done when
- "Make it 10 minutes" shows the list before B-roll is searched, and nothing leaves before your answer.
- A point said only once, a joke's punchline, the opening and the goodbye are never on the list without a warning.
- The full version and the short one can both be opened in DaVinci Resolve.
- Without the words in your message, nothing is different from today (a test).
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Don't ask for it. After a yes: `python run.py shorten <project> --undo`; the full version was never changed.

## Not in this task
Speeding up your voice. Making a video longer. Short vertical clips (ClipKaro does those).

## Result
