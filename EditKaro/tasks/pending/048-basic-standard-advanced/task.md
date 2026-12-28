# EK-048: Three modes: basic, standard and advanced

- **Status:** approved
- **Project:** EditKaro
- **Kind:** feature and docs
- **Size:** big (two phases, one window each)
- **Asked:** 28 Dec 2026, in the chat: "in clipkaro we have basic, standard and advanced mode. Do you have think of that to apply on EditKaro as well?"
- **Approved:** 28 Dec 2026: "I like your idea about the modes ... I am approving all the tasks from 45 to 48"
- **Spec:** [spec.md](spec.md)

## What you want
- Three modes for the full edit, divided by how much work Claude puts in, because that is what costs the plan and the time.
- "I want to be honest with the user": what each mode really uses stands where people choose it.
- "Change in my setting default mode as advanced."
- The modes "on readme, be smart user, and the docs, make specific docs for that as well, like we have in clipkaro. And all the docs should be updated because we are going to
  release a new version."

## Why
- Measured on real videos: a full film review used about 13 million tokens, a stream video 6 to 9 million. Two thirds of the review went into B-roll; half of the work on a stream into jokes and polish.
- Somebody with a small plan has only two choices today: the mistakes out, or everything.

## How it will work
| | Basic | Standard | Advanced |
|---|---|---|---|
| **How you ask** | "basic mode" / "quick" | say nothing | "advanced mode" / "deep" |
| **B-roll** | only films and people you name, the library first | everything the words need | also researchers for each person, and the exact scenes |
| **Gaming jokes** | memes, sounds, your large face | also drawn jokes, music, looks | also three versions of each joke (EK-045) |
| **The critic** | only the automatic checks | one look, one round of repairs | up to three rounds, until 9.5 |
| **Best for** | small plans, many videos | most videos | the videos that matter most |

- **The same in every mode:** a clean cut, good sound, private data out, all automatic checks, the plan and the storyboard for your yes, DaVinci Resolve at the end. Basic is less decoration, never a careless edit.
- **New users start with standard.** Your copy is set to advanced.
- A mode is only a bundle of switches. What you ask for in a message, your preferences and your settings are always stronger.
- "Autopilot" goes with every mode.

## Which mode were your finished videos?
- **The film review: advanced.** 17 researchers, three looks of the critic. It paid off: after the first repairs the B-roll went from 2.1 to 8.1 of 10, the whole edit from 7.7 to 9.0.
- **The stream videos: standard,** with a stranger's look or two on top. Seven of eight had one look of the critic. In the one with three, the score went from 7.9 to 9.0. Another stranger's look brought between nothing and 0.8 points.
- **My advice:** advanced for reviews. For streams standard already gave the videos you liked; advanced for the ones you expect most from. Decided: your default is advanced everywhere, streams
  too (28 Dec 2026: "I want you to keep my mode as advanced").

## Done when
- "edit the whole video in basic mode: <path>", the same with standard and advanced, and with autopilot: each does what its column says, and the first message names the mode.
- Your copy says "advanced" without being asked; a fresh copy says "standard".
- One short recording was edited in all three modes, and the numbers in the docs are the measured ones.
- `docs/modes.md`, the README, BE-SMART-USER.md, the user guide and the usage page say the same thing.
- Every page in `docs/` was read against what EditKaro does now, before the release.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
settings.json `"mode": "off"`: every switch by itself, as today.

## Not in this task
- "Only the mistakes out" stays what it is: no mode, the lightest of all.
- The three versions of a joke: EK-045. Until it is built, advanced has one.

## Result
