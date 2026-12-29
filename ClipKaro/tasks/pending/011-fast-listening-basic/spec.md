# Spec CK-011: Fast listening in basic mode

- **Written:** 29 December 2026
- **Research last checked:** 29 December 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": a
   smaller or faster Hinglish speech model above all.
2. Check that the facts below still hold: the model's size and licence, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
No search online was made for this spec. It rests on a measurement on the owner's laptop (29 December 2026, an NVIDIA
card with 4 GB).

### The code today
All in ClipKaro at `5c82b47`.
- `clipper/fetch.py:1073` `_transcribe()`: the Hinglish model hears each piece of speech on its own
  (`decode_in_pieces`), then `fill_gaps`, `repair_stretched` and `relisten`. Good and slow.
- `clipper/fetch.py:1400`: the second hearing of the whole video starts by itself when `hearing.wanted()` says so.
- `clipper/hearing.py:55` `wanted()`: does not look at the mode. Basic mode listens exactly like the others today.
- `clipper/parts.py`: `--mode quick` is saved in project.json `"wish"`, but only after `fetch` has run.
- `clipper/card.py` (CK-008): every model that uses the card asks it first and has its need in `NEED_MB`.
- EditKaro's `editkaro/quickwords.py`: speech joined to windows of up to 28 s, a model of half the size
  (`abhayhadez/anchor-hinglish-apex-ct2`, 0.8 GB, Apache 2.0), and words marked `"quick": true` that the captions refuse.

### The evidence
The 44 clips of `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/`:
- 30.6 minutes of sound were heard in 190 seconds.
- 28 of 125 confirmed lines were missing.
- Not measured: whether Claude picks the same moments from the fast words.

## The plan
1. **The mode is known first.** `fetch --mode quick` saves the wish before listening. The skill passes it when the
   message asks for basic or quick mode. A setting `"basic_listening": "fast" | "careful"` (default `fast`).
2. **The fast listener.** `clipper/quickwords.py`, after EditKaro's file: only for Hindi and Hinglish, in basic mode, on
   an NVIDIA card. Without a card, or with a busy one, it goes on as today. Its need goes into `card.NEED_MB`.
3. **The words are marked** `"quick": true`, and the second hearing of the whole video is left out in basic mode.
4. **The picked clips are heard carefully.** Before captions, every picked range (with some seconds around it) goes
   through today's `_transcribe` steps, and those words take the place of the fast ones. Then the clip's borders are
   checked again. Careful listening of the clips (`rehear`, `wordcheck`) stays as it is.
5. **A guard.** `romanize`, `cut` and `edit` stop with a plain message when a clip still holds fast words.
6. **From basic to standard.** Asking for standard or advanced on the same video later listens again in full.

## Tests
- Unit tests in `tests/test_clipkaro.py`: the way chosen for each mode, language and card; standard and deep take today's
  steps; the guard; fast words replaced in a picked range and nowhere else.
- On real files, on a copy: the whole stream once in basic mode. Time it. Then compare the moments Claude picks from the
  fast words with the 44 picked before, and write the number down here.
- One Hindi podcast, for the share of lines lost on calm speech.

## Docs to update
README (the table of modes), `docs/usage.md`, `docs/architecture.md`, the skill (Modes, 2a-2), CHANGELOG,
`docs/since-v1.1.md` (marked ↔).

## Cost and risk
- No extra Claude usage.
- One more model: 0.8 GB. EditKaro already has the same model on the owner's laptop, so use that copy there and do not
  download it twice.
- A big moment made only of a shout can be missed. That is the price of basic mode, and the report says so.

## Changes while building
None yet.
