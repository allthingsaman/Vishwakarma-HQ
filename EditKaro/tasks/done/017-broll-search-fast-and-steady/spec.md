# Spec EK-017: A B-roll search that is faster and keeps going when YouTube refuses

- **Written:** 23 Dec 2026
- **Research last checked:** 24 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- YouTube's own API gives search and details, never video files, so there is no official download route.
- The download tool's FAQ (read on a mirror, so check the original in Step 0): a guest gets about 300 videos an hour,
  an account about 2,000; it advises 5 to 10 seconds between downloads
  ([mirror of the FAQ](https://mintlify.com/yt-dlp/yt-dlp/advanced/workarounds)). Its site notes say YouTube asks more
  and more for a proof token and that a login file risks the account, so: no login unless a video needs one.
- The tool writes the login file back: a good export was left with 2 of 10 login entries after YouTube cancelled it.

### The code today
- `downloads.py`: 3 at a time, then waits of 1, 2, 5 minutes after a refusal: bursts and long stops.
- `youtube.py` `run()` and `tip()`: the login file is used for every call and tried again after it died.
- `broll.py`: up to 3 videos a place even after a clear match; the estimate counts pictures only.
- No step that fetches one known scene by its link and shows its sheet.

### The evidence
Local only: the film review edited on 22-23 Dec 2026 (EditKaro's `output/`, that project's `later.md`, `decisions.md` and `studio/corrections.jsonl`).

## The plan
1. **Phase 1, steady and honest.** (a) A pace: one download every `download_pace_s` (default 6) across all workers.
   (b) A refused video goes to a "later" line; other places and sites go on; the line is tried again at the end and
   after a new login file. (c) The login file: checked by entry names before the search, given to the tool as a copy,
   used only when a video asks for it; when it dies, one warning with the export steps and "paste the path here".
   (d) A refusal never marks a link gone. (e) The estimate: places x measured seconds a video and a picture (from
   `timing.jsonl` of EK-016 when there, else the numbers in task.md), printed at the start and every 10 places.
2. **Phase 2, fewer downloads.** (a) `stop_at_clear_match`: a place whose first video has a moment above the clear-match
   bar takes no second and third. (b) `scene_links`: for an exact scene, a title-only search; the best title is fetched
   alone and shown whole to the judge. (c) Downloads go on while the card looks at pictures (two lines of work, not one
   after the other). (d) `broll --place --draft`: the 360p copies stand in so polish and the critic can start; the
   storyboard marks them and `export` refuses until the sharp pieces are there.

## Tests
- Unit tests: `tests/test_downloads.py` and a new `tests/test_refused.py`, the network faked, made-up titles.
- The check on real files: one real search of about 20 places, the log read for bursts and the warning.

## Docs to update
`docs/phase-3-broll.md`, `docs/usage.md` (settings), `docs/user-guide.md` ("YouTube asks you to sign in"), the broll
skill, `CHANGELOG.md`.

## Cost and risk
Two windows. Real searches are long: one at a time, in the background. Risk: a slower pace makes a healthy search a
little longer (measured against the refusals it avoids); YouTube's limits change without notice.

## Changes while building
**Phase 1 (24 Dec 2026)**

What Step 0 found (the download tool's own pages, not the mirror:
[its FAQ](https://github.com/yt-dlp/yt-dlp/wiki/FAQ), [its YouTube notes](https://github.com/yt-dlp/yt-dlp/wiki/Extractors)):
the limits in "Research" still hold (a guest about 300 videos an hour, an account about 2,000, 5 to 10 seconds between
downloads). A login file lives longer when it is exported from a private window that is then closed; the steps
EditKaro prints say so.

What came out different from the plan:
- **The harm was not the "gone" marks.** All 31 links the library called gone were checked again on YouTube's public
  page: each really is gone, private or closed. What went wrong is that a refused link was noted as "gave nothing" and
  never tried again. So the fix is the line, and a refusal is no longer written down as an answer, not in the library,
  not in the search memory, not in the links that were checked.
- **The pace counts every YouTube video, also one only looked up** (its page, its title), not only downloads: YouTube
  counts them all the same.
- **No long stop any more.** After a refusal only YouTube rests (1, 2, then 5 minutes); the search goes on with the
  library, GIFs and the other video sites. One download at a time after a refusal, instead of three.
- **The line is tried up to three times** at the end of the search, and at once when a new login file comes. A place that
  is still refused keeps its line in the project, and the next search starts with it.
- **The login is chosen per video, not per search:** a video is asked for as a guest first; only one that asks for a login
  gets it. A file with no login left in it is seen before the search starts.
- **A new command, `python run.py login "<file>"`:** checks a new login file by its entry names, puts it in its place,
  and a running search picks it up.
- **`broll --place` waits for YouTube** instead of standing in a line: one place he asked for has nothing else to do.
- **The estimate counts what a search really did** (videos and pictures of the last three searches, kept by the stopwatch
  of EK-016). Places with the creator's own file are left out: they take a moment.

Facts for phase 2:
- Measured in the real check: a video costs 6.4 seconds to fetch and 18.2 seconds to look through (272 pictures). So fewer
  videos is the gain; downloads beside the card save at most the 6.4.
- A subject's pool is the big part: 2 to 20 videos for one subject, fetched before its first place is looked at.
- The searches by words (no video) are not paced and were never refused.

**Phase 2 (24 Dec 2026)**

Step 0: the download tool's advice and limits are the ones phase 1 found the same day; nothing newer.
- **At least one video of its own for every place,** also when the pool of its person or film looks clear. Without it, more of the
  judge's real choices were lost in the replay.
- **A known scene goes to the judge whole only when no moment of it is clear by itself.** The spec wanted it whole every time:
  that is a long sheet for each of about 37 places, so Claude usage for nothing.
- **A place searched again by name looks at every video:** the creator wants another clip there, so stopping early would
  bring the same one back.
- **Downloads beside the pictures have no setting of their own:** `"downloads_at_once": 1` turns them off. They keep the pace, and
  the ones not started when a place stops are taken back.
- **`--place --draft` got a second half, `--sharp`:** it swaps the sharp clips into the newest timeline, so what polish laid
  on it meanwhile stays. The critic is told never to call a stand-in soft.
- **The estimate** counts 2.2 videos a place before the first measured search (3 with the switch off).
