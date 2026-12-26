# Spec EK-019: What a film review taught: EditKaro's defaults

- **Written:** 23 Dec 2026
- **Research last checked:** 24 Dec 2026 (both phases)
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
**Phase 1 (24 Dec 2026)**
- **Step 0:** editing guides do not agree on a share of B-roll (from 20 to 70 %); what they agree on is that each clip
  supports the words. So the playbook has no number, only that. Nothing useful was found on black-and-white teasers: that
  one is the owner's taste. The search for a newer sentence-meaning model was **not** done: only phase 2 needs it.
- **(a)** The critic got a new kind of fault, `unrelated_clip` (a clip that does not fit the words under it), in place of
  "his face is gone too long". The numbers are kept for the old rule's switch.
- **(b)** Boxes that the polish step puts beside the face follow the same rule, not only the planner's corner pictures. A
  ring or a pile of photos stays: it is not a small picture beside the face. An edit he has already seen keeps its small
  pictures; without that, a rebuild would have changed them.
- **(c)** The count is made from the times of the pictures, a ring counted once. A video with only a few pictures gets no
  NOTE.
- **(d)** The look is chosen at `cut`; the plan names it before the yes. An opening he has already seen plain stays plain.
- **(e)** Code reads the look from the plan's words, or from the spoken line when one place is on it. With two places on
  the line, or two looks in it, code does not guess: the planner writes it. A library clip covers such a place only when its
  own words name the look.
- **(f)** Not "never while a video is there": a video on the sheet may show something else. The judge may take the small GIF
  when it writes why no video shows the moment (`"no_video"`). His own links, his files, and small pictures he asked
  for are not touched. Edits searched before this keep what they had.
- **Seen on the way:** one old sound test failed when the computer was very busy; the test is steady now.

**Phase 2 (24 Dec 2026)**
- **Step 0:** no newer small model for the meaning of Hinglish sentences was found that beats the installed one. One newer
  model, several times bigger and with no Hinglish result, was not downloaded or tested. EditKaro's `docs/research.md` has
  the links and the measurements.
- **(a) A reading was added to the model.** Measured first: closeness in meaning alone put only 5 of the 15 hand-found repeats
  among its best 60 pairs (two sentences about one subject are close too, and the subtle repeats share no word). So
  code offers only a few pairs over a high bar, and a helper reads the lines that stay once, like a viewer. It costs Claude
  usage; `"retakes_by_meaning": false` switches both off.
- **(a) "The 22 pairs":** 15 of the removals in that project could be used as an answer key (the others were not one
  thought in two places).
- **(a)** Plain `takes` offers them too, not only `--by-meaning`, so they are not forgotten. What the reading found is kept
  with its place in his own file, so moving lines or running `takes` again does not need a second reading of the same lines.
- **(b)** The word stays also when no length is known: a word lost is worse than a sound kept.
- **(c)** With one recording the plan names it once ("The times are in your 18:11 video") and its questions in full; with several,
  every time names its recording; two of one length also give the file's name.
- **(d)** A question he passed over counts as asked: Claude decides and says what it chose. The question about the language of the
  words on screen comes once a video.
- **Seen on the way:** the sound check after the cut looks at the joins of repeated lines, but not at those of a sentence broken
  off or an idea said again in the same words. Left as it is; a small fix for EK-020.
