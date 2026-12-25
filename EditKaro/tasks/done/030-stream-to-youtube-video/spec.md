# Spec EK-030: A live stream becomes a YouTube video

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research: eight edited gaming videos (25 Dec 2026)
Videos of three popular Hindi gaming channels, 8 to 21 minutes, 0.5 to 25 million views (names only on this computer, in `private/`). In all eight the player's face was
measured by code 5 times a second (every frame around a change); five were watched from start to end by Gemini with questions about the editing; rows of pictures of
five were looked at by eye. In one of the eight the count was wrong (a cartoon character's face taken for the player's) and is not used. Written guides
online say almost nothing about this.

**The face**
- **All three movements exist, in the same video.** Changes measured: one frame (0.02 s), quick (0.1 to 0.5 s) and slow (0.6 to 3 s). In a 16-minute
  video cut from a stream: 1 in one frame, 12 quick, 12 slow. Gemini called nearly all of them "instant": don't ask a model for this, measure it.
- **The whole picture moves closer, towards the corner with the webcam.** The game stays in the picture, bigger. The face goes from about 0.13 of the
  height to 0.20-0.27 (1.5 to 2 times); in the strongest moments 0.40, once nearly the whole screen.
- Usual length 1 to 3 s. 0.7 to 3.4 times a minute on the channel nearest to his use case (five videos).
- Often it goes on creeping a little closer while it stays.
- **Which when:** a scream, a crash, rage: one frame. A laugh, a joke, talking to viewers: quick, with movement. Dread before a fall, a stare, an
  open mouth as it goes wrong: a slow creep of about 3 s that ends on the scream.
- Seldom: the face as a second, large copy over the game, the small webcam still in its corner (a dry line repeated later).
- One channel mostly cuts hard to a webcam recorded as its own file, black and white for a dry line, red for mock rage. Another makes the face larger only
  about ten times in 21 minutes, some of them in black and white with a sad song, and puts in 1 to 4 seconds of a film for a joke. One older video of it never does.
- The game comes closer on the thing talked about, mostly in one frame, with an arrow or a circle for something small.

**The cut, from one pair: a stream of 2 h 26 min and the 16-minute video made of it** (matched by sound, 87 % of the video found in the stream)
- Everything comes from the first 80 minutes: **one game, one story** (three attempts, each worse, then the success). The rest of the stream is not used.
- **In the order it happened.** Only the opening (32 s) shows later moments.
- About 210 pieces, the middle one 4.2 s long, about 13 cuts a minute. 14 holes of more than a minute were dropped whole; inside a kept scene about
  half stays.
- **What tells kept from dropped?** In 30-second blocks (0.50 = guessing): loud on average 0.70, peaks 0.70, laughs in the captions 0.56, **how much is
  said 0.53**. So code can point, but it can't choose. The choice needs a reader that understands the story.
