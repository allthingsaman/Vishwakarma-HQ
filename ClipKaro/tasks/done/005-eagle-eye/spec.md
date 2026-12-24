# Spec CK-005: Eagle Eye (ClipKaro watches the video, not only hears it)

- **Written:** 21 December 2026
- **Research last checked:** 21 December 2026 (Step 0 done again the same day, after his yes)
- **Code:** ClipKaro, built on `develop`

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

Also for this task: try one small video model that runs locally (a 4B model at 4 bits, said to need about 2.5 GB)
on 10 minutes of the stream, as a pre-sorter of spots. Keep it only if it fits the 4 GB card next to nothing else
and finds the moments the code scan finds. The plan below does not depend on it.

## What we know
### Research
- Highlight tools that score gameplay mostly lean on the sound or the words, and say that a silent video gives them
  almost nothing. A 2025 paper fine-tuned a frame model (X-CLIP) on labelled gameplay events and reports it carries
  over to unseen games of the same kind ([arxiv 2505.07721](https://arxiv.org/abs/2505.07721)); no released code
  was found. A local, open-source analyser combines scene, motion, sound and object signals, but it also leans on
  Whisper for the words.
- Small video models (4B) are said to fit about 2.5 GB at 4 bits; nobody has tested that independently yet
  ([a 4-bit Qwen3.5-4B package](https://huggingface.co/OpenRAL/rskill-qwen35_4b-any-general-nf4),
  [VideoChat3-4B](https://huggingface.co/MCG-NJU/VideoChat3-4B)).
- What this means for us: ClipKaro already has eyes, which are Claude's helpers looking at frame sheets
  (`clipkaro-eventfinder`). The gap is that they are only sent where the words point. A cheap code scan can point
  them at the quiet action too.

### The code today
- `clipper/kind.py` and `clipper/frames.py` (the frame sheets, one frame every 10 s) give the part readers pictures,
  but the readers name spots mostly from the words.
- `transcript/motion.json` ("big action on screen") marks only bursts far above the whole video's usual movement.
- `run.py zoom` makes close-ups only for the spots the readers named (`frames/spots.json`).
- `clipper/critic.py` packets hold words and sound markers only.
- `.claude/skills/clip-video/references/picking-moments.md` says to build clips around the players' words.

### The evidence
- ClipKaro `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/`: `critic/old/` (the chase idea at 2.2 of
  10, "26 s pass with no words"), `frames/spots.json` (28 spots, none at the injection), `transcript/motion.json`
  (nothing from 58:00 to 1:00:00).
- A test scan on 21 December 2026 (the game's picture change and the webcam's movement every 0.25 s, on the
  graphics card's video decoder) took about 13 minutes for the 2 h 34 min stream, with no Claude usage. What it
  showed, checked by eye:
  - The webcam is easy: his jolt at the injection (58:19) stood at 37 times the nearby usual movement, near the top
    of the list. Many other webcam jumps were him moving while talking, so a jump alone is a spot, not a clip.
  - The picture is harder. Of the top 26 "a lot happens, few words" spots, about half were real action (a boat escape,
    a bike chase into a fire truck, a fight) and half were noise (menus, loading screens, black screens, walking).
  - Comparing with only the nearby 2 minutes hid the ambulance chase (all of it is action, so nothing stands out),
    and the dock scene he meant (Lucia drags Jason to the boat and a police car explodes, 24:07 to 25:12) was not in
    the top spots at all; the explosion itself is short.
  - So the code scan can only point; the eyes (the eventfinder helpers) must decide, and the scan needs a long-window
    comparison too (the stream's usual for gameplay), plus the game sound's explosion and gunfire marks.

## The plan
1. **The picture scan** (a new module, `clipper/eagleeye.py`: `clipper/watch.py` already exists, it makes the frame sheets; never live). It runs where Eagle Eye is on (see "When it runs" in task.md); on a video without a webcam only the picture and the sound count. Every 0.25 s: the game's picture
   change (the webcam left out), the webcam's movement (inside its box), the game sound's loudness and the
   explosion and gunfire marks we already have (`cues.json`). Each is compared both with the 2 minutes around it
   (a short burst) and with the stream's usual gameplay (a long chase), and screens that are not gameplay (menus,
   loading and black screens, already found for break screens) are left out. Saved as `transcript/watch.json`. It runs at the end
   of `fetch`, uses the graphics card's decoder when there is one, and falls back to the processor at a lower
   frame rate.
2. **Eagle Eye spots.** From the scan: (a) the strongest stretches with a lot happening on screen and few of the
   streamer's words, and (b) every big webcam reaction (a jump well above the nearby minutes, longer than half a
   second). Up to about one spot per 5 minutes, never inside a break screen. They are added to the readers' spots
   before `run.py zoom`, so the eventfinder helpers look at them like any other spot.
3. **The webcam counts.** The eventfinder's instructions say that a clear move on the webcam (a jolt, arms up, a big
   grin) is a reaction, and the event notes it ("reaction on webcam at 58:19"). `run.py events` keeps such an event
   as a clip even when no word is said.
4. **The critic sees wordless clips.** A clip idea with few words gets a strip of frames (one a second) in the
   critic packet, and the critic's instructions say to judge it on what is seen. The other ideas stay words only.
5. **The picking rules.** `picking-moments.md` and the skill say: in gameplay, a big moment on screen with a webcam
   reaction, or a big moment on its own, is a clip idea like a spoken one.
6. **Settings and phrases.** `"eagle_eye": "auto"` (default: on for gameplay and live streams in standard and deep
   mode), `"on"` (every video, every mode) or `"off"`. In the message: "eagle eye" turns it on for that video (also in
   quick mode, and on a podcast or any other video, which then gets frame sheets, the close-up helpers and `events`
   like gameplay); "no eagle eye" turns it off. Quick mode with Eagle Eye named: the scan and the spot list run (no
   Claude usage) and Claude looks at the spots' close-ups itself, as quick mode does with frame sheets now.

## Tests
- Unit tests in `tests/test_clipkaro.py`, on made-up numbers: a chase stands out from driving (the local
  comparison), a webcam jump becomes a spot, a break screen gives no spot, the spot cap holds, and normal videos get
  no scan.
- The check on real files, on the stream above: the spot list holds the injection (58:19) and the chase (58:40 to
  1:00:00), and the eventfinders find them.

## Docs to update
`docs/usage.md`, `docs/architecture.md`, `docs/troubleshooting.md`, the skill, `references/picking-moments.md`,
`.claude/agents/clipkaro-eventfinder.md`, `.claude/agents/clipkaro-critic.md`, `docs/since-v1.1.md` (⬆ and ⚠ for the
usage), `CHANGELOG.md`, the testing guide.

## Cost and risk
Measured on the stream above (21 December 2026, standard + deep, 16 clips, from Claude Code's per-request usage;
"new tokens" = input + cache writes + output; dollars at API prices, only to compare):
- The whole run today: about 3.4 M new tokens (helpers 2.9 M, the main chat 0.46 M), about $37; about 75 minutes
  from `parts` to `post`, voice cleaning included.
- The eventfinder helpers today: 2 packets for 28 spots, 0.17 M new tokens, $1.40 (about $0.05 a spot, plus about
  $0.25 for each packet).
- The test scan: about 13 minutes for the 2 h 34 min stream on the graphics card's decoder, no Claude usage.

What this feature would add (an estimate from those numbers, to be measured on this stream before release):
- Claude usage: 25 to 35 more spots (1 to 2 more packets) about $1.3 to $2.0, and frame strips in the critic packets
  about $0.2 to $0.5: in all about 0.2 to 0.3 M new tokens, $1.5 to $2.5, about 5 to 7 percent of the run. Each extra
  clip it finds then costs about $0.3 more (word check, posting text).
- Time: the scan starts when `fetch` ends and runs while the part readers read (they ran 8 minutes today), so about 5
  minutes more waiting; the extra eventfinders run next to the others and the critic. In all about 5 to 8 minutes
  for a 2.5-hour stream, plus about 1.5 minutes for each extra clip. A 30-minute gameplay video: about 2 minutes and
  $0.3 to $0.5. Without a graphics card's decoder: to be measured.
- Risk: too many spots (a game that is all action). The local comparison and the cap keep the list short.
- One heavy job at a time: the scan never runs next to the transcription or a render.

## Changes while building
- **Step 0 (21 December 2026):** nothing newer changes the plan. Picture-only highlight finders are known to mistake
  movement for meaning, which backs "the code points, the helpers decide". The smallest local video models found
  (SmolVLM2-2.2B) list a 6 GB graphics card as the minimum; this laptop's card has 4 GB, and the disk has 14 GB
  free, so the local-model trial was skipped (the plan never depended on it). It can come back as its own task.
- **The code can't rank the scenes alone.** Tuned on the stream above: it has 114 loud moments and 92 silent
  webcam jumps, and in every single-signal ranking the dock scene and the injection came 30th or lower. So the
  helpers look at many more moments, cheaply: about one per 2.5 minutes of real video (52 on this stream), each
  as a ROW of 7 frames (one every 3 s), 3 rows to a sheet, instead of one 21-frame close-up per spot. Two lists,
  each ranked within the video: loud and busy while the streamer talks little, and the webcam moving while he
  is quiet (a quarter of the moments). Moments near a reader's spot are left out.
- **The scan reads with the processor and the graphics card at once** (18x and 12x realtime on this laptop): the
  stream's 2 h 14 min of real video in 5 min 49 s, about 0.8 GB of memory at most at first; measuring a minute
  at a time brought it to 0.32 GB (second run: 5 min 26 s). It starts in the background right after `parts`, so it finishes before the readers do.
- **Settings:** `"eagle_eye"` (`auto` / `on` / `off`) instead of `"watch_spots"`; "eagle eye" in the message turns it
  on (`parts --eagle-eye yes`), also on a podcast or in quick mode, which then gets frame sheets and close-ups.
- **The module** is `clipper/eagleeye.py` (`run.py eagle`); the moments go out from `run.py zoom` as
  `frames/eagle-batch-NN.txt`, answered by the same eventfinder helpers.
- **Webcam rows, second try.** On the first test the helper said "no" to the injection moment: its frames were 3 s
  apart and missed the 1 to 2 s gesture, the webcam copy was small and squashed, and the moment sat on the second
  burst of movement. Webcam rows now take a frame every 1.5 s, draw the webcam big in its own shape (a round webcam
  stays round), and start at the movement's first burst. On the retest the helper said "clip" (58:15 to 58:35), with
  3 of 13 webcam moments clips in all.
- **Measured helper cost:** the 52 moments of the stream, in 2 packets: 0.16 M new tokens, $1.28, about 5 percent of
  that run's 3.36 M. The webcam-only retest (13 moments on 9 sheets): 0.064 M, $0.50.
- **The critic's strips** (8 frames, at most 12 a round, for ideas whose streamer talks under 35 percent of the time;
  about 600 tokens each) were tested with one real critic on 11 ideas: it read all 5 strips and judged what was seen
  ("silent lean-back on webcam at WASTED" put a wordless clip 3rd of 11). Its webcam copy was small too, so strips
  now draw it at a middle size (the game still shows). The critic still scores a bare 20 s webcam moment low when it
  has no context; that is fair, and in a real run Eagle Eye's moments become clips through `run.py events`, as the
  readers' events do, without a critic pass.
- **The ambulance chase** (59:01, 59:27) was already found by the readers' close-ups on the first run, as "clip",
  and was dropped at picking for having no words. The picking rules now keep such event clips (skill step 2a-1,
  picking-moments.md).
