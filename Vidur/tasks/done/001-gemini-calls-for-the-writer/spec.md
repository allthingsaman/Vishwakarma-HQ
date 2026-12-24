# Spec VD-001: Gemini's free calls go to the meme writer first, and the experiments work

- **Written:** 22 December 2026
- **Research last checked:** 22 December 2026
- **Code:** Vidur's repo (Advisor-Vidur), a new branch `vidur-1.22.0` from `vidur-1.21.0` (the code on the server)

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer about Gemini's free limits, thinking tokens and busy replies.
2. Check that the facts below still hold, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know

### Research
- **Free limits are per project, not per key**, and the day's limits turn at midnight Pacific time (13:30 in India in
  December). Each model has its own limits ([Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)).
  So only keys from different Google projects add calls. Vidur measured about 20 calls a day per model per key on the
  free tier (11 December).
- **Thinking counts against the answer's room.** Developers report that a thinking model's thinking tokens come out of
  `maxOutputTokens`, and a reply can end with `finishReason: MAX_TOKENS` and no text at all; the advice is a much larger
  limit or less thinking ([Gemini 3.8 Flash: does maxOutputTokens include thinking tokens?](https://discuss.ai.google.dev/t/gemini-3-8-flash-high-does-maxoutputtokens-include-thinking-tokens/181077),
  [Gemini 4 Argon: thought-only MAX_TOKENS](https://discuss.ai.google.dev/t/gemini-4-argon-thought-only-max-tokens-with-preserved-signatures-including-thinkinglevel-low/198148),
  [2.5 family: no response when limiting output tokens](https://discuss.ai.google.dev/t/regression-bug-in-2-5-family-no-model-response-when-limiting-output-tokens/96462)).
  Google's own docs are not clear on it, so the laptop trial measures it on our models.
- **Busy replies may count.** Developers report that a 503 "model is overloaded" reply is counted against the day's
  limit ([503 counted against the rate limits](https://discuss.ai.google.dev/t/503-the-model-is-overloaded-is-being-counted-against-the-rate-limits/109581),
  [do 503 responses count towards the daily quota?](https://discuss.ai.google.dev/t/do-api-calls-which-result-in-503-responses-count-towards-the-daily-quota-limit/109605)).
  No official word. Vidur tries a busy model 3 times, so busy spells may burn calls. The counter records busy replies
  apart, so two days of numbers settle it.

### The code today
- `vidur/ai.py` `ask` (about line 47): the chain is the role's model, then one spare (`spare` or `ai.backup`). Each
  model gets up to 3 tries (`TRIES_PER_MODEL`); a 503 rests a few seconds and tries again. `_read` (about line 260)
  drops the reply's `finishReason`, so a cut-off answer looks like an answer.
- `vidur/keys.py` `KeyPool`: `usage` rows per day, service and key (calls, errors); model rests in meta
  `ai_model_rests`. Nothing is counted per model or per step.
- `vidur/settings.py` (about line 71): `meme_judge` = Gemini 3.5 Flash with `spare: meme_writer` (Gemini 4 Hydrogen).
  The judge's role also serves the shortlist and pair judging (`publish/memewriter.py` `shortlist`, `pairwise`), the
  truth and did-it-land checks (`_ask_checker`, `CHECKERS = ("meme_judge", "meme_spare")`), the last look
  (`publish/memes.py` `last_look`, picture so Gemini only), the song pickers (`publish/songs.py`, `publish/music.py`).
  When 3.5 Flash is out on every key, all of these move onto Hydrogen and use up the writer's calls.
- `vidur/publish/experiments.py` `design` (about line 342) asks `meme_writer` with `max_out` 2500 and throws the
  error away (`_ask(...)[0]`), so every failure reads "no answer". `vidur/publish/night.py` (about line 241) does the
  same with 2000.
- Direct Gemini calls outside `ai.ask`: `publish/igreplies.py` (about line 544) and `videomemory.py` (about line 285),
  the video watches.

### The evidence
- The server's database (`~/.hermes/vidur/vidur.db` on `ssh vidur`): table `usage` (every Gemini key errors on 2 to
  3 models a day since 14 Dec, about 340 calls a day), meta `ai_model_rests` (22 Dec 10:33: Hydrogen and 3.5 Flash
  resting on all 6 keys until 13:29), `ig_posts.made` (writer and judge per meme), table `experiments` (empty).
- The meme job's outputs on the server: `~/.hermes/cron/output/47a0bd833791/` (21 Dec 19:12 "no experiment … no
  answer", 21:48 "no meme … the AI models were busy").
- The memory note `content-assistant-idea.md`, entry of 22 Dec 2026.

## The plan
One commit per step, on `vidur-1.22.0`.

1. **The call counter.** DB layout 40: table `ai_calls (day, service, model, key_name, step, calls, ok, limited, busy,
   cut, failed, tokens)`, primary key on the first five. `KeyPool.note(key, model, step, outcome, tokens)` adds to it
   (the service's own day, like `usage`). `ai.ask` notes every try; `ai.see`, `ai.embed` and the two video watches too.
   The step is found by itself: the first calling function outside `ai.py` and the meme writer's small ask helpers
   (`memewriter.pairwise`, `memes.last_look`, `experiments.design` …), so no caller changes. A Gemini reply that ends
   with `MAX_TOKENS` is "cut". `python -m vidur calls [days]` prints per day: each model's calls (ok, limit, busy,
   cut), then the steps that used them. Also from the chat through `vidur_command`.
2. **Calls left per model.** `KeyPool.left(service, model)`: over the keys not resting for that model, the setting
   `limits.gemini.calls_per_model_day` (default 20) minus today's counted ok, busy and cut calls (busy counted, to be
   safe, until the counter shows otherwise). A key Google stops early rests as now, so the count corrects itself.
3. **What the writer still needs today.** `memes.writer_need(settings, conn, now)`: the meme slots and experiment
   slots not made yet before Gemini's day turns, and the night's designs when 1 AM comes first, times the calls each
   takes (2 writer calls a meme, 2 designer calls plus 2 writer calls an experiment, 2 per page at night), plus half
   again for busy spells.
4. **The judge borrows only what the writer can spare.** `spare` may be a list: `meme_judge.spare: [meme_writer,
   meme_spare]`. In `ai.ask`, a spare model that is the main model of `meme_writer` is asked only while
   `left > writer_need`; otherwise it is passed over ("kept for the meme writer") and the next spare answers
   (NVIDIA's big model, `meme_spare`). `_ask_checker` skips `meme_spare` when the judge's chain already asked it.
   Settings checks and `vidur_settings` accept a list. With the old setting the old chain comes back.
5. **The designer and the night get room to answer, and say why they fail.** `max_out` 2500 → 8000 (designer) and
   2000 → 6000 (night), unless the laptop's numbers show another size; the error list is passed in, so "no answer"
   becomes the real reason (cut off, no calls left, busy). `ai.Reply` carries `finish`.
6. **Decided by the trial's numbers, not before:** fewer judge calls per meme (for example 36 pairs a call instead of
   30, so 2 calls instead of 3) only if the trial shows the pair judging is a big share and the picks stay the same;
   fewer tries on a busy model only if busy replies turn out to count.

## Tests
- Unit tests (made-up data): `tests/test_keys.py` (note, left), `tests/test_ai.py` (step names, cut replies, the
  judge passing over the writer's model when nothing can be spared, the old chain with the old setting),
  `tests/test_memes.py` (`writer_need` on a made-up day), `tests/test_experiments.py` and `tests/test_night.py` (the
  reason in the "no style" line), `tests/test_settings.py` and `tests/test_chatctl.py` (a list spare), `tests/test_db.py`
  (layout 40). The whole suite: `python -m unittest`.
- The laptop trial (Vidur's rule: the server's models, real material, nothing posted; Claude reviews every output and a
  fresh reviewer reads them too):
  1. A fresh copy of the server's data in `private/lab/` (the old database kept as `vidur.db.before-2026-12-22`).
  2. Gemini key 1 only (the server's Gemini keys blanked in the run), NVIDIA and Groq as on the server.
  3. `memes experiment` for both pages: the designer's thinking and answer sizes, with the old room and the new.
  4. `memes trial 1` for one page with the counter on: calls per step and per model for one meme.
  5. The same shortlist judged by 3.5 Flash and by NVIDIA's big model: how often they agree, pair by pair.
  6. The judge passing over Hydrogen on the lab's data with its rests set by hand.

## Docs to update
`docs/building.md` (a new section 3.30 for 1.22.0, and 3.26's chain), `CHANGELOG.md`, `README.md` only if the models
table changes, the example settings (`settings/vidur.example.yaml`), `CLAUDE.md`'s models line, `../HANDOVER.md` and
the memory note.

## Cost and risk
- One window; the laptop trial needs Gemini key 1's own day of calls (about 20 a model), so the trial is kept small.
- NVIDIA's big model is slow: a pair-judging call on it may take a minute or two. The meme job already allows that;
  watch the run times.
- The count of calls left is our estimate; Google's real limit may be lower some days. Then a key rests at its first
  "limit" reply, as now, and the judge goes on to NVIDIA.
- Deploying needs the owner's yes after the trial, outside the :40 to :46 window, and restarts Hermes (new DB layout).

## Changes while building

- **One commit, not one per step** (`7b226d1` on `vidur-1.22.0`): the steps share the same few files (`ai.py`,
  `keys.py`), and each step alone would leave the tests half done.
- **A switch for the reserve**: `limits.gemini.keep_for_writer` (default true). False turns the "kept for the meme
  writer" check off without touching the chain, so the way back is one setting he can change from the chat.
- **A cut-off JSON answer goes to the next model at once**: asking the same model again would be cut the same way, so
  it is not retried. A cut-off plain answer that has text is still used, as before.
- **The tests sit in one new file**, `tests/test_calls.py` (19 tests: the counter, the judge's chain and the reserve,
  the settings, `writer_need`), plus one in `tests/test_experiments.py` (the designer says it was cut off). The suite:
  1071 tests pass (1051 before).
- **`calls` is a safe read command in the chat** (`vidur_command`), like `status`.
- **Docs** (`74f91b2`): CHANGELOG, `docs/building.md` 3.30, the example settings; an experiment's own calls in
  `writer_need` got their own number (`TEST_CALLS`, 2) instead of borrowing `experiments.TRIES`, which means something
  else (the same value, so the result is the same).
- **Dry run on a copy of the server's data** (22 Dec, 11:15 copy, made-up key values, no internet): at 11:15 Hydrogen
  rests on all 6 keys (0 left, the writer needs about 6), so the judge goes to NVIDIA; at 13:35 120 are left and the
  writer needs about 51, so the judge may borrow Hydrogen; with 84 Hydrogen calls counted by 18:00, 36 are left
  against 51 needed, so they are kept for the writer.
- **The trial with real models ran** on 22 Dec, 15:20 to 16:15 IST, after the owner's go-ahead ("You can go ahead and
  start the trial"): Gemini key 1, then the server's last key (6) when key 1's day was used up; nothing posted. Google
  was very busy: 77 Gemini calls, 18 answered, 55 busy.
- **Found by the trial, fixed in the same version** (`eea0694`, `c5a166b`):
  - Busy replies count against the free day (a key's 21st call was refused after 17 busy replies). Step 6's second
    half is done: a busy Gemini model is left for its backup after two tries, not three.
  - The designer's room was the cause of "no answer" (2,500: cut off thinking; 8,000: answered). Two more reasons no
    experiment was made: the designer didn't know the page's checks (a style of made-up counts, 12 of 12 turned
    down), and the writer copied pictures the page doesn't have (12 of 12). Both fixed in the prompts; the first
    experiment was then made end to end.
  - NVIDIA's big model, the judge's last line, reasons before it answers and was cut off with 4,000 and 6,000 tokens.
    A model's own room is now a setting; it gets 12,000. With room it always answered, and on one shortlist its ranking
    was closer to a blind human-style ranking than the usual judge's.
- **Left for the counter's numbers after the deploy**: how often the meme writer's model is cut off while thinking, and
  step 6's first half (fewer pair-judging calls); then the exact number of Gemini keys.
