# Spec TA-001: Learn first: research AI filmmaking before anything is built

- **Written:** 2026-12-26
- **Research last checked:** 2026-12-26 (the whole task, done that evening)
- **Code:** `TulikaAI` (github.com/allthingsaman/TulikaAI), on `develop`. Only docs and small trial files.

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: a better way found while working wins, written under "Changes while building".
A change to *what* the task does needs the owner's yes first.

## Step 0: research again (always)
This task is research, so Step 0 is short: read these before searching, so nothing is done twice.
1. `TulikaAI/private/vision-26-dec-2026.md`: his vision in his own words, the reel he sent, Claude's first thoughts.
2. `TulikaAI/private/plan-tulika.md` and `plan-from-scratch.md` (27 Nov 2026): four rounds of older research with
   sources. Treat every fact there as "true a month ago": check the ones you rely on.
3. `TulikaAI/phase0/results/README.md`: what was measured on this laptop.
4. Put today's date in "Research last checked".

## What we know
### Research (first look, 26 Dec 2026)
- The animation engine Tulika tested (version 0.9.102) has moved to 0.10.75; EditKaro uses 0.10.41. The 60-second
  Hindi map film renders in about 60 s on Windows with either. The engine picked the processor: it measured only the
  laptop's built-in graphics, not the NVIDIA card. Worth a look in part 4.
- Open-source apps that make a video from a prompt inside a coding assistant exist now, with many "pipelines"
  (explainer, documentary montage, character animation). Names and links: the private vision file. Their licences
  differ; one is AGPL, so its code can't be copied into Tulika. Ideas are free to learn from.
- YouTube's rule on "inauthentic content" (July 2026) removes payment from a whole channel for mass-made, repetitive
  videos. Using AI is allowed. Source: https://support.google.com/youtube/answer/1311392
- Smaller Hindi voice models have appeared since November. Part 3 checks them against the two the old plan chose.

### The code today
No app code exists. `phase0/engine-test/shared/` shows the pattern worth keeping: a scene is data (a short JSON
list of moves) that a small kit turns into a film, so a new scene costs little Claude usage.

