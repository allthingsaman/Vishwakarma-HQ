# Spec EK-033: Unclear words, heard twice, asked once

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": finding wrong words in a transcript,
   a second Hindi-English model.
2. Check that the facts below still hold: versions, licences, and the code as it is today. If EK-034 is built, its rough words are a free second
   hearing.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- **The model's own doubt is a weak sign.** A study of nine models, Whisper among them, found for Whisper: of the words marked as doubtful about half
  were really wrong (0.48), and about half of the wrong words were marked (0.54). Showing the marks to 36 people did not make them correct faster or
  better, and 10 of them found it irritating (https://arxiv.org/html/2503.15124v1). So: never show all doubtful words, always play the sound.
- **It writes with confidence where nobody speaks** (music, noise): https://arxiv.org/html/2501.11378v1. A game is full of both.
- **Two different models that agree** is what the owner's other tool, ClipKaro, uses. On one stream: 583 words put right by itself, 176 left as
  doubts. No study was found that measures this for Hindi-English, so it is measured here (below).
- **The second model:** `nikh360pro/capsbro-hinglish-ct2` (https://huggingface.co/nikh360pro/capsbro-hinglish-ct2, Apache 2.0, the `int8` folder is
  1.6 GB; Hindi in Devanagari, English in Roman). It is made from `Trelis/whisper-hinglish-preview`, which makes the fewest mistakes on accented
  Hindi-English in the newest comparison found: 12.0 of 100 words wrong, against 17.6 to 32.1 for three others (the table on the page below; measured
  by a competitor of it).
- **A smaller one:** `Hamzakhan27/duolect-hinglish-turbo-ct2` (16 Dec 2026, CC BY-SA 4.0, 1.6 GB,
  https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo-ct2). Smallest: `MSpider3/whisper-hindi2hinglish-swift-ct2` (78 MB, Apache 2.0). All three
  run with `faster-whisper`, which is installed. Neither of the two large ones was found on this computer on 26 Dec 2026.

### The code today
- `transcript/words.json`: every word has `w, s, e, p` and sometimes `unsure`. `transcribe.py` `unsure_stretches()` and `relisten()` set `unsure` for
  stretches (from 4 words and 1.5 s).
- **`captions.py` looks at neither `p` nor `unsure`:** `kept_words()` (106) and `cues()` (117) show everything.
- `captions.py` `names_list()` (339) and `--names`: names and numbers, right after `takes` and before the plans. Claude asks once about names.
- `fixword.py`: changes the words, keeps `words-before-fixes.json`, writes the transcript again. `questions.py`: a question is asked once, with the
  time in his own recording.
- The plans (`plan.json`, `polish.json`) point at exact words (`say`, `broll.find_words`). A word corrected later is not found there any more.
- `boardserver.py`: a page on this computer only (127.0.0.1, a key, its own cookie). `shorten.py` and `stream.py` use it for their own pages. It
  serves the page and its pictures only: no sound yet.
- ClipKaro's `hearing.py`, `rehear.py`, `wordcheck.py`: the second hearing, the comparison, and `NEGATIONS` (no fix may add or drop a "nahin"). Same
  owner: copy what is needed with a note at the top of the file, never import. Useful numbers there: batch 2 on the 4 GB card (8 ran out of memory);
  start 5 seconds before the line (with less, the first line was missed).

### The evidence
Counted on 26 Dec 2026, on this computer only:

| Project | Words | `p` under 0.45 | `p` under 0.6 | `unsure` |
|---|---|---|---|---|
| the whole stream (`output/stream-20-dec`) | 9,944 | 1,476 | 2,200 | 169 |
| its 10-minute video (`output/stream-20-dec-10min`) | 1,334 | 251 | 356 | 17 |

## The plan
### Phase 1: find, rank, ask, and reach everything
1. **`unclear.py`, `python run.py unclear <project>`.** It works on the kept words only. A candidate is a word that carries meaning (not "hai", "to",
   "matlab"), with a low `p`, or inside an `unsure` stretch, or a name written in two ways.
2. **Second hearing:** only the sentences with candidates, each from 5 seconds before, with the second model on the card (batch 2, never beside
   another heavy job). Compared by sound (`norm_token`/`sound_key`), so "Raavan" and "Ravan" agree.
   - both the same: not a candidate any more;
   - the second one says a name EditKaro knows (`known_names()`, a corrected name): put right by itself with `fixword`, told in one line. Never when a
     negation changes, never when `p` is high;
   - they differ, or one hears nothing: stays.
3. **Rank** by where a viewer meets the word: title, cold open and posting texts; names and pop-ups; burned-in captions; the .srt file. Then by how
   often the same word comes, then by how unsure it is. The same sound is one question for all its places.
4. `"ask_unclear_words": 8`. Nothing over a fixed line of doubt: no page, no message. The line comes from the measurement below.
5. **Who speaks:** in a gaming video a stretch of game sound is not told apart for sure. EditKaro offers "Not me", it never decides it. His click puts
   `"caption": false` on those words: they stay in the transcript, out of the captions.
6. **The page** (`write_page` as in `stream.py`, its own `Board`): one row each, as in the task. `W01.m4a`, 3 to 6 seconds, cut from `audio16k.wav`.
   New route for `W\d{2}\.m4a` only; the page's rules get `media-src 'self'`. Space plays the row, Enter goes to the next. Works on a phone-sized
   window.
7. **When:** right after the names check, before the reader and the plans, so nothing points at an old word. In a stream: after his yes to the list of
   scenes, on the short video only. It joins the names question: one message, not two.
8. The edit does not wait. The page opens, the work that needs no words goes on; at the next step that reads the words, unanswered rows stay as heard.
   His answer later: `fixword`, and every `say` in the plans with the old words is changed too (new helper in `fixword.py`, also for fixes by hand).
9. A corrected word gets `"fixed": true` and `p` 1.0. `relisten()`, `repair_stretched()` and a second hearing leave it alone.

### Phase 2: remembered for the next video
10. Table `heard_names` in `library.db`: wrong, right, the sound, genre, game or channel, how often, when. Only names and terms, only from **his**
    answers. It stays on this computer.
11. What a video is about: `project.json` `"game"` or `"series"` (from his words, or the stream's own title and category; he can say it).
12. The next video of the same game: after `takes` the names are put right by themselves when the sound fits **and** the word there was unsure or is
    no ordinary word. One line: "Put right as you told me last time: Jatayoo -> Jatayu (4 places). Wrong? Say it." `unclear --undo`,
    `--forget "<name>"`. Another game: nothing is applied.

### Measuring (before the page is built)
On `output/stream-20-dec-10min` (a copy of the project): for 60 candidates write down what both models hear, and a third one too; compare the texts.
(Only he can really listen: his answers to the first list are the true test.) Count: how many the second hearing settles, how many are left, how long
it takes. The line of doubt is set so that 8 rows remain. **If the second model settles fewer than one in three, don't use it:** the ranking alone
then chooses the 8 rows, and the spec says so.

**Settings:** `"ask_unclear_words": 8` (0 = as today), `"remember_names": true`.

**Done when:** the points in task.md, and the list of phase 1 is made on the copy, with its numbers in "Changes while building".

## Tests
- New `tests/test_unclear.py`: candidates, ordinary words left out, same sound grouped, rank, the limit of 8, a negation never changed, an answer
  reaches captions, transcript, pop-ups and the plans' `say`; "Not me" is out of the captions and still in the transcript; an unanswered row changes
  nothing.
- `tests/test_first_storyboard.py` (it tests `boardserver.py` today): only `W\d{2}.m4a` is served, no other path; no key, no sound.
- Remembering: same game yes, other game no, undo. The test database is never his real one.
- Made-up sentences only ("Jatayu ne Raavan ko roka"). Models are not needed for the tests: the hearings are small files.

## Docs to update
`docs/usage.md` (the command, two settings), `docs/user-guide.md`, `docs/research.md`, `docs/architecture.md`, `docs/test.md`, `BE-SMART-USER.md`, the
skills `edit-video` (after the names check), `full-edit`, `storyboard`, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
- **Size:** medium. Phase 1 is most of it; phase 2 is small.
- **Claude usage:** small: one short list. **Card:** the second hearing of a few minutes of speech; its time is not known yet, it is measured.
  **Download:** the second model once, 1.6 GB, into the cache on D.
- **Risks:** a question too many annoys him (the limit, and asked once). A fix by itself that is wrong (only known names, told, undone in one step). A
  remembered name in the wrong place (same game only, unsure words only).
- **What only he can say:** whether the first list asks about the right words.

## Changes while building
**Step 0:** two searches found nothing newer or better, and no study that measures two models against each other for Hindi mixed with English. The facts of the spec still hold.

- **The second model is the one EK-034 brought** (Apex, 0.8 GB, Apache 2.0, https://huggingface.co/abhayhadez/anchor-hinglish-apex-ct2), not capsbro (1.6 GB more to download): it is
  here already and writes English letters like the first one. Its weak side: the same makers as the first model, so both can share a mistake.
- **And it is not used by itself.** Measured on the 31 places of the 10-minute video (182 s of sound, on the processor): the same at 5, something else at 9, nothing at 17. One in
  six; the spec says: under one in three, don't use it. A third, independent
  model (large-v3-turbo, here already) was to check this too: on the busy processor one place took 13 minutes, so it was stopped. Not measured; the command for the card is in 5.
  `unclear <project> --listen` still does it, and its words become guesses.
- **So the guesses come from Claude,** who reads the list in its sentences anyway: `--guess "W1=kam hai / kam thi"`. Buttons only, never an answer.
- **No card, no waiting:** the list takes about two seconds.
- **When:** after `cut`, not right after the names check: only then is it known which words are in the video. The names question joins it.
- **New: a moment is asked once, not once a video.** Two videos from one stream share scenes (`answered_before`, by the file and its own second).
- **New: what the game writes on the screen** (read by code since EK-028) is laid beside what was heard and shown to Claude instead of asked.
- **New: `was`.** A corrected word keeps what was heard, so a plan written later with the old word still finds its place; `polish` and `post` look once more before they build
  (`fixword.still`).
- **The table `heard_names` makes itself** the first time and doesn't move the library's version number (EK-035 moves it to 12).
- **Stricter than the spec:** a remembered name never replaces an everyday word, and a word heard clearly only when it is written like a name.
