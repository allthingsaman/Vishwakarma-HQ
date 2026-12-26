# EK-027: "Make it 10 minutes"

- **Status:** done (25 Dec 2026)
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

Built on 25 Dec 2026 (EditKaro commits 0d829b8, c6c0fc4 and 7a38299, on the branch `ek-027`, to be merged into `develop`).
- "Make it 10 minutes" in the message: `python run.py shorten <project> --to 10`. A helper reads the lines as text and weighs what could go,
  code does the sums, and the owner gets the list above, in the chat or as a page with a tick box a row. "Yes", or "keep 2 and 5".
- Nothing leaves before the yes, and B-roll waits for it. The yes counts only for the list that was shown: when the cut changed since, the new
  list comes first.
- The opening, the goodbye, the teaser's lines and what the owner said must stay are never offered. A punchline and a real point are never ticked
  by themselves; the list says what they would cost.
- The full version stays: `cut.full.json`, and a third timeline in Resolve, "full version - only the mistakes out". "Polish the full one too"
  makes a second project and says what it costs.
- **On a copy of a real 16-minute review** (16:17 with its teaser): for 12 minutes, ten parts and 12:07. For 10 minutes: "11:06 is the honest
  limit", and 9:42 with two real points gone. The new joins heard again by the speech model: all the words as they should be, no
  clicks; at one the voice gets 7 dB louder. The undo gave back the same cut.
- Without the words nothing is different (a test). EditKaro's whole test suite passes (1,370 tests, 1
  skipped); 36 tests are new (`tests/test_shorten.py`; the last one was added after that run and passed on its own).
- Open: [ ] the two timelines in the real DaVinci Resolve (tried on a stand-in only), [ ] the helper's own reading (for the test the
  window that built this wrote it, by the same instructions), [ ] the joins by the owner's ear (`docs/test.md` in EditKaro, "Make it 10 minutes").
