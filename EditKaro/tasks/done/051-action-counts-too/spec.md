# Spec EK-051: In a stream, good gameplay counts too, even when you are quiet

- **Written:** 29 Dec 2026
Research last checked: 29 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Ten minutes online: how highlights are found in game recordings without speech (sound, picture), anything small and new that runs on this computer.
2. Check that the facts below still hold.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### The evidence (29 Dec 2026, read only, the eight finished streams; the scripts are `night-work/night-2/loud.py` and `action.py` in EditKaro's folder on his Windows PC)
- Lucia, S44, 58:42 to 1:00:22: strength 3, "plays" 27.3 of 100 s, fourth on `spare`, not in `left_out`.
- **Movement does not find it.** `scan.npz` "change" is 12.6 there, the stream's median 10.5: the camera sits still in the ambulance. The sound model named no shots and no explosions in it.
- **Loudness finds it.** 99 % of its seconds are louder than three quarters of the stream (`looks.json` "loud").
- "Loud and quiet him" = a second above the stream's 75th percentile with no word in it. Scenes with at least 20 such seconds that make up 40 % of the scene: Lucia 10 of 104, GTA 5 episode 1 2 of 57, Wukong 3 of 47, Tsushima 2 of 82, the other
  four none. The first five in Lucia: the kayak under fire (237 s), the ambulance chase (78 s), the bush and the kayak (69 s), a gunfight in a dark office (63 s), the kayak call (58 s).
- So it is a pointer for a closer look, not a judgement: the dark office is loud and dull.

### The code today
- `editkaro/streamscan.py`: `marks()` writes "loud +7 dB" only for peaks above the two minutes around them, so a minute that is loud all the way gets one mark or none. `spans_kept()` / `plays()` hold his words, the game's lines, named sounds and his smiles.
- `editkaro/stream.py`: `sheet_times()` takes one picture every `PIC_S` = 12 s; the pictures exist every 4 s (`stream/pics`). `check_choice()` asks for a reason only for scenes of strength 5.
- `.claude/agents/editkaro-stream-reader.md`: `strength` is one number; `skip` tells it to take out "more shots, nobody talks".
- `editkaro/gamecut.py`: the tight cut already keeps a fight it sees (`held(..., tight=True)`), so the loss happens before, in the choice.

## The plan
A commit after every step.
1. `streamscan.marks()`: a mark "the game is loud and he is quiet for N s" for stretches of 12 s and more.
2. `stream.sheet_times()`: in those stretches a picture every 4 s. Measure what the sheets grow by; no more than about a sixth.
3. The reader's job: `"seen"` (1 to 5) beside `"strength"`, and `"show"`: the best seconds of the action, each with a few words. Strength = the better of the two. `skip` never inside `show`. The question and one made-up example of a dull loud scene are in the job text.
4. `plays()` counts `show`; the scene's line in the choice's input says what one sees ("SEEN 4: ...").
5. The choice: a scene with `seen` of 4 or 5 that stays out needs its line in `left_out`; when the story has room below the longest length he named, the best one that fits goes in first.
6. `gamecut`: seconds of `show` are held in the tight cut.
7. `"gaming_action": true`, false = the inputs and sums of today, letter by letter.

## Tests
- `tests/test_stream.py`: made-up Ramayan stream: a loud, silent chase gets the mark, the closer pictures and its playing time; a loud, dull one is marked but not forced in; the switch gives today's input.
- On copies of the eight streams' `stream/` folders: the parts with marked scenes are rated again by fresh readers (Lucia, GTA 5 episode 1, Wukong, Tsushima), and one table shows what changed.

## Docs to update
`docs/knowledge/gaming.md`, `docs/usage.md`, the edit-video skill, the stream-reader helper, CLAUDE.md, CHANGELOG.md.

## Cost and risk
- Small: one window, about 1 % of a normal week, plus about 6 to 8 reader runs for the check. A stream costs almost nothing more (some more pictures).
- The risk is loud, long action that pushes out jokes: that is why it points and never decides, and why the check looks at four streams.

## Changes while building
(research last checked: 29 Dec 2026)
1. **The owner widened it while it was being built (29 Dec 2026, his words):** "Also, the chase thing you are adding, is it because I have said it to you? But apart from that, you don't find anything to add, like with the new feature, good action counts to good action not. We have to say good gameplay count too. Because suppose we are playing Ghost of Tsushima, so there a good gameplay can be another action as well. So a good gameplay count too. The feature should be like that, and you have to find that on your own. Like I don't have to tell you every time. This time I told you because I watched the video and that was in my mind the chase sequence. But maybe that were not in my mind every time. So you have to be capable on your own."
   And: "But then again, the good gameplay should also be part of the story. It shouldn't be like that. It breaks the story flow that we are making. So you have to be intelligent enough to analyze that and choose that what to keep and what to ignore. And I mostly edit these kind of the streams in autopilot mode. So I will be not there to review anything. So it will all be onto you to decide and make a perfect edit."
2. So the second number is **good gameplay**, not loud action, and the setting is `"gaming_gameplay"`. The reader writes first what players of this game admire (`admire`), then rates by it.
3. **The pointer is "he plays and says little",** not "the game is loud": 12 s and more without words, laughs or unclear speech (a shout of two seconds doesn't end it). Left out: break screens, menus (many words on a calm picture), dark and still pictures, the game's
   own film scenes. Those are told in two ways: its characters speak on 6 of 10 pictures around, or black bars above and below (Tsushima: 326 of 1377 pictures; the GTA games have none). Loud ones are named as loud on top.
4. The closer look: a picture every 4 s, each kept picture once; two of three show the whole game (the enlarged webcam hid a third of it). At most 60 % more pictures a stream, the liveliest stretches first.
5. Code sorts by the words when a video gets too long, and never adds a scene for its gameplay from the reserve list: a joke can't lose its place to it.
6. **The look at the flow** uses EK-046's blind judge with a second job (`JOB: FLOW`), not a new helper: the video with these scenes and without them, in mixed order, every scene in the reader's words. Out goes one it stumbles over; one that joins two others stays;
   an answer that contradicts itself goes back. One run a stream, none when no scene came in for its gameplay, only on autopilot (else he reads the list himself).
7. What the helpers must not know stands in the docs only, not in CLAUDE.md (they read it). The inputs name the real folder when the output folder is another one: a trial can't write into his projects.
8. Research (10 minutes): no ready small model for games without a commentator. A study of sports highlights found that loudness adds little once there are words ([arXiv 2606.06926](https://arxiv.org/pdf/2606.06926)); a study of game streams found the game's picture alone the
   weakest sign ([arXiv 1807.09715](https://arxiv.org/pdf/1807.09715)); newer work gets good results from few pictures and a model that understands them ([arXiv 2512.12246](https://arxiv.org/abs/2512.12246v1)). So: code points, a reader who understands looks.

9. A small piece beside it (7b1d8c1): five files had lines that only Python 3.12 and newer can read (EditKaro promises 3.10 to 3.14). Mended without changing a letter of what is printed; `tests/test_old_python.py` finds such lines in every file, also on a computer without
   Python 3.11.
10. **What the look at the story misses at another scene** is told too, with the left-out scenes that could be the missing piece (9560477). In the first real answer the helper had said exactly what was missing, and the code had dropped it. Nothing is added by itself.
