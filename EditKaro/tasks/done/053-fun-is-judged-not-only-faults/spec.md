# Spec EK-053: a gaming video is judged by whether it is fun, and its jokes fit the video's own tone

- **Written:** 1 Jan 2027
- **Research last checked:** 1 Jan 2027
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer on judging humour with a language model, and on judges that are mild with their own text.
2. Check that the facts below still hold: the code as it is today, the helpers' instructions.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Searched on 1 Jan 2027 (two searches; the papers themselves were not read whole: read them in step 0).
- **A model as judge is mild, and one number hides it.** Judges are lenient as a rule, and they can agree with people on "which of two is better" while their marks out of ten lie far from people's marks.
  Corrections should aim at what people prefer, not at moving the number ([Bridging human and LLM judgments](https://arxiv.org/html/2508.12792v2)). Wide scales agree worst with people: 0 to 10 is the weakest,
  0 to 5 the best (the same search). **For us:** no helper gives the fun mark. Helpers give small answers (four words to choose from), code adds them up.
- **Humour is judged better by comparing than by marking.** Work on ranking jokes uses duels between two and adds them up, because one mark for "how funny" is unstable
  ([overview](https://www.alphaxiv.org/overview/2604.19786)). A judge's answer about humour also changes with how it is asked ([AACL 2026](https://aclanthology.org/2026.aacl-long.126.pdf)). **For us:** the joke judge
  already compares three ideas (EK-045); what is missing is the second question, "is even the winner funny?", asked by somebody else.
- **A judge likes its own kind of text.** Measured for several models; how much of it is real bias is argued about ([Do LLM evaluators prefer themselves?](https://arxiv.org/html/2504.03846v3),
  [a critique](https://arxiv.org/html/2601.22548v2)). Letting the judge reason before its verdict lowers it. **For us:** try one of the three strangers on another model than the writer's (a helper's `model:` line),
  measure against the owner's own verdicts, keep what agrees with him best. Nothing of his recordings goes to an outside service for this (his rule).
- **Unknown:** no study found that measures mildness on jokes in Hinglish, or on jokes drawn over a video. Our own measure is the owner's list of refused and praised jokes.

### The code today
- `editkaro/critic.py:135` `AREAS` and `:1171` `score()`: ten points per area, minus the cost of each open problem. No area and no problem kind is about "funny". `:1193` `settle()` ends the rounds on this mark alone.
- `editkaro/critic.py:1018` `viewers()`, `:1113` `looks()`: the stranger's answers are kept and counted (at most 2 looks, `modes.py:40` `viewer_looks`), but nothing reads its `score` or its `jokes` for a decision.
  `autopilot.py:85` only asks that one stranger looked.
- `.claude/agents/editkaro-viewer.md`: "A joke lands when the thing said or done just before it makes it funny" (fit, not laughter); "You can't hear it"; one number `score` at the end.
- `.claude/agents/editkaro-joke-judge.md`: picks the best of two to four ideas, all by one writer; `none` exists and was used for no joke of this video.
- `editkaro/fun.py:1409`: the editor's input says "What YOU add is no sexual picture or sound"; the polish skill (2b) and `docs/knowledge/gaming.md` ("Entertainment videos") repeat it. Nothing tells the editor to find the
  video's tone. `funfetch.py:41` (`OUT`: `sexual`), `funnow.py:42` (`NEVER`), `.claude/agents/editkaro-trend-scout.md:27` ("Leave out: sexual jokes") keep every such clip and trend out of the library, also the harmless
  cheeky ones; words with a double meaning are already allowed there (`double`).
- `editkaro/funjokes.py:522` `loved()`: the list of jokes he praised or refused exists (`fun --loved`); the writer reads it, no judge is measured against it.
- The game's voices: no step. `qa --listen` and `funquiet.py` know silence, not "the game talks and can't be heard".

### The evidence
- `D:\EditKaro\output\stream-gta6-ep2-10-15min-video3\critic\fixes.json` (9.8), `critic\viewer-1.json` and `viewer-2.json` (7.5 twice; nearly every joke `lands: true`), `polish\jokes\judged.json` (no `none`).
- `D:\EditKaro\output\stream-gta6-ep2-10-15min-video3\polish.json`: 9 memes, 21 written jokes (10 of them `"design": "phone"`); beside it `...-video2` (21 memes in 6.3 minutes) and `stream-lucia-10-15min-3` (19 and 44).
- `D:\EditKaro\night-work\videos\stream-gta6-ep2-v3\lift_game.py`: the lifting done by hand (the game's talk lies about 20 dB under theirs); `fixes.json` and `mend2.py` there: the three memes taken out.
- `D:\EditKaro\review-1-jan\REPORT-GTA6-ep2-video3.md`, point 11 of "What I decided for you".

## The plan
One commit per step. New settings follow `common.for_new` where they change a picture or a sound.

**Phase 1: the judges**
1. `funscore.py` (new): the fun mark from the strangers' answers. Per added thing `laughed` 1, `smiled` 0.6, `nothing` 0, `lost` (didn't get it) -0.3, averaged over the strangers; per minute the seconds they `waited`;
   `would_send` (yes/no) once each. The weights are a table at the top of the file. `critic --check` prints both marks ("clean edit 9.8, fun 7.1") and `settle()` takes the fun mark for a video where
   `fun.entertaining(pdir)`; `"fun_score": false` = as before.
2. The viewer helper, written again: three personas in one file (the input's first line names which: `cheeky`, `memes`, `story`), each asked of every added thing for one of the four words and a reason, and "what would I
   have wanted here instead?" in at most five words. No `score` any more. `modes.py`: `viewer_looks` counts rounds of three; basic 0, standard one stranger, advanced three.
3. `fun <project> --heard` (in `funquiet.py` or a new `gameheard.py`): for each stop and each meme, the line of the game inside the 4 seconds before it: its loudness against the room's talk at that time (the two are told
   apart as `lift_game.py` does) and whether their words overlap it. Under a mark = `HARD TO HEAR` in the strangers' and the judge's input, and a NOTE in `polish --check` with the three ways out (its words on screen,
   lift it, move the joke).
4. The list of his verdicts as the measure: `fun --loved --refused` entries for the five of 1 Jan (text and his words, on this computer only). `fun <project> --agree` (new): how many of his refused and praised jokes of
   that video the strangers met the same way. It is told in the report ("the strangers agreed with you on 4 of 5").
5. The model of one stranger: build the three on the writer's model first; then try the `cheeky` one on the two other models the plan offers, on this video and on one he liked; keep per persona the model whose
   answers agree with him most. Written into `docs/research.md` with the numbers.
6. The weights of step 1 are set once, so that the videos he liked come out clearly above this one; the numbers and the videos used go into `docs/research.md`. They are never tuned until a video passes.
7. The report and the watch page: the first lines name both marks; under 9.5 the three weakest places follow at once. `watchpage.py` shows "fun" where it shows the stranger's mark today.

**Phase 2: the writer**
8. `tone` (in `fun.py`, read by the editor before anything is written): from the reader's marks and the strangers-free picture pass, two or three words for what the video lives from, with the lines that show it
   (`polish/fun/tone.json`). One of the fixed words is `adult`. The editor's input starts with it.
9. The rule, rewritten in one place (`docs/knowledge/gaming.md`, then the skill and `fun.py`'s hint point at it): in a video whose tone is `adult`, and unless `"adult_humour": false`, EditKaro's own jokes, clips and
   sounds are cheeky, have a double meaning or are controversial: they are looked for like every other good joke (his words with his yes, 1 Jan 2027: "don't treat them different like they are some taboo thing to add").
   His three limits, in any video: nobody fully naked, nothing pornographic, nobody under 18 in such a way. What was out before for another reason stays out of what EditKaro adds by itself: a real person's death, a real child
   who is hurt, hate against a religion or a caste. The joke writer gives at least one idea of three in the video's tone. Such a place is named for him on top of the storyboard, never weakened.
10. The library: `funfetch.py` keeps `sexual` as a reason to leave a clip out only for explicit pictures; a cheeky clip gets the mark `adult` and is offered only to a video with that tone. The trend scout's line changes the
    same way. `lookfirst.py` names every such place on top of the storyboard, as for `double` today.
11. `funmend` (in `fun.py`): `polish --check` compares with the build before. A meme or joke that went out without another thing within 8 seconds of its place = a NOTE that asks for one, or for the reason. The count
    per minute is printed beside the owner's earlier videos of the kind (told, never a rule).
12. `gamevoice.py` (new, from `lift_game.py`): where nobody in the room speaks, the game's talk is lifted to their level; where they speak over a line that step 3 marked as needed, the line's words go on screen.
    `"game_voice": "lift"` for new videos, `"as recorded"` = off. `timing` measures it; one heavy job at a time.
13. The proof: the third video of that stream, its jokes and clips made again from step 8 on, in a copy of the project (the finished one stays until he chose). Both marks, the agreement with his five, and what changed.

## Tests
- `tests/test_funscore.py`: made-up answers of three strangers (a Ramayan skit): the sums, a joke two of them met with `nothing` is listed to go, `fun_score: false` gives today's numbers letter by letter.
- `tests/test_gameheard.py`: two made-up sounds (a quiet line under loud talk; a clear line): the first is `HARD TO HEAR`, the second is not.
- `tests/test_fun.py`: the tone `adult` opens the cheeky ideas and the `adult` clips; another tone does not; `adult_humour: false` closes them; an explicit clip is out in every case.
- `tests/test_funmend.py`: a meme taken out with nothing near it gives the NOTE; one that was replaced does not.
- The check on real files: steps 4 to 6 and 13, on copies.

## Docs to update
`docs/knowledge/gaming.md` ("The fun", "Entertainment videos"), the polish skill (2b), `docs/usage.md` (`fun --heard`, `--agree`, the three settings, the mode table), `CHANGELOG.md`, one line in `CLAUDE.md`
(not explained there: the helpers read that file), the three helpers' files.

## Cost and risk
- **Building:** two windows, about one night together (EK-052, of the same size, was one evening). The proof video: about 1.5 hours more.
- **Claude usage per video:** one stranger's look was about 130 thousand tokens; three strangers twice = about 0.8 million, a little under 1 % of his week, in advanced mode only.
- **Risk: the strangers stay mild.** Then step 4 shows it in numbers, and the way on is duels (this joke against one he praised), not a stricter sentence in the instructions.
- **Risk: a fun mark of 9.5 is rarely reached.** Then videos end with an honest "8.4, and here is why" instead of a false 9.8. That is wanted.
- **Risk: three personas are theatre when one model plays all.** Step 5 measures it; if no persona agrees with him better than the plain stranger, keep one and spend the tokens on duels.

## Changes while building
**The judges**
- *Why the one stranger liked everything was found:* it read the editor's reason behind every joke and the reader's marks beside the lines. The strangers' input has neither, and the critic's has no reason any more for such a video.
- *A judge who knows the verdict is no judge.* A helper started from a session reads that session's notes about you, and one line there said which videos you had liked. The strangers, the joke judge and the critic now start as a kind of helper that
  reads no notes.
- *Only what wants to make you laugh gets a word* (clips, written jokes, freezes, a funny title). Music, place titles, words and sounds are named only when they disturb.
- *The jokes are an average,* so many weak ones never add up to a good mark.
- *The scale was set by two finished videos* (this one, and one you had liked), once, before the new edit was made. With the first values the liked one got 3.6: the order was right, the scale of no use. What told the two apart was not how good the
  average joke is (0.28 and 0.31) but how often somebody laughs and how long one waits. So "how often" became a part of its own.
- *Two settings, not one:* `strangers` (how many at a time, in the mode table) and `fun_score` (on or off).
- *`fun <project> --watch`, `--said`, `--agree` are new:* strangers for a finished video, your verdict on a joke or a clip, and how often they met it as you did.
- *The joke judge has a second question:* does its own pick make it laugh? "Nothing" counts as none.
- *Not tried:* one of the three on another model. All three ran on the same one.

**The writer**
- *The tone stands in a file of its own* (`fun <project> --tone`) and `polish --check` counts the jokes made of it.
- *A cheeky set for the library* (72 clips, songs and sounds) came on top of the plan. Words alone let clips with children through, so each waits until its pictures were looked at once.

**The game's voices**
- *The game can't be taken out of the sound* (the streams are mono). It is lifted only where nobody in the room talks; a line under somebody's words goes on the picture as words.
- *How far:* to 5 dB under the room. In the video you had watched the line before the slap lay 11 dB under, and you said too low; so more than 9 is called hard to hear.
- *By itself wherever the sound is needed* (the saved video, the checks, DaVinci Resolve), so no step can be forgotten.
- *A microphone on a track of its own:* then the track the video plays is measured.
- **A well-known clip is not the better joke.** The plan said "a clip everybody knows mostly beats a written line". Measured on two versions of one video with six strangers: of 126 looks at clips 8 were a laugh and 75 nothing; of 66
  looks at written jokes 18 were a laugh and 19 nothing. The hints for the editor say now what a clip needs: something nobody has said yet, never in front of the game's own punchline.
