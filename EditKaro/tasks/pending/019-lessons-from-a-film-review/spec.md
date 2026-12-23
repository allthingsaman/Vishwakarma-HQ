# Spec EK-019: What a film review taught: EditKaro's defaults

- **Written:** 23 Dec 2026
- **Research last checked:** 23 Dec 2026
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
Step 0 looks up: how current editing guides treat the share of face and B-roll in commentary videos (to word the soft
note), and whether a newer small model for sentence meaning in Hindi and Hinglish beats the one EditKaro already has
(`meaning.py`, 58 MB). Nothing else needs outside research: these are the owner's taste.

### The code today
- The 60 % rule: `data/editing-playbook.md` (rules 10c, 27a), `.claude/agents/editkaro-broll-planner.md`,
  `editkaro-asset-judge.md`, `editkaro-critic.md`, `broll.py` (`NOTE face first`), `brief.py` (`face_share`), `critic.py`.
- Corner pictures: the planner's `"layout": "corner"`, playbook 12a, the "What EditKaro already knows" part of `CLAUDE.md`.
- The teaser look exists (`teaser.py`, cut.json opening `"look"`), only when written by hand.
- `takes.py` groups lines by similar words only; `common.py` FILLERS holds 'aa'.
- `brief.py` `_at` prints the cut's time; no list of questions already asked.

### The evidence
Local only: the film review edited on 22-23 Dec 2026 (EditKaro's `output/`, that project's `later.md`, `decisions.md` and `studio/corrections.jsonl`).

## The plan
1. **Phase 1, the picture.** (a) The face-share rule becomes a note in the playbook and the three helpers; the critic
   no longer marks a stretch of clips as a fault by itself, only a clip that does not fit its words. (b) `broll --check`:
   corner -> full unless the item says `"asked": true` or the setting is on. (c) The planner's input gets the B-roll
   count per quarter of the video; a last quarter with under half the average gets a NOTE. (d) `cut`: an opening from
   later lines of a video longer than `"teaser_min_s"` (600) gets `"look": {"style": "bw", "label": "COMING UP"}` by default; the label follows the screen-text
   language. (e) `need.look` on a place when the line names a look; the judge must see it. (f) A GIF under 480 px
   high is never placed full screen while a video candidate exists.
2. **Phase 2, the words.** (a) `takes --by-meaning`: after the word groups, neighbouring sentences (within 90 s) closer
   in meaning than a bar are offered as "the same thought again", last one kept, never cut by itself: Claude decides
   with the list, and a pair whose surroundings differ is left. (b) 'aa' leaves FILLERS for Hindi and Hinglish; "aaa"
   drawn out stays a filler by its length. (c) `brief.py` and the skills print "1:41 in your 3:13 video". (d)
   `output/<project>/questions.json`: every question with its answer; the skills read it before asking.
3. Skills, playbook and `CLAUDE.md` ("What EditKaro already knows") rewritten to match, with his words as the source.

## Tests
- Unit tests: `tests/test_teaser.py`, `tests/test_takes.py`, `tests/test_broll_check.py` grow; made-up Ramayan lines
  (a thought said twice in other words; "Hanuman aa raha hai").
- The check on real files: `takes --by-meaning` on a copy of the last project: it should offer most of the 22 pairs
  found by hand there, and few others.

## Docs to update
`data/editing-playbook.md`, the planner, judge, critic and take-decider helpers, the full-edit, broll, edit-video and
storyboard skills, `docs/usage.md`, `CLAUDE.md`, `CHANGELOG.md`.

## Cost and risk
Two windows. Risk: without the face rule an edit can become a clip show: the number stays visible on the storyboard
so he can say so. Meaning pairs can be wrong: they are offers, never cuts.

## Changes while building
