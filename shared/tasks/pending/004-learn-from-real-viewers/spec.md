# Spec SH-004: EditKaro learns from your own viewers

- **Written:** 28 Dec 2026
- **Research last checked:** 28 Dec 2026
- **Code:** PostKaro (phase 1) on a branch of its own, EditKaro (phase 2) on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: YouTube's retention report, its definitions of a view, both projects' code.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (28 Dec 2026)
- **The retention report** ([YouTube Analytics API](https://developers.google.com/youtube/analytics/channel_reports)): dimension `elapsedVideoTimeRatio`, 100 points, one video a request. Metrics `audienceWatchRatio` (still watching;
  can be over 1 where people go back), `relativeRetentionPerformance` (0 to 1 against videos of similar length, 0.5 = the middle), `startedWatching`, `stoppedWatching`, `totalSegmentImpressions`. Filters `audienceType`, `subscribedStatus`,
  `youtubeProduct`. This part of the page was read as a summary: check it with one real request first.
- **How late:** YouTube's page names 48 to 72 hours ([revision history](https://developers.google.com/youtube/analytics/revision_history), 9 Sep 2026). No least number of viewers was found on the pages read; expect empty answers for small videos.
- **Views changed in 2026:** they count from the first picture of a video, and several people at one TV count since 16 Nov 2026; engaged views stayed the same. So compare engaged views, never plain views.
- **Comments:** the official way ([commentThreads](https://developers.google.com/youtube/v3/docs/commentThreads/list)) needs a key, or a permission PostKaro's login doesn't have. yt-dlp reads the 150 top comments of a public video in 6 to 8 seconds without a
  login (tried on two videos today). So EditKaro reads them itself.

### The code today
- PostKaro `postkaro/stats.py`: readings after 1, 3, 7 and 28 days, table `stats`; `export()` for `run.py stats --json` with `project` and `kit` for each post. `platforms/youtube.py`, `stats()`: views, likes, comments, the first 7 days. Its login already asks for
  `yt-analytics.readonly`, which the report needs.
- EditKaro `editkaro/watchpage.py`, `beats()`: each storyboard card's second in the finished video, with the opening and the stops. `polish.json` `"fun"`, `timeline.json`, `project.json` `"stream"` (scenes).
- EditKaro `editkaro/learn.py`, `viewlearn.py`, `rulefacts.py`: findings, patterns of three places or two videos, offers, his yes. `library.db`.

## The plan
### Phase 1: PostKaro
1. `platforms/youtube.py`: `curve(post, account)`: one request, five metrics; an empty answer is "not enough viewers yet", not an error.
2. `stats.py`: kept with the readings of day 3, 7 and 28 (a table `curves`), only for videos over 3 minutes. `run.py stats --json --curves`.
3. Tests with made-up answers; a copy with another home and port, never the running app.

### Phase 2: EditKaro
4. `viewers.py`, `python run.py viewers <project>`: asks PostKaro (`stats --json --curves`), finds the project, checks that the uploaded video is as long as the finished file (within a second; else "this is not the same cut", no lesson).
5. **Every moment gets a number:** the curve at each scene, joke, meme, music piece, large face and the opening, against the curve just around it, so that the normal slow fall doesn't count. A joke shorter than one point of the curve (7 to 9 seconds in these videos)
   shares it with its neighbours: such a point is given to the scene, not to one joke.
6. **Comments with a time:** which moment they mean, how many. The texts are read by Claude for this one answer and not stored; no names.
7. **What is said:** three best and three weakest moments, the opening's loss, against videos of the same length, with the number of viewers beside it. On the watch page as a line under the player, and in `viewers.md`.
8. **What is learned:** findings of a new kind `viewers` in `library.db`. Below 200 engaged views nothing is learned (a first guess: when enough videos are there, split the numbers of one video in two halves and see from where on they agree). A pattern needs three videos.
   It is offered in one sentence through `learn --rules`. His own words and rules are stronger.
9. The editor's input for the next gaming video gets at most five lines "WHAT YOUR VIEWERS DID", only confirmed patterns.

## Tests
- PostKaro: its own test run, with an answer of 100 points, an empty one, a refused one.
- EditKaro: `tests/test_viewers.py` with a made-up Ramayan video: a bump at a joke, a fall at a quiet part, two jokes in one point, another cut, too few viewers, no name anywhere in what is stored.
- On a real one: the first stream video that is seven days online.

## Docs to update
PostKaro: README, its how-it-works page. EditKaro: `docs/usage.md`, `docs/test.md`, the studio and polish skills, CLAUDE.md, CHANGELOG.md.

## Cost and risk
- One small request for each video and reading; nearly no Claude usage (code does the counting).
- The channels are young: for some weeks the honest answer can be "too few to tell". EK-045's replay curves of popular videos cover that time.
- A bump shows that people went back, not why: they may also have missed a word. So single moments are shown, and only patterns are learned.

## Changes while building
