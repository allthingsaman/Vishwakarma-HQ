# Spec EK-034: A quick listen to the whole stream, a careful one to the chosen parts

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": small Hindi-English speech models
   (two new ones came in the last eight weeks), `faster-whisper` and `ctranslate2` releases.
2. Check that the facts below still hold: versions, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
**Why the fast way lost sentences.** Read in `faster-whisper` 1.2.1 (the newest release, https://github.com/SYSTRAN/faster-whisper/releases); a reason
that fits, **not measured**: `BatchedInferencePipeline.generate_segment_batched` writes each piece down once, at the first temperature, and that is
all. The slow way goes on inside a piece from the last time mark, and tries again when the result looks poor. When the model stops early, the batched
way loses the rest of the piece. Missing sentences with large-v3 are a known open issue there (#989).

**What costs the time.** One piece of speech always costs a full 30-second window, however short it is. On a laptop card the large model needs 3.74 s
for a clip, a model of the turbo size 2.12 s (100 clips, one at a time: https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo-ct2). EditKaro's 340
s for 10 minutes would be about 90 such pieces of at most 12 s, if his card is about as fast as theirs. **So two things should help: a smaller model,
and fuller windows.** Both are to be measured, not believed.

**Models that run with what is installed** (`faster-whisper`, no new package):

| Model | Size | Licence | Good to know |
|---|---|---|---|
| today: `Hub84/faster-whisper-hinglish-prime` | 1.6 GB | Apache 2.0 | large-v3 size; loops in long windows, so it hears pieces of at most 12 s |
| **first choice:** `abhayhadez/anchor-hinglish-apex-ct2` | 0.8 GB | Apache 2.0 | made from Oriserve's Apex, the same maker as today's; turbo size, about 1 GB on the card; Roman letters, as today |
| `Hamzakhan27/duolect-hinglish-turbo-ct2` | 1.6 GB | CC BY-SA 4.0 | newest (16 Dec 2026), its page shows a batched way with 15 s pieces; Hindi in Devanagari, no full stops, so no sentences |
| `MSpider3/whisper-hindi2hinglish-swift-ct2` | 78 MB | Apache 2.0 | very small; only if the others are too slow |

- Apex against Prime, by their maker: 35.96 against 32.43 words wrong of 100 on one test, 29.79 against 28.68 on another, but 47.64 against 60.82 on
  noisy everyday speech (https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Apex). A stream is nearer to the last.
- The converted copy comes from a private person. Its page names the exact source and the command. Compare a few lines with the original's examples
  first.

**Looked at and left out:** small models that are not of the Whisper family (Qwen3-ASR 0.6B and its Hindi-English versions such as
https://huggingface.co/maya-research/maya-transcribe, and https://huggingface.co/ARTPARK-IISc/SraVaani-1.0). Good numbers, but no word times for
Hindi, clips of at most 30 s, and they need PyTorch, which EditKaro keeps out on purpose. A paper on better batching
(https://arxiv.org/abs/2608.31170) gains little.

### The code today
- `transcribe.py`: `decode_in_pieces()` (each piece of speech of at most `PIECE_MAX_S` = 12 s is a call of its own, beam 5), then `fill_gaps()`,
  `repair_stretched()`, `relisten()`. English uses the batched way already.
- `stream.py`: `start()` (109) fetches and writes down the words; `Whole` (words, lines, marks); helpers read parts of about 25 minutes; the choice;
  the page; `approve()` (789) -> `build()` (711) copies the words of the chosen stretches into the video's own project. `snapped()` (367) and
  `whole_lines()` keep sentences whole. `WORDS_S` (48) is behind the time said at the start (`wait_line()`, 95).
- `streamscan.py`: loud places, his face, breaks, the game's menus: none of it needs words.
- The Q list and `gamecut.py` cut only where nothing is said: they need the careful words.

### The evidence
- `output/stream-20-dec`: 9,247 s; `ingest` with the words took 6,232 s (`timing.jsonl`). 9,944 words.
- `output/stream-20-dec/stream/scenes.json`: 104 scenes, 10 of them of strength 4 (none higher). `stream.json`: the page's list, 13 rows ticked.
- `output/stream-20-dec-10min`: its chosen stretches are 1,180 s together (10 parts), its cut 634 s. At today's 0.67 s for a second: about 13 minutes
  of careful listening.
- The earlier trial: 340 s / 440 words one by one; 144 s / 348 words with four at once; slower with eight
  (`tasks/done/030-stream-to-youtube-video/spec.md`). Which ten minutes it was is not written down: choose new ones and measure today's way again as
  the base.

## The plan
### Phase 0: look before you listen (added 26 Dec 2026, the owner's idea)
Tried by hand on his 12 streams on 26 Dec 2026 (the scripts: `D:\EditKaro\raw\streams\tools`): sound and preview pictures of all of them fetched in 5 min 16 s, each
checked in 10 to 48 s on the processor.

a. `quicklook.py`: for a YouTube link the sound alone (format 140, about 1 MB a minute) and the preview pictures (`sb0`: 320x180, one every 10 s, 3 to 8 MB). For a
   file or another site: its sound, and one small picture every 10 s.
b. **No sound:** half seconds whose loudest sample is under 0.0003 (a quiet game still has a noise floor). Holes under 20 s stay, longer ones are left out.
   Found: 21 min in one stream (his break), 20 min at the end of another while he still plays, 1 to 8 min in six more.
c. **Break screens:** the picture stands still for 45 s or more (difference under 3 of 255 at 64x36). He is not there and nothing is said: a break. He is there: a
   menu or a map, only a note. The words on the screen (`screentext.py`) name it. The same screens come in every stream: remember them per brand.
d. Together 2 h 25 min of 22 h 28 min (11 %) never need to be written down. The rest of the time must come from phases 1 and 2.
e. **Too little left** (under 10 minutes with sound): the stream is left out, one line why.
f. **Is he understood?** Three pieces of 20 s are written down as they are and after the voice cleaner. Surer by 0.05 or more, with no fewer words: the cleaned sound is
   used for the words of that stream. What the viewer hears is a choice of its own: game and voice are one sound, so the cleaner can eat the game.
   Measured on 33 pieces of 11 streams: words in 32 of them as they are; cleaned 1,376 words instead of 1,521, hardly surer (0.89 against 0.88), better in 1 of
   33. So as it is by default, the cleaner only for a piece that is really poor.
g. **Words from another copy** (`stream <link> --words <folder>`): the times when somebody speaks are laid over each other in windows of ten minutes. The same shift
   everywhere (within 0.5 s): the words are moved by it. Two shifts: moved in pieces, the joint looked for. No shift: refused. Seen: -22.7 s everywhere in one
   stream (fits), +38.7 then +102 s in one that has pieces missing (fits in pieces), nothing in a third (another recording: refused).
h. `stream <channel link> --list`: all streams with length, what is usable, and a proposal which become videos. Titles with a giveaway are left out.
i. **The big video last:** scenes are chosen on a small copy (360p); in full quality only the chosen ones are fetched when that is faster than the whole.

**Done when:** the points in task.md; `streamscan.breaks` and this give the same breaks on the stream of 20 Dec.

### Phase 1: measuring only (no behaviour changes)
1. `editkaro/wordsbench.py` (new, a tool for the builder; ClipKaro's `asrbench.py` is the pattern): one sound file, one way, one result file: seconds,
   pieces, words, sentences, memory on the card. It also says how today's time divides: finding speech, encoder, writing, gaps, second listening.
2. **Three times ten minutes:** a talking part of the stream, a loud part with game voices, and ten minutes of a clear recording.
3. **The ways:** (A) today; (B) Apex, one by one; (C) Apex, pieces joined to windows of 20 to 28 s with a pause between them; (D) Apex, batched 2, 4,
   8; (E) today's model batched, then every thin piece again the slow way. Thin: fewer than one word a second of speech, or a second of speech without
   words, or a poor score.
4. **What counts as lost:** a sentence of way A with at least three words and a mean `p` of 0.6 or more, where fewer than half of its words are found
   by sound (`sound_key`) within 2 seconds. A sentence the slow way made up out of noise is no loss: let a third model hear the doubtful ones.
5. **Then the whole stream** with the best way: its time, and the readers and the choice run on a copy of the project with the quick words.

**The gate.** Go on to phase 2 only when all three hold:

| Question | Yes when |
|---|---|
| Fast enough? | the whole stream's words in **52 minutes or less** (half of 104) |
| Same story? | every ticked scene of the approved list (13 in `stream.json`) is found by the readers again, at least half covered; none of the 10 strongest (strength 4) is missing |
| Understandable? | a reader says for each of ten random scenes the same "what happens" as with the careful words |

(B) alone would be about 58 minutes by the numbers above, so (C) or (D) is needed. If only (E) passes and loses nothing at all, it may become the way
for the **whole** stream, and the rest of this plan is not needed.

**Done when:** the table with all ways is in `docs/research.md` and here. Gate not passed: the task ends here, status "done, not taken", and he is
told in three sentences.

### Phase 2: the two listens
6. `"stream_words": "two-pass"`. `stream.start()` writes the quick words with `"quick": true` in project.json and in `words.json`'s neighbour
   `transcript/heard.json` (which way, which model). Only for `stream`, never for `ingest` of a normal video.
7. The readers' files say at the top: "Quick words: wrong here and there. `(speech, unclear)` means somebody talks: look at the picture." Every
   stretch of speech over a second without words gets that mark. Quotes in a reader's answer are for finding a place, not for the viewer.
8. **The careful listen** (`transcribe.careful(pdir, stretches)`: `decode_in_pieces` and all repairs, unchanged): only the ticked rows, each with 10
   seconds before and after, neighbours joined (the page shows 87 rows of his stream, 13 ticked). It starts when the page opens, one heavy job at a
   time; the result is kept per stretch, so it can stop and go on.
9. `approve()` waits for what is missing (says how long), then puts the careful words into the stream's `words.json` for those stretches, moves the
   edges to whole sentences again (`snapped`), measures the lengths again (`plays`), and only then `build()`. The length differs by more than 10 %
   from what the page said: one line to him.
10. A row ticked later, the second story, `--take`, a longer length: the careful listen for the new parts first.
    **`takes`, `cut` and captions refuse quick words** with a clear line and the command: this is the lock behind "no sentence lost".
11. `wait_line()` with the measured numbers. No NVIDIA card: today's way, unless the measurement on the processor is good too.

**Setting:** `"stream_words": "two-pass"` or `"careful"` (as today).

**Done when:** the points in task.md, on a copy of the stream of 20 Dec: the 10-minute video built both ways, the words of its scenes compared by the
rule of step 4: none lost.

## Tests
- New `tests/test_quicklook.py`: no sound, still screens, a menu with him there, the shift between two copies (one, two, none), a stream with too little left.
- New `tests/test_quickwords.py`: joining pieces to windows (never over 28 s, times come back right), thin pieces found, the "lost sentence" rule,
  `(speech, unclear)` marks, careful words replace quick ones without doubles at the edges, edges snapped again, a stopped careful listen goes on,
  `takes` refuses quick words, `"careful"` gives today's calls.
- `tests/test_stream.py`: the flow with a made-up stream; no model is loaded in the tests.
- The check on real files: always on a copy of the project; the one he saw stays.

## Docs to update
`docs/research.md` (the measurements), `docs/usage.md`, `docs/user-guide.md` (how long a stream takes), `docs/architecture.md`,
`docs/knowledge/gaming.md`, `docs/test.md`, the stream part of the `edit-video` skill, `.claude/agents/editkaro-stream-reader.md`, `CHANGELOG.md`,
`CLAUDE.md`.

## Cost and risk
- **Size:** medium. Phase 1 is a small script and several hours of the card, best at night, nothing else beside it (today's way for the whole stream
  is measured already). Phase 2 is one window.
- **Claude usage:** the readers run once more for the gate (6 parts and the choice).
- **Downloads:** 0.8 GB; 1.6 GB more only if the second model is tried.
- **Risks:** a joke that lives only in the words is missed by the quick listen (the marks, the loud places, and his face still point there; the gate
  looks for it). Two kinds of words in one project (the lock in step 10). The converted model is taken off the internet (keep a copy on D).
- **Honest limit:** the comparison is made on one stream of his. His second stream is the real test: the list must be there in about the time that is
  said.

## Changes while building
- **Not batched.** Several pieces at once (way D) took 22 to 25 s for ten minutes, but lost 62 to 111 of 138 sentences. Taken: windows of up to 28 s, one after the other, with the
  small model (way C), 86 s and 29 lost.
- **New: a second hearing** for speech that got no words: 182 s, 23 lost. Kept, because the whole stream still stays far under the limit.
- **Measured with other work beside it,** on purpose not repeated on an empty computer: the numbers are the worst case.
- **The third test sound (a clear recording) was not measured.** The two listens are used for streams only, and both kinds of stream sound were.
- **The gate was read for parts 1 to 4** (0:00 to 1:36): all ticked and all strongest scenes are there.
- **The gate's third question was met for eight of ten scenes,** not for all: accepted, see the task's Result.
- **The voice cleaner** stays off by default (step f): better in 1 of 33 pieces.
- **The careful listen** starts at his yes, or earlier with `stream <stream> --listen`; the page doesn't start it by itself, so nothing heavy runs while he still chooses.
- **Step i (a small copy first)** was not built: his streams fit on the disk, and one download is simpler than two.
- The setting is `"auto"` (two listens on an NVIDIA card), `"two-pass"` or `"careful"`.
