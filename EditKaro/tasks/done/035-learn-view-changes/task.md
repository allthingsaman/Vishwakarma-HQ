# EK-035: EditKaro learns when you change who is on screen

- **Status:** done, 26 Dec 2026 (on `develop`)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** medium (two phases, one window for both when all goes well)
- **Asked:** 26 Dec 2026, when you asked what could still be better. This is one of Claude's proposals
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
You change in DaVinci Resolve who is on screen: a large face in a gaming video goes, another one comes, or your guest is shown instead
of you. When you then say "learn from my edit", EditKaro notices it, says it in plain words, and offers a rule when you did the same thing often
enough. It never makes a rule by itself.

## Why
EditKaro learns from your cuts, clips, zooms and sounds. Of the pictures it does the least:
- **Two recordings** (tutorial, podcast): it says itself "which of the two is shown is not compared".
- **Gaming:** it sees that a clip is gone, but not that it was your face for a small smile. One kind of large face is made of two clips and counts
  twice.

In a gaming video or a podcast, who is on screen is a large part of the edit.

## How it will work
1. You finish the edit in Resolve and run "EditKaro save my edit", as today.
2. "Learn from my edit" now also shows a part like this:

> **Who is on screen (you changed 5 places)**
> - 2:15 your face stays small. EditKaro had made it large for a smile.
> - 4:40 your face stays small. Again for a smile.
> - 6:02 your face is large, 2 seconds. EditKaro had left it small: a shock.
> - 7:30 Sita is shown while she listens. EditKaro had shown Ram, who talks.
> - 9:10 your small picture is now top left. It was bottom right.

3. **The same change in 2 videos, or at 3 places in one, becomes an offer:** "Don't make my face large for a small smile, in gaming videos. Yes or
   no?"
4. After your yes, the next video of that kind follows it, and the storyboard says which rule it was. You can take every rule back.

## Done when
- For a gaming edit: every large face that you removed, added, made longer or shorter, or changed is told once, with its time and its reason.
- For two recordings: every stretch where another view is seen than EditKaro chose is told, also when you cut the video shorter in between.
- Nothing is told that you didn't change.
- One change gives no offer. The third place, or the second video, does.
- After a yes, a new edit of that kind really does it: tested with one gaming rule and one rule for two recordings.
- What EditKaro learns from other edits (cuts, clips, zooms, sounds) stays the same.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## What I need from you
**One real edit of each kind, changed by you in Resolve and saved with "EditKaro save my edit"**: a gaming video, and a tutorial or podcast. No such
edit exists yet, so until then it is tested with made-up ones. The task can be built before that, but only your edit proves it.

## The way back
`"learn_views": false`: as today. A rule: "forget that rule". Your edit in Resolve is only read, never changed.

## Not in this task
Learning from your clicks on the storyboard (that is kept already). Changing an old video after a new rule. Learning from anyone else's videos.
Pictures you move by hand from one place to another inside a clip: Resolve doesn't tell its scripts about them.

## Result
Built on 26 December 2026 (branch `ek-035`).

1. **"Learn from my edit" has a new part: "Who is on screen (you changed 5 places)".** Each change once, with its time in your finished video and EditKaro's reason.
2. **From a change to a rule:** nothing from one change; the third place or the second video gives one question in plain words; after your yes the next video of that kind
   follows it by itself and its storyboard names the rule.
3. **Checked with made-up edits,** because no edit of yours with changed views exists yet: 29 cases whose changes are known (a gaming video, a tutorial, a podcast; clips switched
   off, deleted, trimmed, moved; a cut in between; an opening that shows a moment twice; EditKaro's own timeline missing). Each told once, nothing else told. The whole way was
   tested with one gaming rule (no large face for a smile) and one podcast rule (not both side by side when both laugh).
4. **Checked on a copy of your 10-minute stream video:** unchanged = nothing told. With 4 changes made by a script and 21 seconds cut out: exactly those 4, at the right times. 0.4 seconds.
5. **The rest of `learn` gives the same result as before** (all its old tests pass unchanged).

**Not perfect:** a picture you move by hand inside a clip (keyframes) and a compound clip can't be read, Resolve doesn't give them to a script. `learn` can't know that a word like
"smile" was wrong in the first place: it repeats EditKaro's own reason.

**To check (docs/test.md, "EK-035"):** [ ] a gaming edit where you changed three or more large faces; [ ] a tutorial or a podcast where you showed the other one; is every line true, is one
missing? [ ] the first offer, and the next video after your yes.

**Decided for you while you were away** (say it, and it changes):
- A difference under half a second is no change (your face longer or shorter: 0.4 s).
- What you had asked for yourself teaches nothing when you take it out again: it was one place, not your taste.
- A blurred private place you uncover is a warning, never a rule.
- "Sita is shown while listening" instead of "she": EditKaro doesn't guess who is a she.
- A rule against smiles also holds against Claude: `polish --check` refuses a large face there. Only your own click goes over it.
- "Large" (your face big in the middle, at most twice) stays where Claude chose it, also when a rule says "always jump": it is for the strongest moment.
- The corner you like is taken wherever it is mostly free. Where you work there, you sit somewhere else, as before.
- Dry lines, "a moment nobody measured", "both more often" and "my face more often while I work" are written rules only ("Claude will watch for it"): code can't find those moments by itself.

EditKaro's full tests pass with it joined into `develop` (commit 659b75a; 1,874 tests, 1 skipped, none failed).
