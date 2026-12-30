# Spec EK-050: Moving graphics drawn on the graphics card

- **Written:** 29 Dec 2026
- **Research last checked:** 26 Dec 2026 (TA-001, part 4)
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Look at the engine's newest version and its own setting for the graphics card. Put today's date above.

## What we know
### Research
Measured in the TulikaAI repo, `phase0/3d-test/README.md` (26 Dec 2026, a laptop with an NVIDIA RTX 3050 and a built-in AMD chip): the engine picks the built-in chip by itself. With its own option for the card and one variable for the
browser, passed on by the engine, it takes the NVIDIA card. A 3D shot of 10 seconds: 31 seconds instead of 10 minutes. A flat film of 60 seconds took about 60 seconds without the card.

### The code today
`editkaro/graphics.py`: the engine is started with `render --format png-sequence` and no word about the card (line 303); its environment is made at line 158. The engine's version there is the one Tulika measured with.

## The plan
1. **Measure first:** ten graphics of different kinds from a finished project, on a copy: the time, the memory, and the pictures compared one by one, transparent edges and Hindi letters too. Twice each way.
2. Only when it is clearly faster (at least a quarter) and looks the same: the option and the variable, through `card.py` and the table in `chips.py`. The step tries itself once, as the others do (`trials.py`); when it fails, the way of today.
3. Another make of card: only the engine's own option, tried once. No promise.
4. `gpu` lists it, `timing` writes "card" or "processor".

## Tests
A made-up answer of the trial: yes, no, an error; the switch off gives today's call letter by letter. No test starts the engine on the card.

## Docs to update
`docs/usage.md`, `docs/research.md`, CHANGELOG.md, CLAUDE.md (one sentence).

## Cost and risk
Half a window (est.). The risk: the card is busy with something else at the same time; `card.py` already asks for it.

## Changes while building
1. No trial on each computer and no setting `"graphics_gpu"`: the answer was no, so there is nothing to switch. The engine is called exactly as before, and a test holds it.
2. Maps are not drawn by this engine but by EditKaro's own code; a line of years took the map's place in the ten.
3. The engine's experimental fast capture was measured too: 18 % faster, left out.
4. The line in `gpu` has a table of its own (`card.DRAWN`), so that the list of the video jobs, which a test compares letter by letter, stays the same.
5. The engine's newest version was 0.10.82 on 30 Dec 2026; EditKaro stays on 0.10.41, the one it was tested with.
