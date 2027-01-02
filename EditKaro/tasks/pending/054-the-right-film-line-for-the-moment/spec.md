# Spec EK-054: the right film line for the moment: a shelf for every kind of moment

- **Written:** 1 Jan 2027, new after the trial of the same day
- **Research last checked:** 1 Jan 2027
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Start here: phase 2 (a fresh window)
Phase 1 is done and its video is accepted (2 Jan 2027). What is left:
1. Read [NEXT.md](../../../../NEXT.md), "Rules for every window", then the task's "Result" and "For phase 2, found on the way". Work in your own copy of the code (`ek-054-2`). You may use the graphics card.
2. Build steps 9 and 10 of the plan, in this order, a commit after each:
   - **No doubles:** before a line is fetched, its words are compared with the words of every clip on the shelves (45 doubles were put aside by hand in phase 1).
   - **The look at a clip** also says what its picture shows (an ear, a wall, somebody's back) and whether an end card or a site's sign lies over it; code then shortens it or looks for a better copy.
   - **The weekly care** in `funfresh.py`: the shelves with the fewest usable lines first, a clear copy for a poor one, lines used too often step back. Nothing of it runs while a video is edited.
   - **"None" as an answer:** the choosers said it once in 36 scenes. Try one change of their text on the scenes of the accepted video, and keep it only when it takes away weak lines and no good one.
   - **Learning from other videos:** three public gaming videos in Hindi, watched by link with the owner's free keys. He gets one page: which line stands at which kind of moment. Built on only after his look.
3. Downloads: short clips through EditKaro's own fetching are approved (under 300 MB for the trial). Stop when drive D has less than 40 GB free.
4. What he likes and his limits: `private/notes.md` in this folder (on this laptop only). Never tell them to a helper that judges.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Searched on 1 Jan 2027 (two searches; the papers were not read whole: read them in step 0).
- **A clip is matched by the situation it is used for, not by how it looks**
  ([ICWSM 2026](https://ojs.aaai.org/index.php/ICWSM/article/download/42785/50345/46886), [arXiv 2507.00891](https://arxiv.org/html/2507.00891v1)); the second one also lets "nothing fits" be an answer. **For us:** the kind of moment is
  the step between scene and clip, and "none" is an answer.
- **A list of templates with their meaning beside the question beats the model alone** ([NAACL 2025](https://arxiv.org/html/2311.06649v2)). **For us:** the shelf with a note on each line.
- **Only about half of all memes are templates** ([arXiv 2508.03562](https://arxiv.org/html/2508.03562v1)). **For us:** written jokes stay beside the film lines; the joke judge decides between them.
- **Unknown:** nothing found on Hindi film lines matched to moments of gaming videos. The measure is the owner.

### The trial (1 Jan 2027; numbers in the task, scenes and lines in `private/notes.md`)
| What | Result |
|---|---|
| Lines tried / heard in a clip / left after a look | 63 / 54 / 38 |
| Scenes with at least one clip he would use | 8 of 10 |
| Ticked by source (of those answered, his own two left out) | meme pages 7 of 13, the model's ideas 4 of 20 |
| First choice is one of his, from a shelf (two blind helpers; chance 3.6) | 6 and 7 of 8 |
| First or second choice is one of his, from a shelf | 8 and 8 of 8 |
| The same from one list of 38 clips: first choice / first or second | 4 and 3 / 5 and 4 of 8 |
| "None" where he wanted none | 0 of 2, all four helpers |

Read with care: ten scenes, one video, one person. The one-list helpers could choose clips he was never asked about for that scene, so their lower number is partly the test's. One of the eight scenes had only ticked
clips on its shelf: no helper could miss it.

### The code today
- `editkaro/fun.py:1385` and `:1440`: the editor's input lists THE SHELF (one list of everything); `fun.py:267` `find()` searches the same rows.
- `editkaro/funstart.py` finds a named thing by the words said in it (`rank`, `check`, `heard_in`, `piece`); `editkaro/funfill.py` searches, fetches, hears and puts it away (`videos`, `fetch`, `hear`, `put`).
- `editkaro/funfetch.py` `sheets` / `read_answers`: picture sheets of new clips for a look. `editkaro/funfresh.py` `due`, `fresh`, `beside`, `fade`: the weekly look, in the background.
- `editkaro/funlib.py`: table `fun_things` (rows with `feeling`, `moments`, `words`, `what`), `fun_uses` (which video used what), `lately`, `in_order`. Nothing says kind of moment, or what he said about a clip for a scene.
- `editkaro/funtone.py` `adult()`: a video is adult or not. `editkaro/funjokes.py`: the joke judge. `editkaro/watchpage.py`: pages he answers on, notes sent back.

### The evidence
- `D:\EditKaro\night-work\ek-054-trial\`: `lines.py` (kinds and lines), `found.json`, `out.json` (thrown out, by eye), `clips\`, `answers.json` (his ticks), `blind_make.py`, `blind-result.json`.
- `D:\EditKaro\output\stream-gta6-ep2-10-15min-video3-2\`: the video he reviewed.

## The plan
One commit per step.

**Phase 1**
1. `data/fun_kinds.json`: about 30 kinds: id, name, what happens, whose feeling it is, a made-up example, "18+" yes or no. `funshelves.py` (new): `fun_things` gets `kinds`, `about` (who the line talks about: the ones who look, the
   one looked at, the player ...) and `says` (the line's meaning in one sentence). A new table `fun_said`: clip, kind, scene in words, project, his answer (`first`, `yes`, `not here`, `never`), day. The trial's 38 clips and his
   answers go in first; his "No" goes in as `not here`.
2. Filling: `fun --shelf --fill [kind]`. Candidates come from the pages in `fun/sources.json` (titles that carry the line), the library's own clips (each is given its kinds once, by one helper reading the words), then the model's own
   ideas, last. Then the trial's way: search by the line's words, heard, cut to them, and **a look at the picture sheet** (wrong clip, remake, a child, text burnt in) before a row is usable. Started in the background with the first
   video made to entertain, steady pace, like `funfill.beside`.
3. Choosing: `fun <project> --shelves` writes one input with, per moment: pictures of the game **and of the webcam faces**, what was said, the kinds that may fit (up to two), their shelves in mixed order. Each line with `says` and
   `about`. The helper `editkaro-line-chooser` answers per moment: kind, whom the joke should be about, first, second, or none, and why. Two fresh ones, different order.
   - Both the same first choice: taken. Different, or one says none: the moment is **open**.
   - **None has to be earned back:** each chosen line is asked about once more, alone: "does this line say what is seen here, or is it only near it?" Near it = none.
   - The chosen line goes to the joke judge beside the written jokes of that moment; one of them stands there.
4. Asking him: open moments go on one page (the watch page's program: the scene as a short clip, two to four lines to play, "This one", "Not here", "Never", a box for his own line, one Send). On autopilot it comes with the finished
   video and never before it; otherwise with the storyboard. Nothing waits. `"ask_film_lines"`.
5. Learning: his `first` and `yes` for a kind come first on that shelf, with the scene they were for; `not here` stays on the shelf and is shown to the chooser with its scene; `never` leaves. No rule is written from it without his yes.
6. His own line: `fun <project> --pick "<time>" "<film>, <line>"`, from the page, the notes or the chat: fetched by its words, heard, looked at, placed, put on its shelf as his.
7. `"adult_humour": "18+"`: flirty moments look at the 18+ kinds first; `polish --check` names flirty moments without an adult joke. No number as a rule. The three limits are checked as today.
8. The proof: that stream's video as 18+ in a new project, about 8 to 10 minutes: the cut keeps the build-up before a punchline and his reactions after it (the strangers' "I waited" alone is no reason to cut). Watch page, both marks.
   Measured: of the film lines in it, how many he would keep.

**Phase 2 (after his look)**
9. Weekly, in `funfresh`: the shelves with the fewest usable lines first; a clip under 480 lines or with a watermark is searched again and replaced when the same words are heard in a clearer copy (the old one stays, marked); `fade` by shelf.
10. Three public gaming videos in Hindi are watched by Gemini with his own free keys: which film line stands at which moment, as kind and words. His look at the list. Good = part of the weekly look; not = left out, and written here.

## Tests
- `tests/test_funshelves.py`, made-up (Hanuman at the gate, a line nobody ever said): a clip is usable only after ear and look; `not here` keeps it on the shelf, `never` takes it off; a pick of his comes first for its kind; two choosers
  apart make an open moment; "only near it" becomes none; no answer = the first choice stays.
- `tests/test_fun.py`: `"film_shelves": false` gives today's input letter by letter. `tests/test_funtone.py`: `"18+"` beside `true`.
- On real files: **the trial again with the built chooser.** It must be at least as good as the trial's helpers on these ten scenes, and now find the two "none" and the joke about the ones who stare. (Its answers are known, so this only
  shows nothing got worse; the proof is step 8.)

## Docs to update
`docs/knowledge/gaming.md` ("The fun"), the polish skill (2b), `docs/usage.md` (`fun --shelf`, `--shelves`, `--pick`, the three settings), `CHANGELOG.md`, one line in `CLAUDE.md` (not explained there), the new helper's file.

## Cost and risk
- **Claude usage:** the trial's choosers took about 35 thousand tokens each, from text alone. With pictures, guess 100 to 150 thousand for a video. Filling the shelves once: not measured; most of it is code on the graphics card, the looks are
  picture sheets.
- **Downloads:** the trial's clips were 13 MB for 54. 300 lines: under 1 GB with the raw copies.
- **Risk: shelves of famous but worn-out lines.** `lately` and `fade` hold back what was used; his "never" takes off the rest.
- **Risk: "none" stays hard.** Then open moments go to him more often, and the written joke stands there meanwhile.
- **Risk: he is asked too much.** Only open moments, one page for a video, never twice for the same scene.
- **Stop rule:** when he would keep fewer than half of the film lines in the proof video, phase 2 is not built and we talk first.

## Changes while building
- **1 Jan 2027, at his approval:** the chooser answers per *beat*, not per moment: `at` (the second), `about` (the ones who look, the one looked at ...), `on_screen` (the webcam faces large, or the game), and a scene may carry two
  beats with two lines when their `about` differs. A line's own `about` on the shelf must agree with the beat's.
- **The line and the faces on one picture** (his words at the approval: "with 3 of our faces"): a line about the ones who play can stand beside their webcam faces, large, on the side the one in the clip looks or points to (polish.json `"with_faces"`).
  Not in the plan; built because the line he liked most only works when one sees whom it is about.
- **A line may last 0.8 seconds.** His first choice for "hopes crushed" (1.7 seconds) was thrown out as too short before anybody listened to its words: a clip with words is measured by its words now, not by the length that was guessed.
- **Film lines are not shown to the judge of the written jokes.** Two choosers decide them; a scene that has a line gets no written joke about the same thing.
- **Most new lines come from the titles of pages that only publish such lines,** not from ideas that were thought up first (the trial's finding 4, now the way the shelves are filled).
- **On autopilot the question stands on the watch page,** otherwise in the chat with the storyboard: one place, never two.
- **The ten scenes of the trial were not run again on their own.** They stand among the scenes of the proof video, so the two choosers met them there; how that compares with his answers stands in the task's "Result".