### The evidence
- The reel he sent, saved with its words and picture sheets: `D:\EditKaro\tools\tulika-research\reel\`.
- The first test film on Windows: `TulikaAI\output\first-test\persia-map-windows.mp4`.

## The plan
Five parts. One window can run them in order: **give each part to one helper (two for part 1 and part 3), keep only
its report**, write the report to its file, commit, then start the next part. A report is finished before the next
part begins, so a long run loses nothing.

Rules for every part:
- Every fact has its link and the date read. Mark your own guesses "(est.)". Say plainly what could not be found.
- Prefer the maker's own pages, papers and code over blogs that sell something. Say when a source is a seller.
- "Watch the videos": read a video's captions (fetch only the captions, never the video; save under
  `D:\EditKaro\tools\tulika-research\`) and say which parts were read. Two or three good ones per part are enough.
- Full reports with names go to `private/research/`. Public files never name other creators, channels or rival
  tools ("one tool", "another"). Tools Tulika may itself use (libraries, models, the 3D program) can be named.
  Keep every name that must stay private in `private/names-not-public.txt`, and search the public files for them
  before each commit.
- Install no program, sign up nowhere, pay nothing. A trial that needs any of that goes on the list for his yes.
  Small code libraries inside the trial's own folder are fine.
- One heavy job at a time. Read the graphics card's free memory before using it.

**Part 1. The tools that already do this** → `private/research/1-tools.md`
- Every serious tool that turns an idea into a video: open-source ones (also those that run inside a coding
  assistant), paid "AI film studio" products, story-to-animation and comic-to-video tools, agent systems that direct
  several video models.
- For each: what goes in, what comes out, the steps it shows the user, how it keeps a character the same, how long a
  video it manages, price, licence, what users praise and complain about (forums, reviews), one thing to learn.
- End with a table, the five ideas most worth taking, the gaps nobody fills (Hindi and Hinglish, a creator's own
  voice, facts with sources, a hand-over to a real editing program, running at no cost), and where Tulika can win.

**Part 2. Filmmaking** → `private/research/2-filmmaking.md`, `data/filmmaking-playbook.md`, `docs/knowledge/filmmaking.md`
- Story: the idea, the logline, structure, scenes and beats, character wants, dialogue.
- The script and how it becomes a shot list and a storyboard. Previsualisation ("previs") and animatics.
- Shots: sizes, angles, lenses, camera moves and what each makes the viewer feel; composition; the 180-degree rule,
  eyelines, continuity; blocking.
- Light and colour: mood, time of day, a colour script.
- Editing for story, pace and rhythm. Sound: dialogue, effects, music, silence.
- Animation's own rules (the twelve principles, limited animation, how anime saves drawings).
- How a director decides, step by step, so an AI can follow it. Genres: what changes for a documentary, a short
  story, an action scene, a comedy, an ad.
- The playbook: numbered rules, short, each with why and its source, in the style of EditKaro's
  `data/editing-playbook.md` (read that file for the form; copy no text).

**Part 3. How AI films are made today** → `private/research/3-ai-filmmaking.md`, `docs/knowledge/ai-filmmaking.md`
- The working recipes of people who finish films: idea → script → look → character sheets → storyboard → key
  pictures → picture-to-video → voices and lip sync → sound → edit. Where each recipe breaks.
- Keeping a character and a place the same across shots. Controlling the camera. Length limits per shot.
- Models in December 2026, open and paid: pictures, video, voices (Hindi and Hinglish first), lip sync, music, sound
  effects. For each: licence (may a paid channel use it?), memory needed, speed, price.
- What runs on a 4 GB card with 14 GB of memory, what runs on free cloud cards, what needs a rented card and what
  that costs per finished minute.
- A comic or manga turned into animation with a Hindi dub: the methods, and what viewers said about the results.
- **Earning from AI videos, done right** (his ask; a reel that sells a course claims it is possible and says no more):
  - YouTube's own pages, read in full and quoted with the date: who may join the Partner Program, the "inauthentic
    content" and "reused content" rules, the "altered or synthetic" label, advertiser-friendly rules, what a
    reviewer looks for. The same for Instagram and Facebook, shorter.
  - What channels with AI-made animated stories that do earn have in common, and what the removed ones did (news
    reports and the creators' own accounts, never a course seller's word alone). Hindi channels first.
  - The answer as `data/earning-rules.md`: a checklist Tulika runs on every video before it is posted (a real story
    by a person, his voice or a disclosed one, the label where it is due, no mass-made look-alikes, nothing reused
    without change, rights known for every picture, voice and track). Say plainly what stays uncertain: only a
    review by the platform decides.
- Likeness and voice rules in India.

**Part 4. 3D and animation made by code, and the "blueprint"** → `private/research/4-code-3d.md`,
`docs/knowledge/code-3d.md`, trials in `phase0/3d-test/`
- The libraries from the reel, each checked at its source: the 3D library for the browser and its helpers for
  physics, camera sequences on a timeline, light effects (bloom, depth of field), sound and music made in code,
  shaders; the maths-animation library; the bridge between Claude and the 3D program, and that program's own scripting.
  What each is good and bad at, licence, how alive the project is.
- What code-made 3D looks like at its best, and its limits (acting people, faces, hands, cloth).
- **The blueprint idea, tested on paper first:** a simple 3D scene sets the camera, the places and the timing of a
  shot; an AI video model then paints the final picture over it, following its depth or outlines. Who does this
  already, with which models, how well it holds a character, what it costs.
- Trials on this laptop (only with what is installed: Node.js, ffmpeg, the animation engine): one 10-second 3D shot
  made by code with a camera move, light effects and sound, rendered to a file; time, memory and the Claude usage it
  took, measured. Try the engine on the NVIDIA card. The 3D program is not installed: its trial goes on the list
  for his yes.

**Part 5. The plan** → `private/research/5-plan.md`, `private/research/READ-ME-FIRST.md`, `docs/research.md`
- What Tulika AI is, in one page: the steps from an idea to a film, what the creator approves, what each step uses.
  **Fixed by him: the story is written first, he reads it and approves it, and only then is any picture made.**
- Which tool makes which kind of shot (the old plan's "shot router", corrected by parts 3 and 4).
- Where it can honestly be better than what exists, and where it can't yet.
- **EditKaro and Tulika AI:** what they share (knowledge, the graphics engine, voices), how EditKaro asks Tulika for
  one made shot for its B-roll, how Tulika hands a finished film to EditKaro for DaVinci Resolve. Each still stands
  alone: files between them, no imports.
- The risks, said once and plainly: rights in other people's comics and films, likenesses, payment rules, cost,
  Claude usage. He decides (warn, never block).
- What stays from the plan of 27 Nov, what changes, and why.
- The first three build tasks it suggests (TA-002 to TA-004), each in five lines, the smallest first, and a first
  film to prove it: short, original, made at no cost.
- The questions only he can answer.

## Tests
- The checks in task.md's "Done when", run at the end and their output shown.
- A fresh helper that saw none of the work reads `READ-ME-FIRST.md` and report 5 and lists every claim without a
  source and every sentence a creator would not understand. Fix those.

## Docs to update
- TulikaAI: `README.md` (the state, and links to the new knowledge files), a new `CHANGELOG.md`.
- Here: the task's "Result", `git mv` to `done/`, Tulika's page and its task list.

## Cost and risk
- **Claude usage: large.** Five research parts with helpers. Run it when no edit is running.
- **Time:** several hours, unattended.
- **Risks:** reports that repeat sellers' claims (ask for sources and for users' complaints); too much text (the
  two-page file is the cure); names slipping into public files (the name list and the search).

## Changes while building
- It ran in a window opened in the EditKaro folder, not in TulikaAI. All files went to TulikaAI; nothing changed in EditKaro.
- The full reports can't be committed, because `private/` is ignored on purpose. After each part the public files were
  committed and the reports saved on the disk.
- Two more public files than planned: `docs/knowledge/what-exists.md` (part 1 without names) and
  `docs/knowledge/earning-from-ai-videos.md` (its own page, easier to find than inside the one on AI films).
- Part 4 also used two helpers: one for the research, one for the trial. The internet dropped once and both were restarted.
- The name list got a second file, `private/names-ok-in-public.txt`: news sites, studios and services Tulika may itself
  use, so the search shows only real slips.
- The November plan ruled one voice model out because its makers ask for 9.2 GB. A compressed copy already runs on the
  4 GB card, so that choice was turned around.
- This spec dated the renaming of YouTube's rule on "inauthentic content" to July 2026. It was renamed in July 2025; the
  page was rewritten in July 2026.
