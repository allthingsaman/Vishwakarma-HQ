# Spec TA-003: The rough film

- **Written:** 29 Dec 2026
- **Research last checked:** 26 Dec 2026 (TA-001)
- **Code:** TulikaAI, built on `develop`, after TA-002

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Look for how jointed shadow figures and paper cut-outs are drawn and moved by code today (free tools and their licences). Look at the real art first, on
   museums' and cultural bodies' pages: India's leather shadow figures are often coloured and let the light through, they are not only black shapes.
2. Read what TA-002 came out as: its files may differ from its spec.
3. Put today's date above.

## What we know
### Research (TA-001, in the TulikaAI repo)
- Studios and people who finish films made with AI see the whole film as cheap pictures first (`docs/knowledge/filmmaking.md`, `docs/knowledge/ai-filmmaking.md`).
- `data/filmmaking-playbook.md` has the shot form: 8 fields with fixed choices, and when to use each.
- `phase0/3d-test`: a 3D shot of 10 seconds in 31 seconds on the owner's NVIDIA card (10 minutes on the built-in chip), with one environment variable. Good mood and light, plain houses.
- `phase0/engine-test`: a flat film of 60 seconds in about 60 seconds, Hindi letters right.
- **Not tried by anyone here:** shadow figures and paper cut-outs. That is why the samples come first.
- **What the trial lacked** (the owner, 29 Dec 2026): life. An empty street and plain boxes. `phase0/3d-test/README.md` says the same.
- **The card's switch** is one setting that is in no manual (`phase0/3d-test/render.mjs`); an update of the driver could end it. The trial's engine and hidden
  browser were EditKaro's copy. With five browsers at once the card came within 0.3 GB of full.
- **The voice tool** (`D:\EditKaro\tools\voice`, the owner's computer only) also needs the card: never at the same time as a render.
- `docs/knowledge/code-3d.md`: a 3D scene can also write a depth and an outline video of the same shot, which is what a later "blueprint" test needs.

## The plan
### Phase 1: the look and the cast
0. **Its own engine:** Tulika stands alone, so it gets its own copy of the drawing engine and its hidden browser in its own cache folder (never EditKaro's).
   The size is measured and told, and the owner says yes, before the download. The NVIDIA card where there is one, with at most 2 browsers at once; if the
   switch stops working, the built-in chip with a plain sentence and the longer time, never a silent crawl.
1. `need(film, 'story')` first, as every command.
2. `styles/`: three small kits (shadow, paper, 3D), each with one figure of jointed parts, one place, one light. A figure is data: parts, joints, poses. The same file draws it in every shot, so it can't change.
   In the 3D kit people are simple figures told by their outline, posture and distance (from behind, far, against the light): no face acts (playbook rule 75a).
3. A sample of 4 to 6 seconds in each style, all three of **the same moment of the approved story**, chosen because something happens in it. One page with the
   three beside each other. Weak ones are said plainly.
   - **Life, checked before he sees it:** a figure that does something; at least three things that move by themselves (smoke, a flame, cloth, leaves, a bird, a
     door); a place with details of its own (doors, windows with bars, a step, pots, wires, a sign drawn by code); no bare box.
   - **The place fits the story:** an Indian story gets an Indian place, from reference pictures looked up in Step 0, not a street from nowhere.
4. `cast.json`, `places.json`: each once, with its picture. The colours for the whole film. `--approve look`.

### Phase 2: the shots and the rough film
5. `shots.json`: one filled shot form for every beat, with the reason in a few words and the number of the playbook's rule, the tool, the price.
   The camera's path, the places of things and the timing are numbers in it, so the same shot can later write a depth and an outline video with no new work. Code checks: only allowed choices, no two joins that jump, every spoken line has a shot.
6. The rough voice: the owner's voice tool, on his computer, fed with each line's `say` form, one sentence at a time; a line that comes out wrong is made again
   (a speech-to-text check where EditKaro is installed, else by ear). It is for the rough film only. Without the tool, a silent film with the words written below.
7. One still for every shot from the chosen kit, simple but in the right size and place; a slow move where the camera moves; put together as `rough.mp4`, small.
8. The page: the rough film, below it every shot with its number, picture, words, reason and price. He answers in the chat by number. Only the named shots are made again.
9. `--approve rough`, with the price in it. A changed story line shuts the later doors again.

## Tests
- With a made-up story: the three doors in their order; a sample that fails the life check; the card's switch missing; a shot with a choice that isn't on the list; a line without a shot; a figure's parts the same in two shots; one shot made again leaves the others' files untouched.
- On the owner's first story.

## Docs to update
README, CHANGELOG.md, `docs/usage.md`, the playbook where a rule marked as an estimate was tried, the state in this repo's `TulikaAI/README.md`.

## Cost and risk
- Two windows, no money, one download with his yes. Drawing is short on the NVIDIA card (est.).
- The largest risk: a figure drawn by code looks poor. It shows in phase 1, after one sample and before the film. Then another look is chosen, or the owner's drawn or generated picture is cut into parts.

## Changes while building
