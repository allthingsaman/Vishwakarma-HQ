# Spec CK-012: Hinglish recognised under English game voices

- **Written:** 30 December 2026
- **Research last checked:** 30 December 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": above
   all, a small free model that tells spoken Hindi, Hinglish and English apart.
2. Check that the facts below still hold: the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Three short searches on 30 December 2026; the papers were seen as summaries, not read in full.
- Language finders do badly on mixed Hindi and English speech: [a 2026 paper](https://aclanthology.org/2026.findings-eacl.242)
  reports near-zero accuracy for some of them. So a new model is no sure win, and the plan stays with the small one that
  ClipKaro already has.
- [Another 2026 paper](https://arxiv.org/pdf/2610.20263) is about finding the language of Indian speech. Look at it in Step 0: is its
  model free, small and good on Hinglish?

### The code today
In ClipKaro at `af2bf64`.
- `clipper/fetch.py:451` `detect_language()`: for a long video it takes 4 stretches of 2.5 minutes, keeps the speech in
  them, hears 4 pieces of 30 seconds with the small speech model (`base`, on the processor) and **averages** the
  answers.
- `clipper/fetch.py:478` `resolve_language()`: Hinglish when Hindi or Urdu comes first, or when English comes first and
  Hindi and Urdu together have at least 25 %.
- An average cannot see the streamer: a few pieces of clear Hindi disappear under many pieces of English game voices.
- `clipper/fetch.py:1159`: the hint "Not right? rerun with ..." is printed only when the answer was Hinglish.
- The first answer decides the speech model, the careful listening (`hearing.wanted`), basic mode's fast listen
  (`quickwords.listen`) and the Roman captions.

### The evidence
Measured on the owner's laptop on 30 December 2026.

| Recording | Today's check | Today's answer |
|---|---|---|
| the GTA 6 stream, `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/` | English 51 %, Hindi 15 % | English (wrong) |
| five talk recordings (2.6 to 7.7 minutes) | Hindi 66 to 97 % | Hinglish (right) |

- **More pieces with the same average do not help:** 40 pieces of 30 seconds over the whole stream gave Hindi 10 %,
  English 42 % on average.
- **Counting the pieces does:** 16 places, one minute each, only the speech in it (up to 30 seconds). 13 had enough speech.
  Hindi beat English in 6 of the 13, and had at least 50 % in 4. In the pieces where only the game talks, Hindi was at 0 to 3 %.
  It took 9 seconds in place of 4.
- Three talk recordings with 6 such pieces each: Hindi won all of them.
- **Not measured:** English videos. No recording of one was on the laptop. How often an English video has a piece that
  looks like Hindi decides the numbers in step 2.
- The same 25 seconds of the owner's speech, written down as English, came out as different sentences with another meaning.

## The plan
1. **More and better pieces.** `detect_language()` takes 16 places spread over a long video (6 for a short one), one minute
   each, and hears only the speech in them, up to 30 seconds. It returns the answer of every piece, not only the average.
2. **Count, don't average.** Hinglish when today's rule says so, **or** when Hindi (with Urdu) beats English with at least
   50 % in 3 pieces or more and in at least 15 % of the pieces. The two numbers are a first guess: set them on real English and
   Hinglish videos, and write the table here.
3. **A hint for close cases only.** One or two Hindi pieces and a title with clear Hindi or Hinglish words, or a language
   given by the video's page: Hinglish. The title alone never decides.
4. **Say it.** `fetch` prints in both directions how many pieces were Hindi and how to change it. It saves this in
   project.json (`"language_check"`). For a close case the skill has Claude look at the first lines of the transcript before
   going on: when they make no sense for the title, run again with the other language. No question to the owner.
5. **The order stays:** what the message says, then settings.json `"language"`, then this check.

## Tests
- Unit tests in `tests/test_clipkaro.py`, with made-up answers per piece: a streamer under English game voices; a talk video;
  an English video with one odd piece; a video with almost no speech; the hint for close cases; the message and the setting
  still win.
- On real files, the check alone (a few seconds each): the stream above, the talk recordings, and at least five English
  videos (two gameplay, one with an Indian speaker). Download the sound only, into a test folder.
- The first 20 minutes of the stream once through `fetch` without `--lang`: Hinglish, the same words as with `--lang hinglish`.

## Docs to update
`docs/hinglish.md`, `docs/usage.md`, README (the table of problems), the skill (step 1), CHANGELOG, `docs/since-v1.1.md` (marked ⬆).

## Cost and risk
- No Claude usage, about 5 seconds more per video, on the processor.
- The risk is an English video taken for Hinglish: the Hinglish model repeats lines on English speech. That is why English
  videos are tested before the numbers are set.

## Changes while building
None yet.
