# Tulika AI

**Videos made from nothing.** Give it a topic, a brand's website, a comic, or a story with a design, and it makes the
video: researched, written, voiced, drawn and put together. *Tulika* is Hindi for an artist's brush.

- **State:** the research is done (TA-001, 26 Dec 2026). The first three build tasks are written and **wait for the owner's yes**; nothing is built yet; the
  work happens mainly on the owner's Windows computer.
  Only the AI scenes need more than that: a graphics card rented for a few hours per video, from Phase 3.
- **The vision, in the owner's words (26 Dec 2026):** an AI filmmaker. "I will give it the idea about my filmmaking, and
  it will just make my idea and make the video out of it." It learned first (TA-001), and one rule is
  fixed: the story is written first, the owner approves it, and only then is any picture made.
- **Code:** [github.com/allthingsaman/TulikaAI](https://github.com/allthingsaman/TulikaAI): the plan, and Phase 0's
  tests with their results and two short test films.
- **The plan there is a cleaned copy.** The full one, with its research notes, stays with the owner, because it names
  tools and people we don't name in public. This page is the short version.

## The idea on one page

**One app, four ways in, one shared path.** Whatever goes in, the video passes through the same nine stages
(brief, research, script, look, shot plan, voice, pictures, putting it together, the check). Only the first two
stages differ for each way in:
- a topic → a documentary of 10 to 60 minutes;
- a brand's website → an ad, in four shapes and three lengths;
- a comic or manga chapter → an animated video in the comic's own style;
- a story with a design → a video in a chosen look, with characters that always look the same.

**Like a small film studio:**
- **Claude** is the director, researcher, writer and art director. It decides, and writes its decisions as plain files.
- **The app's code** is the crew: it fetches, draws, renders, times, checks and keeps track of costs.
- **The laptop** is the studio: voices, animation drawn in code, putting it all together.
- **A rented graphics card** makes the AI pictures and the few AI video shots, a few hours per video, then switches off.
- **The creator** is the producer and the voice: four approvals per video, and the narration.
- **The family finishes the job:** EditKaro is the finishing room, ClipKaro makes the teaser and the shorts, PostKaro
  posts.

**Every shot gets the cheapest tool that makes it look professional:** code for words, maps and charts; real
pictures for real things; AI pictures moved by code for scenes nobody photographed; AI video only for the key
moments.

## The phases

| Phase | What it can make at the end | Rented card? |
|---|---|---|
| 0. Tests | Nothing yet: real timings and costs replace the estimates | One short session |
| 1. The core + a 10-minute documentary | A documentary from a topic: research, script, maps, real pictures, the creator's voice | No |
| 2. Brand ads | An ad from a website | No |
| 3. The rented card | AI scenes and key AI video shots in any video | Yes |
| 4. Long documentaries | 30-60 minute documentaries, and series | Yes |
| 5. Stories with a design | A story in a chosen look, with characters that always look the same | Yes |
| 6. Comics and manga | A comic chapter turned into an animated video in its own style | Yes |
| 7. Finishing | One command per way in, Windows, simple docs, a test list, then version 1.0 | — |

Phase 0 started on 27 Nov 2026 and paused when the resources ran short. As the work goes on, each phase becomes a
task here (TA-001 onwards), split into one window per piece.

## Tasks

| ID | Task | Kind | Status |
|---|---|---|---|
| TA-001 | [Learn first: research AI filmmaking before anything is built](tasks/done/001-research-ai-filmmaking/task.md) | research | done (26 Dec 2026) |
| TA-002 | [The story desk: you give an idea, Tulika writes the story, you say yes](tasks/pending/002-story-desk/task.md) | feature | waiting for yes (written 29 Dec 2026) |
| TA-003 | [The rough film: you see the whole film as a sketch before it is made](tasks/pending/003-rough-film/task.md) | feature | waiting for yes (after TA-002) |
| TA-004 | [The first film: 60 to 90 seconds, finished](tasks/pending/004-first-film/task.md) | feature | waiting for yes (after TA-003) |

Built one after the other, each in a fresh window opened in the `TulikaAI` folder, on `develop`. The three cost no money. The phases above are the older plan: stories come first now, and documentaries, ads and comics follow.

## Shared tasks

| ID | Task | Projects | Status |
|---|---|---|---|
| SH-001 | [The Vishwakarma website](../shared/tasks/pending/001-vishwakarma-website/task.md) | all six | online since 26 Dec 2026: [its page on the website](https://allthingsaman.github.io/vishwakarma/tulika-ai.html) |
