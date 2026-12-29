# Spec TA-004: The first film

- **Written:** 29 Dec 2026
- **Research last checked:** 26 Dec 2026 (TA-001)
- **Code:** TulikaAI, built on `develop`, after TA-003

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Read what TA-002 and TA-003 came out as, and what the owner said about the samples and the rough film.
2. Check the free music library's terms and the label rules for AI content again (`data/earning-rules.md` names the pages).
3. Put today's date above, and make the plan below exact: it is written before the first figure exists.

## What we know
### Research (TA-001, in the TulikaAI repo)
- The playbook's parts on light, pace, sound, narration and "animation on a small budget"; the checklist before a film is shown.
- `data/earning-rules.md`: a clearly animated film needs no AI label on YouTube; AI music is on its list of things to label, so the music comes from a free library.
- `phase0/3d-test`: scene, picture and sound read one data file, so a sound always lands on its frame.

## The plan
1. `need(film, 'rough')` first.
2. **The voice:** a page to read from, with the feeling at each line. The recording's best takes are found and cut (EditKaro's clean cut can do it as a separate program; no code is shared). The shots' lengths follow the voice.
3. **The pictures:** each shot from the chosen kit at full size, 1920x1080, on the NVIDIA card where there is one, one shot a file. An unchanged shot is never drawn again.
4. **The sound:** the room, effects at their frames, music with its credit line, ducked under the voice; loudness as YouTube plays it (-14 LUFS).
5. **Putting it together:** `timeline.json`, a small preview, the finished film, and a file DaVinci Resolve opens, with a track for each kind.
6. **The check:** by code (length, loudness, a black or frozen picture, a line without a picture), then a fresh viewer who doesn't know the story and says at which second they would leave. At most two rounds.
7. `--approve film`, the texts for the post, the credits, and `made.json`: what was made how, for the label.
8. **The measure:** hours of the computer, tokens, rounds, weak places. They go into `docs/research.md` and decide what comes next.

## Tests
- With a made-up film of three shots: the lengths follow another recording; an unchanged shot keeps its file; the timeline has no hole; every sound is inside the film; the credits name every piece of music.
- The owner's film opens in DaVinci Resolve (he looks at that himself).

## Docs to update
README (with the film), CHANGELOG.md, `docs/usage.md`, `docs/research.md`, the state in this repo's `TulikaAI/README.md`.

## Cost and risk
- One or two windows, no money. Nobody knows yet how long one film takes: this one shows it.
- The risk is a film that looks like a test. Then it stays a test: the weak shots are named, and the look is changed before a second film.

## Changes while building
