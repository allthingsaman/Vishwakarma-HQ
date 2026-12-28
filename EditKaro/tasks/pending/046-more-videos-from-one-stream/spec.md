# Spec EK-046: More than one video from a stream, only when it is really there

- **Written:** 28 Dec 2026
- **Research last checked:** 28 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer or better on finding several stories in one long recording.
2. Check that the facts below still hold, above all `stream.py` as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (28 Dec 2026)
Little is written about when to split a stream; mostly tool makers' blogs. Two ideas agree with what the owner said: split by story, not by length, and every video needs a premise and an ending of its own. One
such blog says two to four videos a stream; that is one voice, and the owner's own streams say otherwise.

### The evidence (his eight finished streams, `output/stream-*/stream/scenes.json` and `choice.json`)
| | first video | second story offered |
|---|---|---|
| GTA 6, Lucia (2.6 h) | 13.3 min, 53 % of it scenes of strength 4 and 5 | 11.6 min, 15 % |
| GTA 5, episode 3 (1.4 h) | 16.8 min, 41 % | 6.2 min, 14 % |
| the other six (0.6 to 1.5 h) | 15 to 67 % | none |

Scenes of strength 4 and 5 outside the first video: 1.7 minutes (Lucia), 0.9 (episode 3), none in the other six. The strength is a helper's judgement, so it is a hint, not a limit.

### The code today
- `.claude/agents/editkaro-stream-reader.md`, JOB: CHOOSE: the same helper chooses the first video and offers `"other"`.
- `editkaro/stream.py`: `choose_input()`, `check_choice()`, `make()`, `step()`, `approve()`, `build()`, `undo()`. `--other` flips `"second"` in the one `stream.json`, so the first list is lost from view while the second is open; only two are possible.
  Nothing forbids a scene in both.
- `video_name()`: `<stream>-10-15min`, the second `-other`.
- `editkaro/autopilot.py`: one video for each stream.
- `editkaro/funlib.py`, `lately()`: memes of his last three videos are offered later, so a second video gets its own by itself.

## The plan
A commit after every step.

1. **The first choice, untouched.** `"other"` leaves the CHOOSE job and its JSON. The input of the first choice says nothing about more videos. Old `choice.json` files with `"other"` are still read.
2. **JOB: MORE** (a new helper run, `stream/more-input.txt`): every scene as in the first choice's input, and the first video's title, story and scenes. The job: is there another video a stranger would click on by itself? It
   may use any scene, also the first video's. It writes `stream/more.json`: `"videos"` (each like a choice, with `"question"`, `"click"` (why somebody clicks), `"stay"` (why they stay to the end), `"shared"`: [{"id", "why"}]) and `"no_more"`: why
   there is nothing else. An empty list is the normal case, and the prompt says so.
3. **JOB: JUDGE** (another fresh run, only when step 2 found something): all stories, the first among them, in mixed order, as A, B, C, with their scenes and lines. For each: `"click"`, `"stay"` (yes, no, unsure), the strongest and the weakest
   minute, one sentence. And for each pair: would somebody who saw one still want the other?
4. **The decision, in code:** yes and yes, and still wanted beside the first: `"make"`. Anything unsure: `"offer"`. A no: `"no"`, with the reason. No share of shared scenes, no least number of strong scenes and no length is in this test; the measured
   numbers (strong minutes, shared scenes) are shown beside it.
5. **Several lists side by side:** `stream.json` stays the first; `stream-2.json`, `stream-3.json`. `path_of(pdir, k)`. `stream <stream> --more` shows them, `--video 2` works on one (with `--keep`, `--take`, `--approve`, `--undo`), `--other` = `--video 2`.
   Names: `-video2`, `-video3`; an old `-other` keeps its name. `check_choice()` and `fit()` work as today; a further video may be shorter than the asked length.
6. **Autopilot:** the first video to the end, its message and its watch page. Then the next one marked `"make"`, as its own project with its own report. An `"offer"` is one line in the first video's message.
   `"stream_videos"`: `"auto"` (default) or `"one"`; for one stream project.json `"stream_whole": {"videos": "one"}`.
7. **After the edit:** the `editkaro-viewer` score of each video of a stream side by side on the watch page. Weaker than the first after its repairs: the line "weaker than your first one: I would not upload it", with the reason.
8. **PostKaro's kit:** every video its own title, description and drafts, as today. The message suggests a few days between two videos of one stream; the owner picks the times.

## Tests
- `tests/test_stream.py` and a new `tests/test_morevideos.py`, with a made-up Ramayan stream: the first choice's input is the same with `"auto"` and `"one"`; two stories with one shared scene both pass; unsure is offered, never made; three
  lists side by side, each with its own undo; an old project with `"other"` still opens.
- On copies of the eight streams' `stream/` folders (nothing is read or edited again): the answer for each, in one table for the owner. A second video from Lucia only if the judge really wants it.

## Docs to update
The edit-video skill (streams, autopilot), the stream-reader helper, `docs/usage.md`, `docs/knowledge/gaming.md`, `docs/test.md`, CLAUDE.md, CHANGELOG.md, README (one line).

## Cost and risk
- Two helper runs for each stream; the reading is not done again. A second video costs a full edit: the eight took 5 h 45 min on average.
- The risk is a judge that is too kind: then weak videos appear. So the normal answer is no, the first video is among the stories it judges blind, and the finished video is judged again.
- The other risk is a judge that never says yes. The made-up stream with two strong stories is the check.

## Changes while building
