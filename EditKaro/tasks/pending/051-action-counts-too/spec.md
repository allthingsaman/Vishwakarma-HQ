# Spec EK-051: In a stream, good gameplay counts too, even when you are quiet

- **Written:** 29 Dec 2026
- **Research last checked:** 29 Dec 2026 (only the measurements below; nothing was searched online yet)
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
- **29 Dec 2026, his words while it was being built:** good gameplay, not only action, and found without him telling. So the closer look goes to every stretch he plays without talking (loudness is only a hint), and the setting is
  `"gaming_gameplay"`.
