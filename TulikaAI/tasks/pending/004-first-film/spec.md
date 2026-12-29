# Spec TA-004: The first film

- **Written:** 29 Dec 2026
- **Research last checked:** 26 Dec 2026 (TA-001)
- **Code:** TulikaAI, built on `develop`, after TA-003

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Read what TA-002 and TA-003 came out as, and what the owner said about the samples and the rough film.
2. Check the terms of YouTube's Audio Library and the label rules for AI content again (`data/earning-rules.md` names the pages).
3. Put today's date above, and make the plan below exact: it is written before the first figure exists.

## What we know
### Research (TA-001, in the TulikaAI repo)
- The playbook's parts on light, pace, sound, narration and "animation on a small budget"; the checklist before a film is shown.
- `data/earning-rules.md`: a clearly animated film needs no AI label on YouTube; AI music is on its list of things to label, so the music is not made by AI.
  YouTube's Audio Library is the safest source (check 10); it sits behind the owner's own login, so he downloads the piece. Another well-known free library
  admits Content ID claims on some tracks: not used. Sounds: CC0, or CC BY with credit, never "NonCommercial" (check 11).
- With his own recorded voice nothing is an AI voice: no declaration on YouTube or under India's rule (`docs/knowledge/earning-from-ai-videos.md`).
- Loudness: -14 LUFS is the playbook's rule 61, a common target; we found no official figure from YouTube.
- `phase0/3d-test`: scene, picture and sound read one data file, so a sound always lands on its frame.

## The plan
1. `need(film, 'rough')` first.
2. **The voice:** a page to read from, with the feeling at each line. The recording's best takes are found and cut (EditKaro's clean cut can do it as a separate program; no code is shared). The shots' lengths follow the voice.
3. **The pictures:** each shot from the chosen kit at full size, 1920x1080, on the NVIDIA card where there is one, one shot a file. An unchanged shot is never drawn again.
   Every shot passes the life check of TA-003 (something moves by itself, the place has details, no bare box).
4. **The sound:** the room and the effects at their frames: made by code first (as in `phase0/3d-test`), then files with a licence that allows earning, each in
   the sources list. Music: a short note for the owner (feeling, speed, length), he downloads one piece from YouTube's Audio Library into the film's folder; its
   credit line when the licence asks for one. Ducked under the voice; loudness near -14 LUFS, peaks under -1 dBTP (rule 61). No music at all is allowed too.
5. **Putting it together:** `timeline.json`, a small preview, the finished film, and a file DaVinci Resolve opens by File, Import, Timeline (`timeline.otio`, as
   EditKaro writes; an FCP 7 XML as the second way), with a track for each kind. No scripting of Resolve.
6. **The check:** by code (length, loudness, a black or frozen picture, a line without a picture), then a fresh viewer who doesn't know the story and says at which second they would leave. At most two rounds.
7. `--approve film`, the texts for the post, the credits, and `made.json`: what was made how, for the label. `earning.md`: the 27 checks, each answered by code
   where code can, the rest as a short list of questions for him. **Unsure about a label or a piece of music: the careful answer, and one line that tells him.**
   Nothing is uploaded.
7a. **Two questions at the end,** asked once: which channel (or none yet), and the blueprint test with its price, looked up again that day.
8. **The measure:** hours of the computer, tokens, rounds, weak places. They go into `docs/research.md` and decide what comes next.

## Tests
- With a made-up film of three shots: the lengths follow another recording; an unchanged shot keeps its file; the timeline has no hole; every sound is inside the film; the credits name every piece of music;
  a sound without a licence in the sources list stops the film's yes; an unsure label is answered the careful way and said.
- The owner's film opens in DaVinci Resolve (he looks at that himself).

## Docs to update
README (with the film), CHANGELOG.md, `docs/usage.md`, `docs/research.md`, the state in this repo's `TulikaAI/README.md`.

## Cost and risk
- One or two windows, no money. Nobody knows yet how long one film takes: this one shows it.
- The risk is a film that looks like a test. Then it stays a test: the weak shots are named, and the look is changed before a second film.

## Changes while building
