# EK-035: EditKaro learns when you change who is on screen

- **Status:** approved, building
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
<Filled when done: what was built, where, and what to check.>
