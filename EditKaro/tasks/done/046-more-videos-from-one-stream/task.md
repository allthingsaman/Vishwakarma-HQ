# EK-046: More than one video from a stream, only when it is really there

- **Status:** done (29 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 28 Dec 2026, in the chat: "Suppose you cut down a video of 10 to 15 minutes from my live stream. But what if there is more?"
- **Approved:** 28 Dec 2026: "I am approving all the tasks from 45 to 48, and also a share 004 as well"
- **Spec:** [spec.md](spec.md)

## What you want
- As many videos as one stream holds, but "they shouldn't compromise the quality of video". The first video keeps the whole stream to choose from, as now.
- "We only make more than one story if there is obviously it looking like yes we can make that and it can go viral."
- "Don't make some kind of rule that only one clip of one part of the video should be in one video ... maybe that shows same amount of relevance in both of the
  stories. So don't make any strict rule which eventually backfire us."

## Why
- Today a stream gives one video. A second story can be asked for ("make the other one too"), but nothing says whether it is good enough, and autopilot never
  makes it.
- In your eight finished streams a second story was offered twice, and both are clearly weaker than the first. Very strong scenes fill 53 % of the first GTA 6 Lucia video but
  only 15 % of its second one; in GTA 5 episode 3 it is 41 % against 14 %. In six of the eight, no very strong scene was left unused at all.
- **So expect one video from most streams.** Longer streams, or streams with several missions or games, are where a second one can be hiding.

## How it will work
1. **The first video is chosen exactly as now,** from the whole stream, the best of everything. The one who chooses it never hears about a second one, so nothing is held back.
2. **Then a fresh look at the whole stream:** is there another video in here that people would click on by itself? It needs its own question, its own start and its own ending. The normal answer is no.
3. **A scene may be in both videos** when both stories need it. No rule and no counting. The list only tells you which ones, and why.
4. **A second fresh helper judges all the stories together,** without knowing which one is the first. Only when it says "yes, I would click this one too" is it made.
5. **Not sure means not made.** You get one line instead: what the idea is and why it is weaker. "Make it too" makes it.
6. **After the edit it is judged again.** If it came out weaker than the first, the page says so: "I would not upload this one."

On autopilot a second video that passes is made by itself, after the first one is completely finished. The stream is read only once, so it costs only the edit.

A further video may be shorter than 10 minutes when its story is complete: filling it up would make it weaker.

## Done when
- Run on your eight finished streams, it says for each one how many videos it holds and why, in plain words, and the first video's scenes are the same as before in all eight.
- A stream with one good story gives one video, without a question and without a weak second one.
- A made-up stream with two strong stories that share a scene gives two, with that scene in both.
- "Only one video from this stream" and "make the second one too" both work.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
settings.json `"stream_videos": "one"`: one video from each stream, as today. For one stream: "only one video from this stream".

## Not in this task
- Shorts from a stream: ClipKaro.
- One video from several streams.

## Result
- **Each of his eight streams holds one video.** The made-up stream with two stories (a game about Lanka, 1 h 50 min) got two.

| Stream | The finder | The judge on the second idea: click / watch to the end / still wanted after the first | Second idea: length, share of strong scenes | Answer |
|---|---|---|---|---|
| gta5-ep1 | no second idea | - | - | one video |
| gta5-ep3 | one idea | yes / no / yes | 6:30, 14 % | one video |
| gta5-ep4 | no second idea | - | - | one video |
| gta6-chapter3-a | no second idea | - | - | one video |
| gta6-chapter3-b | one idea | yes / yes / **no** | 4:27, 54 %, 4 scenes shared | one video (the idea alone was liked: could be a short clip) |
| lucia | one idea | yes / no / yes | 4:25, 20 %, 2 scenes shared | one video |
| wukong | no second idea | - | - | one video |
| tsushima | no second idea | - | - | one video |
| made-up (Lanka) | one idea | yes / yes / yes | 13:26, 80 %, 1 scene shared | **two videos** |

- The judge didn't know which idea was the first video: that one had the letter A once and B three times.
- The made-up stream went on: both lists became projects of their own (13 and 12 scenes), and `takes` ran on the second one. Without his words code refused to begin the second one while the first isn't edited, as it should.
- `python run.py stream <stream> --more`: a fresh look after the first video, then a blind judge, then the answer. `--video 2` works on the second list, `--videos one` = "only one video from this stream", settings `"stream_videos": "one"`.
- The first video's choice: for all eight streams the text its chooser reads is **letter for letter** what the old code wrote (both codes run on the same copies: `D:/EditKaro/night-work/ek-046/before.json`, `after.json`, `compare.py`).
  Its input never held an "other" part: that stood only in the helper's job, and is gone from there. The eight existing lists are read with the same scenes ticked, and with their yes.

**Decided for him while he was away** (say it, and it changes):
- Offered or made is decided by the judge's three answers only. To change it: "never make a second one by yourself, only tell me" (then `make` would have to become `offer`: one word in `morevideos.verdicts`).
- A "no" is not told to him in the first video's message (`--more` shows it). To change it: "always tell me why there is no second one".
- Several further videos: the best one gets number 2. When the judge would not watch both of two further ones, the second is offered.
- A second video that he names a length for ("make the second one 12 minutes") is filled up to it like a first one; without a length it is as long as its story.

**Checked by the main window** (29 Dec 2026): it started the finders and the judges fresh, each with one line and nothing else, read the inputs for hints about the first video (none), and ran the full tests (2,453, none failed).

**Not done:** no second video was edited; the first stream with two stories will be the first real test. An unsure judge came up only in the tests.
