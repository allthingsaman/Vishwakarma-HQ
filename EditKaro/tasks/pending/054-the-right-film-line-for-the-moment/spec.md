# Spec EK-054: the right film line for the moment, also when it is not in the library yet

- **Written:** 1 Jan 2027
- **Research last checked:** 1 Jan 2027
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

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
- **A clip is found by what it means, not by how it looks.** Work on finding the right meme for a talk describes each one twice: what is in it, and the kind of situation it is used for; the match is made between the
  situation and that second description ([ICWSM 2026](https://ojs.aaai.org/index.php/ICWSM/article/download/42785/50345/46886), [arXiv 2507.00891](https://arxiv.org/html/2507.00891v1)). The second one also sets a bar
  that moves: when nothing fits well enough, nothing is taken. **For us:** every film line in the library gets "the moment it fits" in plain words, and "none fits" stays a full answer.
- **What a template means has to be written down by somebody who knows it.** A knowledge base of templates with their meaning, handed to the model with the question, beats the model alone
  ([NAACL 2025](https://arxiv.org/html/2311.06649v2)). **For us:** the book of phase 2, and the owner's own picks in it first.
- **Only about half of all memes are templates** ([arXiv 2508.03562](https://arxiv.org/html/2508.03562v1)). **For us:** the book never replaces the fresh question; both are asked.
- **Where the lines are listed:** pages that sort film lines by film and by character exist (their addresses: `private/notes.md`, later `fun/sources.json`). No ranked list of "the most quoted" was found; the films to
  begin with are in the private notes, and he adds his own.
- **Unknown:** nothing found on video clips of Hindi film lines matched to a moment of a gaming video. Our measure is his own verdict and the strangers.

### The code today
- `editkaro/fun.py:1385` and `:1440`: the editor's input lists THE SHELF (what is in the library) and nothing else; `fun.py:267` `find()` searches the same rows. A line that is not there can't be chosen.
- `editkaro/funstart.py`: already finds a named thing by the words said in it (`results`, `rank`), keeps it only when these words are heard (`heard_in`, `check`) and cuts the clip to them (`piece`). It is fed only from
  `data/fun_starter.json` (159 names) and the trend scout. `editkaro/funfill.py:304` `search`, `:320` `fetch`, `:421` `hear`, `:506` `put` do the work; `downloads.py` keeps the pace.
- `editkaro/funlib.py`: a row has `feeling`, `moments`, `words`, `what`, `tags`; nothing says whose pick it was or which moment of which video it stood at.
- `editkaro/funtone.py:56` `adult()`: a video's tone is adult or not; `"adult_humour"` is true or false. `funtone.check` counts the jokes made of the tone, with no aim.
- `editkaro/funscore.py` `said_by_him`: his verdict on a clip is kept (`fun <project> --said`); it teaches no library row.

### The evidence
- `D:\EditKaro\output\stream-gta6-ep2-10-15min-video3-2\`: the video he watched (`polish.json`: 11 clips, none of them a line he would have picked at his two moments; `critic/strangers.json`).
- The trial of 1 Jan 2027: `private/notes.md` (what was searched and what came back).

## The plan
One commit per step.

**Phase 1: the line first, then the clip**
1. `funlines.py` (new), `fun <project> --lines`: for every moment the editor may decorate (the reader's marks, `funseen`'s moments, the strangers' "wanted instead"), an input with two pictures, what is said in the room and
   in the game, and who is on screen. A new helper `editkaro-line-finder` (one for a video, fresh, never shown the library or his examples) writes `polish/lines/found.json`: per moment up to three
   `{film, who, words (as said, Roman Hindi), shows (what the line says about this picture), search: [two searches by its words]}`, or none. The helper's file says what to look for: the line says what is seen; the
   people on screen are the ones it talks about; never a line only because it is famous.
2. `fun <project> --lines --fetch`: each named line becomes a thing for `funstart.run` (words = the line, search = the helper's two plus "<first words> meme template"), fetched at the steady pace, heard, cut to its words,
   put into the library with `moments` = the kind of moment and `from_line: true`. Not heard in any result after `funstart.ROUNDS` = "not found", listed for him with the searches tried. A clip with a child in it or
   against his three limits is left out as today (`funfetch`).
3. The editor's input (`fun.py`) gets "LINES FOR THIS MOMENT" above the shelf: what was found, with its words. `funjokes` gives such a clip to the joke judge as one of the versions of a moment, beside the written
   ideas, so the best of them stands there and never two.
4. His pick: `fun <project> --pick "<time>" "<film>, <line>"` (the watch page's notes and the chat use it): fetch as in step 2, place it at that second, `by: "him"` on the library row with the kind of moment (asked of
   one helper call: "what kind of moment is this?"), and `--said liked` for the strangers' agreement. `fun.find` puts his picks first for a moment of the same kind.
5. `"adult_humour": "18+"` (project.json; "this video is 18+"): `funtone` asks for an adult idea at every moment marked flirty, the line finder is told the video is for adults, `polish --check` prints how many of
   these moments have one and names those without. No number as a rule. The three limits are checked as today (`lookfirst.py` names each place on top of the storyboard).
6. The proof: the video of EK-053 in a copy of its project. The line finder is started blind, its list is shown to him (a page with the moment's picture, the line, a play button), his ticks are kept with `--said`.
   Strangers watch the result (`fun <project> --watch`): laughs at film-line clips beside 8 of 126 before.

**Phase 2: the book**
7. `data/fun_lines.json`: the book's frame, as `fun_starter.json` is one: the kinds of moments (a closed list of about 30, in plain words) and, per line, film, who, words, the kinds it fits, searches. No file, no
   address. Written by one helper per group of films from the pages in `fun/sources.json` and checked against what is heard; begun with about 300 lines.
8. `funfill` fetches the book in the background with the first video made to entertain, as the cheeky set (`fun --fill --lines`, `--status`), slowly; `fun --book "<kind>"` lists it; `"fun_book": false` leaves it out.
9. A line he adds: `fun --book --add "<film>, <line>" --for "<kind>"`. A film he names: its lines are looked up and offered as a list for his ticks.
10. The video made again with phases 1 and 2, not cut shorter than its story needs (he found 5 minutes too quick: ask him for the length before the cut).

## Tests
- `tests/test_funlines.py`: a made-up moment (Hanuman stares at the mountain) and a made-up line: the input never contains a library row; a line whose words are not heard is "not found"; one that is heard is cut to its
  words and gets its kind of moment; two ideas for one moment give one clip.
- `tests/test_fun.py`: `--pick` places the clip at its second and marks the row as his; his pick comes first for the same kind of moment; `"film_lines": false` gives today's input letter by letter.
- `tests/test_funtone.py`: `"18+"` names the flirty moments without an adult idea; `true` is as today.
- The check on real files: steps 6 and 10, on a copy.

## Docs to update
`docs/knowledge/gaming.md` ("The fun"), the polish skill (2b), `docs/usage.md` (`fun --lines`, `--pick`, `--book`, the two settings), `CHANGELOG.md`, one line in `CLAUDE.md` (not explained there), the new helper's file.

## Cost and risk
- **Building:** two windows, about one evening each. The proof video: about 1.5 hours.
- **Claude usage per video:** one line finder, about 150 thousand tokens; the book once, about 1 million.
- **Downloads:** a clip is 10 to 20 seconds; 300 lines are under 1 GB. Only short clips through EditKaro's own fetching, at the steady pace.
- **Risk: the helper names lines that don't exist or that no Indian viewer would quote.** The ear check throws out what is not said anywhere; his ticks in step 6 measure the rest. If under half of the moments get a
  tick, the book (phase 2) comes first and the fresh question only adds to it.
- **Risk: too many clips.** A clip and a written joke compete for a moment at the joke judge; no moment gets both.
- **Risk: the strangers stay cold to film lines though he likes them.** Then his verdict wins (his rule: his words are stronger), and the strangers' taste is measured against his with `--agree`.

## Changes while building
