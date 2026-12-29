# Spec EK-045: Humour that stays current in gaming videos

- **Written:** 28 Dec 2026
- **Research last checked:** 30 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: the replay curve and the comments through yt-dlp, Gemini's free hours, the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (28 Dec 2026)
Names of channels and sites: `private/names.md` here (git ignores it) and `fun/sources.json` on the owner's computer.

- **Replay curves can be read (tried).** yt-dlp gives a public video's "most replayed" curve (`heatmap`, 100 points) without a login. Of the 24 gaming videos
  Gemini watched for EK-041, 12 have one. The videos without one were mostly the newest or had fewer views; YouTube states no limit, third parties say about 50,000 views.
- **First look at them (a hint, no proof).** 485 added things in those 12 videos, each compared with the curve just around it (1.00 = like its surroundings): a meme sound
  1.50 (±0.15, 41 of them), written jokes 1.27 (±0.10, 64), a full-screen meme 1.21 (±0.09, 49), a look 1.15 (±0.07, 107). By moment: a fail 1.51 (±0.29, 14), a roast 1.34 (±0.11, 37),
  money jokes 1.04 (±0.08, 57). It shows what goes together, not what causes it: editors add things where it is funny already. The curve's points are 4 to 8 seconds wide.
- **Comments with a time in them (tried).** The 150 top comments of a video are read in 6 to 8 seconds; 22 and 67 of them named a time, several the same second.
- **Trend lists on the web.** Year-end lists name the memes but mostly not how they are used. One weekly list is fast, but gives titles only, and Tamil ones. They are
  context, not a source by themselves.
