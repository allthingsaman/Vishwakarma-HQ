# CK-005: Eagle Eye (ClipKaro watches the video, not only hears it)

- **Status:** done
- **Project:** ClipKaro
- **Kind:** feature (proposed by Claude, from the owner's question)
- **Size:** big (in phases, one window each)
- **Asked:** 21 December 2026, in the clipping chat for his laptop-mic GTA 6 stream
- **Approved:** 21 December 2026: "let's verify that whatever I have understand is correct. Then let's build that." Name and defaults are his: an English name for a global audience (he picked **Eagle Eye**), "by default for gameplay on standard and advanced mode", not by default in basic (quick) mode, and for every other video only when the user names it, in any mode; live streams that are not gameplay count like gameplay (his pick).
- **Spec:** [spec.md](spec.md)

## What you want
In his words: "this game has pretty good gameplay scenes as well, in which I was silent, speak less, but that gameplay
made a lot of impact. So I want to know why we couldn't able to capture those scenes, like in which Lucia saving Jason
and blasting the cars ... you mostly make decision based on my transcription. It's like you didn't actually have seeing
the video capability as of same level as you have hearing the video capability. So is there any solution of that?"

He also asked for one moment by name: when Lucia gives Jason an injection, he moved on the webcam as if he got the
energy too, without saying a word. That move should count as a reaction.

So:
- Big gameplay moments with few or no words (a rescue, a chase, cars blowing up) become clips, like moments with words.
- A clear reaction on the webcam (a jolt, arms up, a big grin) counts as a reaction, even without words.
- Such clips are judged on what is seen, not marked down for having no words.

## Why
On his stream of 20 December 2026 (project `lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360`, 2 h 34 min), two
scenes where Lucia saves Jason had almost no words: on the dock (24:07 to 25:12: she drags him to a boat, a police car
explodes) and in the ambulance (58:00 to 1:00:00: an injection, then a chase with cars blowing up). Neither became a
clip until he asked. What happened:
- The part readers saw one small frame every 10 seconds next to the words. The injection (2 seconds) and his webcam
  jolt fell between frames, and the words there were the game's own lines, so nothing pointed at it.
- The "big action on screen" hint compares each moment with the whole stream. GTA moves all the time, so it marked
  19 short bursts in 2.5 hours and nothing in the chase.
- Nothing looks at the webcam for reactions. His jolt (the webcam's movement rose about 9 times above normal) was
  never seen.
- The critic reads only words. On the chase idea it wrote "26 s pass with no words to explain" and gave it 2.2 of 10.
- The picking rules say to build clips on the players' words, so Claude dropped 13 of the 19 game events the frame
  helpers had found ("no reaction from you").

## Done when
- On that stream, the new check lists the ambulance rescue and chase, and the injection moment with his webcam
  reaction, without anyone pointing at them.
- A wordless action clip gets a fair clip score: the critic sees its frames.
- `python run.py test` passes, with new tests for the picture scan, the webcam reaction and the spot list.
- Normal videos (podcasts, talks) are not touched.

## When it runs (his rules, 21 December 2026)
- **On by itself:** gameplay and live streams (game or not) in standard and advanced (deep) mode.
- **Only when named** ("eagle eye", "with eagle eye"): the same videos in basic (quick) mode, and every other video
  (podcasts, talks, vlogs, anything) in any mode.
- **Never** during live clipping (the graphics card belongs to OBS).
- **Off when asked:** "no eagle eye" in the message, or `"eagle_eye": "off"` in settings.json for good.

His cost check before building: about 5 to 7 percent more Claude usage (a video that used 100k tokens uses about
105k to 107k) and about 4 to 7 minutes more on a 2-hour stream; the spec's "Cost and risk" has the measured numbers.

## The way back
"no eagle eye", or `"eagle_eye": "off"` in settings.json, brings back the words-first picking of v3.3.

## Not in this task
- A local model that watches the video by itself (it may come later; step 0 of the spec checks whether one fits this
  laptop's 4 GB graphics card).
- Live clipping (the graphics card belongs to OBS during a stream).

## Result
21 Dec 2026. ClipKaro commit `e0f8e70` on `develop`, released as v3.4 the same day (`700214a`, pushed to `develop`; local `main` and the tags `v3.3` and `v3.4` made, his push).

- `run.py eagle` scans the picture by code, with no Claude usage: his stream's 2 h 14 min of real video took 5½ to 6
  minutes, with 0.3 GB of memory at most, and it runs while the readers read.
- It picks about one moment per 2.5 minutes (52 on his stream). The same eventfinder helpers look at each as a row of
  7 frames, and their clips become events like the readers'.
- On his stream the helpers made 8 clips the words had missed. Among them: the dock blast and the boat escape, the
  standoff and shootout, the burning house, the WASTED moment where he throws himself back in the chair, and his
  laugh at the smoking car in the garage.
- The injection moment (58:23): the first try said "no". Webcam rows now take a frame every 1.5 s with the webcam
  drawn big, and the helper said "clip". A fresh reviewer agreed with all 13 webcam calls.
- The ambulance chase had been found on the first run already and was dropped at picking for having no words. The
  picking rules now keep such clips.
- The critic gets a strip of 8 frames for an idea with few words; one real critic read all 5 strips in its packet.
- When it runs is as he set it: on by itself for gameplay and streams in standard and advanced mode, by name in quick
  mode and on every other video, never in live clipping. "no eagle eye" or `"eagle_eye": "off"` turns it off.
- Cost: the 52 moments took 0.16 M new tokens ($1.28) next to 3.36 M for the whole run: about 5 to 7 percent with the
  strips. Waiting: about 1 to 2 minutes more, plus the helpers' look.
- `python run.py test`: 269 tests pass (9 new). His checks are in ClipKaro's `docs/test-list.md`, section 3.
- At his word, the new clips went into his stream project as clips 37 to 43 (the dock and the injection were already his clips 34 and 11), edited with his brand and voice cleaning.
