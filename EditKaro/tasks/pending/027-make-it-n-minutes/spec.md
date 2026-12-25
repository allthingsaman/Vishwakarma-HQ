# Spec EK-027: "Make it 10 minutes"

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- What makes a talk shorter without hurting it is an editor's rule, already in EditKaro's playbook: cut repeats and
  interesting-but-irrelevant material first; keep the hook, each point once, and the payoff.
- Step 0 looks for studies on this (cutting a transcript to a length): none read yet.

### The code today
- `arrange.py` (EK-021) has the pattern to follow: `asked()` (52), topics from the reader (`topics_of()`, 95), a list in his own words with
  times in his recording (`owner_lines()`, 372), `make()`, `--approve` (`approve()`, 812), `--undo` (`undo()`, 875), and carrying later
  decisions over to new line numbers (`carry()`, 594).
- `thoughts.py`: the same thought said twice in other words (the M groups).
- The reader marks punchlines, sincere moments, scenes and the openings worth offering, line by line.
- `fit.py` is already the name of something else (a clip's shape): the new command is `shorten`.

### The evidence
None yet: no video was shortened with EditKaro.

## The plan
1. `shorten.py`; project.json `"target_minutes"`, set only from his message. The length counts what plays: after the cut and the
   pauses, with the teaser and the end.
2. One extra read of the lines by a helper, with the topics and marks: for each topic, stretches that can go, each with a reason from
   a fixed list (said before, one example of several, a side story, a detail few need, a slow way in) and a weight from 1 to 5. It also
   says what each stretch needs: "line 80 answers line 76".
3. Code, not Claude, does the sums: the lightest first until the target is reached; a joke's setup and punchline go or stay together, as
   do question and answer; a stretch starts and ends in a pause (`arrange.clean_break()`, 141).
4. Never on the list: the only mention of a point, the opening, the goodbye, a line he said must stay. When the rest isn't enough,
   it stops: "11:30 is the honest limit", and names what the last minute and a half would cost.
5. The list in chat and on a small page (the storyboard's server) with a tick box a row and the running length. His answer: the page,
   or "keep 2 and 5".
6. After his yes: the full cut is kept beside it (`cut.full.json`), the short one goes through the normal steps. In Resolve: "full" and
   "short" timelines in one project. B-roll, storyboard and polish are made for the short one; "polish the full one too" is possible
   and costs the extra time, which it says.
7. The new joins are checked like every other (the critic hears them).

## Tests
- `tests/test_shorten.py`, a made-up Ramayan recording: the sums; pairs that stay together; the only mention kept; the honest limit;
  unticked rows; undo gives the same files back; nothing changes without `"target_minutes"`.
- By ear, on a copy of the last edit: 16 minutes to 12, each new join heard.

## Docs to update
`README.md`, `docs/usage.md`, `docs/user-guide.md`, `BE-SMART-USER.md` (say the length in the first message), the edit-video and
full-edit skills, the playbook (what goes first), `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
One more read of the transcript, and less B-roll to find afterwards, so the edit may be quicker. Risk: something he loves is on
the list. That is why he always sees it first, and why the full version stays.

## Changes while building