- **Google's daily searches for India** (a public feed, no key, read today): names from news, cricket and politics, hardly any humour. Good only for news about a game. The official
  [Trends API](https://developers.google.com/search/apis/trends) is still for invited testers.
- **YouTube's own chart** (`mostPopular`) follows the music, films and gaming charts [since July 2025](https://developers.google.com/youtube/v3/revision_history); it needs a key EditKaro doesn't have. The channel list does the same job.
- **Can a model judge what is funny?** Two studies say: only modestly ([picking the funniest of ten](https://arxiv.org/html/2604.08757v1)), and models like what is new while people like what they
  know from their own life ([Oogiri study](https://arxiv.org/pdf/2511.09133)). Read as summaries only: read them at step 0. So the judge of phase 2 throws out weak jokes; it proves nothing. The owner's pick and real
  viewers do.

### The code today
- `editkaro/funfresh.py`: `fresh()` once in 7 days, started by `beside()` only from a stream's steps; `wanted_now()` (Gemini on the newest videos, every 30 days) has never run
  (`fresh.json`: `"watched": null`); `sources.json` holds one channel under `"watch"`.
- `editkaro/funlearn.py`: `watch(video)` lists what an editor added, with time, words and moment; 24 results on disk.
- `editkaro/fun.py`: `_lines_free()` writes the editor's input (the moments table from `data/fun_moments.json`, the shelf); nothing in it says what is current.
- `editkaro/funlib.py`: `in_order()` offers what his last three videos used later. For music that can't work: the shelf is smaller than three videos need.
- `.claude/agents/editkaro-viewer.md`: judges the finished video; nobody compares jokes before they are built.

### The evidence
- `library.db`, tables `fun_things` (585 memes and sounds, 59 pieces of music) and `fun_uses`. In the eight finished videos: 132 of 349 full-screen memes used, 10 of them twice or
  more; 59 of 59 pieces of music used, 56 twice or more.

## The plan
One phase per window, a commit after every step.

### Phase 1: what India laughs about now
1. `sources.json`: `"watch"` grows to about ten channels (those of EK-041's phase 1), the newest three videos of each, not older than 21 days.
2. `funnow.py`, the part code does: Gemini's lists of those videos (each video watched once, ever), phrases that several different viewers write under them (counted; no name is kept), the sound list's
   climbers since the last look, the India feed's lines that name a game. -> `fun/now-input.txt`.
3. A helper `editkaro-trend-scout` (Read, Write, WebSearch, WebFetch) reads it, searches for what is unclear and for news of the stream's game, and writes `fun/now.json`: `words`, `how`
   (set-up, then the joke), `kind` (phrase, format, sound, news), `seen` (at least two independent places), `since`, `state` (rising, everywhere, old), `moments` (names of the table), `item` (when the shelf has it).
4. Code checks it: two places, the links open, nothing older than 60 days is "rising". An entry nobody sees again for 30 days becomes "old".
5. `python run.py fun --now` shows it. The code's part runs once a week in any EditKaro session (`"fun_now_days": 7`); the helper only before a stream's edit.
6. `_lines_free()` gets the block "WHAT PEOPLE LAUGH ABOUT NOW": at most 20 lines, those that fit this game first, and the sentence "only where the moment fits; none is fine; an old one is never
   told as if it were new". The storyboard says at each used one why it fits.

### Phase 2: better written jokes
7. `fun/loved.json` (private): the jokes he praised or refused, with the moment and why, started from his reviews of 27 Dec; notes from the watch page that praise or refuse a joke are added.
8. For every written joke (joke, freeze, black, endcard, title) polish.json may hold `"versions"`: three with a different idea each, not three wordings of one. `"joke_versions": 3`.
9. A helper `editkaro-joke-judge`, fresh, for a whole video at once: the words before and after, the picture, the versions in mixed order. It picks one or "none", with a reason. "None": the moment
   stays without a joke, or one more try. Checked with ten of his praised jokes among made-up weak ones: it must keep at least eight.

### Phase 3: what real viewers replay
10. `funreplay.py`: curves and timed comments of the watched videos (older than about a month); each added thing gets a number against its surroundings; kept in `library.db` (`replays`). Slowly, like downloads.
11. About 60 more popular Hindi gaming videos, a few each week, so that every kind of moment has at least 30 examples.
12. The moments table shows it only where the difference is clearly larger than its error: "viewers go back to this". It orders the choices; it never forbids one.

### Phase 4: more music
13. At least 90 new pieces from the free libraries of EK-041, with the moods that are thinnest first, each with its source and credit line, cut at quiet places as today.

### The proof
14. 15 moments of the finished videos with a new joke beside the old one, unmarked, on the studio's A/B page. Then one waiting stream, at the owner's word.

## Tests
- `tests/test_funnow.py`, `tests/test_funreplay.py`, additions to `tests/test_fun*.py`, with made-up Ramayan lines: two places needed, old ones never "rising", viewers' names never written, the numbers against a made-up
  curve, "none" leaves no joke, each switch gives today's input letter by letter.
- No test goes online or opens the real `library.db`.

## Docs to update
`docs/knowledge/gaming.md`, `docs/usage.md`, `docs/test.md`, the polish and edit-video skills, CLAUDE.md, CHANGELOG.md, README (one line).

## Cost and risk
- EK-041 was as large and took one day. The scout reads the web: two helpers that read four or five pages each today used about 30,000 and 74,000 tokens. Measure it, and tell him.
- Gemini's free day (7.5 hours of video a key) holds the 30 new videos of a look. When it is busy, the look goes on with what it has.
- The largest risk is a trend that is already stale or used wrongly: worse than none. That is why two places, a state and "none is fine" are in the plan.
- What EditKaro never adds by itself stays as it is (`docs/knowledge/gaming.md`).

## Changes while building
(research last checked: 30 December 2026)
1. **One helper instead of two:** the one that looks up the trends also finds the clips of the month (EK-049's helper is gone). It gets what code saw and names it by its number, so addresses and days can't be invented.
2. **A guess waits.** Where the helper only concluded how a thing is used, the editor doesn't get it. A wrong use is worse than none.
3. **Viewers' comments are a second place, not the source:** of 20 lines about five are jokes, the rest are wishes.
4. **The judge throws out, it doesn't crown.** A study of 2026 let five large models choose the best of ten jokes: hardly better than guessing. So it gets the easier work, in mixed order, and is never told what you like.
5. **The three ideas stand in the joke's own entry.** Each must be one that can be built, before the judge is asked.
6. **The joke page: both clips are built new,** also the old one. In the finished video it has music and other jokes around it, which would give it away. Whether the video stops, how long and in grey belongs to the moment and is the same on both sides.
7. **"Clear" is stricter than planned:** a kind of moment must stand above the rest of its video *and* above everything else that editors add, by three times the error, in 30 places and 10 videos. With the planned rule 12 of 18 kinds would have been marked, and a mark on nearly everything orders nothing.
8. **The curve first, watching second:** a new video is only looked at when it has a curve.
9. **A copy of a piece of music is known by how its notes move:** copies 0.70 to 0.99, different pieces at most 0.41, the line is 0.5.
10. **Three opinions on a piece's mood:** its maker's words, its title, and a model that listens. Where maker and model disagree, the piece stays out.
11. **Repaired on the way:** after a clean-up the watch page found the wrong second (now within 0.02 s); a long answer on the drawn report card ran into its label; five files could not be read by the oldest Python we promise.