- The end comes right after the payoff. No long goodbye.
- Studies on stream highlights use the chat's speed, the voice and the webcam ([one that found moments from the
  chat](https://www.microsoft.com/en-us/research/uploads/prod/2020/02/icde20lightor.pdf), [a thesis on chat, webcam and game
  together](https://etheses.whiterose.ac.uk/id/eprint/32406/)); viewers prefer funny, failing and winning moments
  ([summary](https://blogs.biomedcentral.com/on-physicalsciences/2021/09/02/epic-moments-live-streaming/)).

### Facts about his stream
- 2 h 34 min, one file, the webcam round and small (about 330 of 1080 lines). Twitch offers it only at full size: **5.7 GB**; the sound alone 186 MB.
  13 minutes came in 40 s, so the whole in about 8 minutes. Twitch deletes old streams after days or weeks: fetch it first.
- 21 minutes are a "Be Right Back" screen.
- yt-dlp offers no chat for it.
- Its laughs can't be found by sound; his face can be read at that size (EK-028).

### The code today
- `ingest --from --to` fetches one piece; `gamecam.py` finds the webcam; `gamescan.py` looks at the game (about 20 s per minute of video: 51
  minutes for the whole stream, too slow, so only on chosen parts); `gamecut.py` lists quiet stretches (Q list, 8 s and more); `gaming.find` finds
  reactions (`JOIN_S` 1.5 s); `gameviews.py` lays the large face (grows in 0.12 s, middle of the screen, over a blurred game).
- `shorten.py` (EK-027) has the list page with tick boxes and lengths: use the same page.
- ClipKaro's `eagleeye.py` scans 2.5 hours of picture in about 5 minutes and marks moments; `kind.py` finds break screens. Copy what is needed with
  a note at the top, never import.

## The plan
**Phase 1: the best parts**
1. `python run.py stream <link or file> --to 10`: enough free space checked first (the stream's size and as much again), then the whole stream fetched once to the
   raw folder. The words of all of it, break screens left out. Times are always the stream's own.
2. `streamscan.py` (from ClipKaro's scan): picture change, webcam movement, loudness, bursts, fail screens; marks, never decisions.
3. New helper `editkaro-stream-reader`, one per about 25 minutes: the lines with times, the marks, a row of small pictures. It writes scenes: from, to,
   what happens, which kind (funny, fail, win, tense, story step, talk with viewers, nothing), strength 1 to 5, what must come before it to understand it,
   its strongest line. It is told that loud is not the same as good.
4. One helper chooses from all scenes: **one story, in order**, setup kept with payoff, strongest scene never dropped, ends on the payoff. Two stories in one
   stream: the stronger one, and the other is offered as a second video.
5. `stream <project>` shows the list; `--open` the page (picture, why, length, tick box; not chosen ones below, strongest first); `--approve`, `--keep`,
   `--take`, `--undo`. "There are 14 good minutes, you asked for 10" is said, both ways.
6. After the yes, each part becomes a part of the project, with 3 s of air at both ends, and the normal gaming edit goes on.
7. **Pace:** inside a video made from a stream, a stretch with nothing said and nothing happening goes from about 1.5 s on (setting `"gaming_pace"`: `"tight"` here,
   `"calm"` = as today). Never inside the game's own dialogue, a fight, or the second after a fail. The middle of a scene may go when both sides still
   make sense.
8. The opening: 10 to 30 s from up to 4 strong moments, by the teaser rules that exist (EK-019).

**Phase 2: how the face gets large**
9. `gameviews.py`: `"faces": {"F01": "glide" | "jump" | "creep" | "large" | "no"}`. The picture moves towards the webcam, so far that the face is 1.5 to 2.2
   times as big; the limit is how soft it gets: compared by eye on his webcam, the size kept as `gaming_face_size`. Ease in and out, never linear.
   `glide` 0.3-0.45 s in, 0.3 s out; `jump` one frame; `creep` 2-3 s, ends with the reaction. While it stays, 2 to 4 % closer.
10. Code offers a movement from what it measured (a sudden rise: jump; a grin that grows: glide; fear or a stare before a fail: creep), the helper that looks at
    the pictures decides. `"large"` (today's big face in the middle) at most twice in a video.
11. Two reactions under 4 s apart with the face still lively between them: one, up to 6 s. A reaction below the threshold but with a clear smile: "maybe" on the
    storyboard with a "Make it large" button.
12. A dry line in black and white: only when the reader marked it, at most once in 3 minutes.
13. The game's lines stay readable (as today). At most 3 large faces a minute, at least 6 s apart.
14. In Resolve: the moved stretch is a clip of its own above the recording (as the large face is today): delete it and the normal picture is back. Resolve's
    scripts can't set moving zooms on the Edit page; look again in Step 0.

**The trial**
15. The professional pair: EditKaro reads that stream (words and sound only) and chooses 16 minutes; compared with what the editor kept, against "the loudest
    parts" (0.70).
16. His stream: fetched, chosen, edited to 10 minutes, the critic, saved as a video. The list is approved by Claude for the trial, and said so.

## Tests
- `tests/test_stream.py`: made-up scenes: the length is reached, the order kept, a setup never without its payoff, a break screen never chosen, too few good
  minutes said, no space on the disk said before the download.
- `tests/test_gameviews.py`: each movement frame by frame (one frame, eased, slow), back to exactly the normal picture, never outside the picture, two laughs
  joined, the maybe list, the caps.
- The pieces of EK-028 give the same cut as before with `"calm"` and `"large"`.

## Docs to update
`README.md`, `BE-SMART-USER.md` (the line that says it is not built yet), `docs/usage.md`, `docs/user-guide.md`, `docs/architecture.md`, `docs/research.md`, a new
`docs/knowledge/gaming.md`, the playbook (gaming), the edit-video, full-edit, polish and storyboard skills, the new helper, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
Downloads: his stream once (5.7 GB on D). Claude: about 6 to 8 readers for a 2.5-hour stream. Risks: a stream with no story (then a "best moments" video in
order, and he is told); the soft webcam; music in the stream (a copyright warning, as today); a choice that differs from his taste (every part is a tick
box, and `learn` keeps what he changes).

## Changes while building
**Step 0 (25 Dec 2026)**
- DaVinci Resolve's own script manual (21.2.1, newest change 27 Nov 2026) still has no moving zoom for a clip on the Edit page. So the moved picture is made by
  EditKaro as a clip of its own, as planned.
- Tools that cut streams exist, but they make short clips. A 2026 paper on making one shorter video from a long one chooses parts with their length and keeps the
  order of the recording: the same idea as this plan.
- A new game can look so real that the picture model called 1 of 24 pictures a game. For a whole stream the webcam alone now decides (a small steady
  face in one spot, a moving picture around it).

**The list and the cut**
- The stream stays in the stream's project (`source/`), and the video gets a project of its own next to it, made of stretches of the same file: nothing is
  copied or written down twice, and "the other story" is one more project.
- Short gaps (from 1.5 s) go like pauses, without a number each; the dull middles the reader names are on the Q list, each with its number.
- Two scenes less than 2 seconds apart are one stretch: no cut for a breath.
- "There are N good minutes" counts all scenes of strength 4 and more, not what the helper put on its reserve list (that would always have been true).

**How the face gets large**
- A jump goes 15 % further than a glide: the measured videos do that in their strongest moments.
- The moved picture may go on over a cut, and a cut right after it brings the normal picture back: the pieces of such a video are only about 4 seconds long.
- The moved clip is worked on in the recording's own colours (YUV): no shade changes where it starts and ends.
- The black and white look needs a line the reader marked as dry (its mark "sarcasm", which exists already): no new mark.

**The trial on his own stream (26 Dec 2026): what it changed**
- The list promised 10:21 and the first cut was 11:27: the opening was not counted and scenes play longer than guessed. Lengths on the list are
  now 16 % longer than the plain sum, the opening included.
- The dull middles he says yes to were stopped by the guard that protects his words ("said only once"). A yes on the list now counts.
- In a gaming video a removal takes only its own range. Before, the silence beside it went too, and a man on fire was gone from the picture.
- A middle never cuts a line in two (two places, found by the critic).
- A movement towards his face never pushes the thing itself out of the picture (one creep did, found by the critic).
- Where the story jumps over minutes, a place card is asked for ("Thodi der baad: hospital").
- The waiting time is said before the download. The video has its own title. The list calls him "you".
- **Not taken:** hearing several pieces of speech at once. 144 s instead of 340 s for 10 minutes, but 348 words instead of 440: whole sentences were lost.
