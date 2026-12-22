# VD-001: Gemini's free calls go to the meme writer first, and the experiments work

- **Status:** approved (building, tested on the laptop first)
- **Project:** Vidur
- **Kind:** fix (proposed by Claude, from the owner's health check)
- **Size:** one window
- **Asked:** 22 December 2026, in a Vidur health-check chat
- **Approved:** 22 December 2026, on Claude's plan "fixes 1 and 2 plus the call counter": "yes, write the plan and
  test it on the laptop". Before that he offered more Gemini keys "because we don't want to compromise our output";
  Claude advised the free fix first and an exact key count after two days of the counter, and he agreed.
- **Spec:** [spec.md](spec.md)

## What you want
His words: "every day the health check where all out of 6 keys of Gemini hitting their model limit. So see if hitting
the limit, is making some problem or not, because if we are getting this error means we tried to use that, so
probably that task got failed." And later: "we don't want to compromise our output."

So:
- The meme writer he chose (the strong Gemini model) writes the memes again, every slot, all day.
- The meme judge keeps judging when its own model runs out, without taking the writer's calls.
- The daily 🧪 experiment memes are made, as planned since 12 December.
- Vidur counts every AI call by model and by step, so we know who uses what and can say exactly how many keys are
  enough.

## Why
The health check of 22 December found, on the server's own records:
- Gemini's free calls are used up every day, usually by the morning. When the judge's model runs out, its calls move
  onto the writer's model (its "spare"), so the writer has none left. Since 20 December the backup model wrote every
  meme, and about one meme in three went out without the judge.
- Not one experiment has been made since the feature went live on 12 December: the designer gives "no answer" every
  time.
- The usage table counts calls per key only, so nobody can see which step or model used the calls.

## Done when
- `python -m vidur calls` lists yesterday's and today's AI calls by model and by step (ok, limit, busy, cut off).
- With the judge's own model out and the writer's model needed for the day's memes, the judge goes to its last model
  and leaves the writer's calls alone (a test shows it).
- `memes experiment` on the laptop makes an experiment meme for each page with the server's models.
- A one-meme laptop trial with the server's models works, and its call count per step is written down.
- Vidur's tests pass (`python -m unittest`), with new tests for each change.

## The way back
Two settings bring the old judge back, with no deploy: `limits.gemini.keep_for_writer: false` (the judge borrows the
writer's model again, as before) or `ai.meme_judge.spare: meme_writer` (the old chain itself). The rest only adds a
counter and gives the designer more room to answer; the commit before 1.22.0 undoes all of it.

## Not in this task
- The health card's wording ("may have failed") and a per-model line: next, once the counter has two days of data.
- The song test review (due 23 December): its "with song" half is spoiled by the same shortage; his call.
- The YouTube posting-time picker that names 3 AM and 5 AM.
- More Gemini keys: decided after two days of the counter.

## Result
