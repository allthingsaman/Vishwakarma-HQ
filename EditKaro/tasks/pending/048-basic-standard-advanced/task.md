# EK-048: Three modes: basic, standard and advanced

- **Status:** approved; phase 1 built (30 Dec 2026); phase 2 to come, in two windows: 2a the guides, 2b the measuring (needs a new recording of yours)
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
**Phase 1 (the modes) was built in the night of 29 to 30 December 2026. Phase 2 (measuring in three real edits, then all the docs) is still to come,** so no number about what a mode saves stands anywhere yet.

- Built (e2d1491, 81da23b, 44220d0, 5d8886c, 5cd6457, c26b310, ed0ec8d, 2c82c32): `editkaro/modes.py`, setting `"mode"`, `python run.py mode`. One table says what a mode switches, and there is one door to it.
- **Who wins:** a wish for this video, then your own settings (`settings.local.json`), then the mode, then the default. A plain default in `settings.json` is weaker than the mode; the command says so when the two differ.
- **The table as the code has it** (a test keeps "advanced" the same as the defaults):

| Switch | Basic | Standard | Advanced | "off" (before the modes) |
|---|---|---|---|---|
| `broll_only` | named | all | all | all |
| `research` | library | library | deep | deep |
| `proof_cards` | no | yes | yes | yes |
| `critic` | no | yes | yes | yes |
| `max_fix_rounds` | 1 | 1 | 3 | 3 |
| `viewer_looks` | 0 | 1 | 2 | 2 |
| `joke_versions` | 1 | 1 | 3 | 3 |
| `joke_designs` | no | yes | yes | yes |
| `gaming_music_looks` | no | yes | yes | yes |

- **Advanced against "off": every switch has the same value.** The rest that differs is only that the project remembers its mode, that the first message, `timing` and autopilot's last message say it, and that a switch changed in the shared `settings.json`
  counts in "off" but not in advanced (nobody has one there).
- **Proved on two finished videos** (copies of their data files; nothing was edited or built): a film review and a video from a stream. The code before and the code now read the same, letter by letter, without a mode, with "off" and with advanced: the
  planner's page, the page for jokes and music, the search steps, the plan's check, the rounds of repairs, what autopilot asks for.
- **What basic would do there:** the film review has 176 planned places, and every one of them has a film or a person as its subject. So code alone would take out nothing; what makes basic smaller is the line the planner gets ("only where he names someone"). For the
  finished plan the check names 49 places where the name isn't said just before and no scene is described. In the stream video the editor's page gets 13 % shorter in basic and 4 % in standard.
- The same in every mode, held by a test: `settings()` knows no mode, and only 14 named files may ask for one (none of them cuts, measures sound, checks, writes captions or looks for private data). The score to reach (9.5) is the same in all three.
- Tests: 30 December 2026, the whole suite on the last commit: 111 files, 2,678 tests, none failed, 1 skipped (389 s).

**Decided for him while he was away** (say it, and it changes):
- **Standard: one look at the whole edit, one round of repairs, then a short look at the repaired pictures only.** That is what `max_fix_rounds: 1` always meant. Change: "one look only" = `0`.
- **Basic has no proof cards by itself**, but a link he gives still makes one. Change: `"proof_cards": true`.
- **No GIF hunt in basic and standard**, because it is done by the researchers. Change: `"research": "deep"`.
- **Basic leaves out GIF moments and pictures over a face that looks down**: nobody is named there. Change: `"broll_only": "all"`.
- **A video that is only a voice** ignores "named": every second needs a picture.
- **In basic nobody watches a gaming video as a stranger, and there is no critic.** Autopilot doesn't ask for them there; `render` still refuses while an automatic check or the storyboard is missing. Change: "with the critic".
- **What he liked in earlier jokes is still read in standard and basic** (it costs nearly nothing); only his own `"joke_versions": 1` switches it off.
- **The trend scout, the look for a second video, the look at the story, the reader and the readings of the takes are the same in every mode.** The task's table doesn't name them.
- **The clean cut alone doesn't mention a mode.**
- **An unknown word** in the setting counts as "off" and is told, so a typing mistake never takes quality away in silence.
- One mode per kind of video: `{"default": "advanced", "gaming": "standard"}`; a stream's video is "gaming".

**What phase 2 needs:**
- Phase 2: one recording of about 10 minutes with film names, in all three modes, and one short piece of a stream. Things to look at:
  - Does the planner really keep to "only where he names someone"? Everything basic saves on B-roll hangs on it.
  - How good is standard's B-roll without researchers when the library has nothing of a person (a new user has an empty library)?
  - Is basic's gaming video still fun, with no music at all?
  - How often does standard end under 9.5 after its one round?
  - What the parts cost that are the same in every mode (the reader, the trend scout, the judges of the B-roll): the judges were the largest part of the film review, and no mode has fewer of them for the same number of places.
