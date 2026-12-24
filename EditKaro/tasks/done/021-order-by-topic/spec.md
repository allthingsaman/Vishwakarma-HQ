# Spec EK-021: Arrange a video by topic, with a trailer-style opening (only when asked)

- **Written:** 23 Dec 2026
- **Research last checked:** 24 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Step 0 looks up how editors describe reordering a talk by topic (the usual names: "paper edit", "radio edit") and
whether the meaning model EditKaro has is enough to group sentences by topic, or the reader helper should name the
topics (it already reads every line).

### The code today
- `move.py`: one stretch at a time, by seconds; a part can be a stretch of a file.
- `cut.py`: the opening takes several hook lines (`opening.parts`, up to 8 % of the video, at most 90 s), each with an
  optional `"tail"`; `teaser.py` gives it its look.
- The reader (`reader.py`) marks each line and already names hooks; no notion of a topic.

### The evidence
Local only: the film review edited on 22-23 Dec 2026 (EditKaro's `output/`, that project's `later.md`, `decisions.md` and `studio/corrections.jsonl`).

## The plan
1. The reader's output gets `topics`: a name and the lines of each, in recording order, with "said later about an
   earlier topic" marked. (The helper file gets a short part for it; only when `arrange` is asked.)
2. `arrange.py`: from the topics, an offered order (`arrange.json`): each topic's lines together, a later thought after
   the lines it adds to, joins checked so no sentence is split and no "as I said before" points the wrong way (such
   lines are listed for Claude to decide). It writes the moves `move.py` already understands; nothing new in the cut.
3. The opening: 3 to 6 short lines from different topics, the strongest first, within the limits `cut.py` has.
4. The plan message (the full-edit skill) shows the order in at most 12 lines; his yes -> `arrange --approve` -> `cut`.
5. `arrange --undo`; the storyboard says at the top that the video was arranged.

## Tests
- Unit tests: `tests/test_arrange.py`: a made-up Ramayan review in three parts with two later thoughts; the order, the
  joins, the undo, and that nothing happens without the ask.
- The check on real files: on a copy of the last project, compare the offered order with the one made by hand.

## Docs to update
The full-edit and edit-video skills (when to offer it: only on his ask), the reader's helper file, `docs/usage.md`,
`docs/user-guide.md`, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
One window. Claude usage: the reader names topics in the pass it already makes. Risk: a join that sounds wrong
after reordering: `qa --listen` hears every new join, and he sees the order first.

## Changes while building

- **Step 0 (24 Dec 2026):** editors sort a transcript by subject on paper before they cut (a "paper edit"); the list he says yes to is
  that paper. Naming topics: a small meaning model is only a baseline, so the reader names them.
- **The topics are read from the whole video at once,** as text without pictures, when the recording is long or he asks after the reading:
  a part's reader sees only its 15 minutes and can't know what comes back later. A short video's reader names them in its usual pass.
- **`arrange --approve` keeps the take decisions** and makes the cut by itself. `move` asks to decide the takes again; here every decision
  goes along, and the words that stay are compared before and after. Not the same: everything is put back.
- **The reader also gives a playing order** (`story`), not in the plan: with the order of first mention, the film's ending came in the middle.
- **Phrases that point at their old place** are in a file he can add to (`data/order_words.txt`).
- `arrange --force` puts a B-roll or finishing plan made for the other order aside; without it, it stops.
