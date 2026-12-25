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
- Step 0 (25 Dec 2026): a language model alone misses the length (off by up to 73 percentage points in
  [one study](https://arxiv.org/abs/2507.15202); 1 to 3 when it only weighed the pieces and code chose them). Editors there wanted to see
  how important each piece is, and the last word. Two more point the same way: [picking under a limit](https://arxiv.org/abs/2510.08458),
  [length control](https://arxiv.org/abs/2501.00233). It confirms the plan: the helper weighs, code adds up, the owner decides.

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
- **Every length is a real cut,** built in memory for each row (0.1 to 0.3 seconds), not a sum of seconds: the pauses around a part close up too.
- **After the lightest first, two more steps:** what isn't needed for the length goes back in, and a smaller part takes a bigger one's place when
  it is enough and spares at least 4 seconds. "10 minutes" is reached at 10:12 (2 %).
- **Two reasons need proof:** "said before" and "one of several" name the lines where the viewer still gets it, and both places are never ticked
  together. A sixth reason, "a real point", says what the video would lose. It is never ticked by itself: that is the warning
  "done when" asks for.
- **The helper's stretches are never made smaller by code.** A stretch that ends in half a sentence, or takes a line that must stay, is a
  `PROBLEM` to mend: its words on the list would no longer be true. (Seen on the real edit.) A pair is made whole by code.
- **The yes counts only for the list that was shown.** Jokes, an opening or a cut that change after it make a new list, and nothing is cut.
- **In Resolve the short edit keeps the names "v0" and "v1 my edit",** so "save my edit" and learning from it work as always. The full one is a
  third timeline, without B-roll, built after it; "save my edit" never takes it. `resolve/timeline-full.otio` is there to import by hand.
- **"Polish the full one too" is a second project** (`--full`) with the plan and the clips found so far, for the same project in Resolve.
- **With story order (EK-021):** the length first, then the order. The list keeps to its lines when their numbers change.
- **Not built:** nothing of the plan was left out. EditKaro's `CLAUDE.md` gets its line when the branch is merged.
