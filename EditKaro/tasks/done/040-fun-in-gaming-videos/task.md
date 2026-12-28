# EK-040: Gaming videos that are fun (teaser, beep, memes, emojis, sounds)

- **Status:** done (26 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (four phases: learn, collect, place, check)
- **Asked:** 26 Dec 2026, before the first list of streams becomes videos
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
- "It should follow my way of editing. Like it start with a teaser, then beep, then the main video starts."
- "In main video you have to follow the sound effect, the fun emojis, and all the things that those gaming YouTubers do to make their videos like in funny
  way. For example ... the duck appears with quack sound kind of thing." Memes that are popular in India.
- "Its main goal should be to be as much entertaining as it can be."
- 10 to 15 minutes, by what the stream has: little happens = 10; more than 15 minutes of good moments = still 15, "because a lengthy video people don't
  watch".
- "First you will learn, then you will edit."

## Why
The first 10-minute draft from a stream had three place cards and seven moves to his face, and **no sound effect, no emoji and no meme**. EditKaro's page
about gaming videos ([EK-030](../../done/030-stream-to-youtube-video/task.md)) measured the cuts and the face, never the fun.

## How it will work
1. **Learn:** the videos of the gaming channels you named are watched for every meme, emoji, sound and joke caption: what happened just before it, how
   long it stays, how loud, how many in a minute. YouTube also shows which seconds people replay the most: those are looked at first.
2. **Collect:** a shelf of memes and sounds that people in India know, sorted by feeling (fail, shock, win, fear, "what did he say"), each with its
   source. Your own memes come first.
3. **Place:** on the right moment, a beat after it happens, never over your best line. Each one is on the list you see, with a button to take it out.
4. **Check:** a helper that knows nothing about the edit watches it as a viewer: where is it boring, which joke doesn't land? That is repaired first.

## Done when
- A stream becomes a video that opens with a teaser (black and white, "COMING UP"), then the TV beep, then the main video.
- Its length is between 10 and 15 minutes and chosen by what happens in the stream, with the reason in one line.
- Memes, emojis and sounds a minute are inside what was measured on the channels you named; the same one never twice in a video, except as a running joke.
- None covers something you say or the game's important words; every one can be taken out alone.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## What I need from you
Nothing. If you have memes you love, put them in a folder and give the path.

## Good to know
Many memes are short pieces of films and shows. Channels use them all the time, but a claim on YouTube is possible. EditKaro writes down where each one
is from, so it is easy to swap.

## The way back
`"gaming_fun": false` (or "no memes in this one"): gaming videos as today. `"gaming_fun": "light"`: sounds and emojis, no meme clips.

## Not in this task
Memes in film reviews (they follow their own style card). Making new memes with an AI picture model. The numbers of a style card for gaming
([EK-037](../../done/037-style-of-other-kinds/task.md)): both use the same look at the videos.

## Result
Built on 26 December 2026, on `develop` (e3b57b3 to 6b24eda), in four phases. Tried on a real stream of yours, from the link to a saved video.

1. **First it learned.** Eight videos of popular Hindi gaming channels were watched second by second: how many memes, jokes, sounds and large faces a minute, and on
   which second. The numbers and eleven rules are in EditKaro's `docs/knowledge/gaming.md`, "The fun".
2. **The fun** (`fun.py`, polish.json `"fun"`): memes, written jokes, his words one by one, emojis, a grey frozen picture, a cut to black, sounds. A meme that fills the picture or
   talks **stops the game while it plays,** so it never covers a word.
3. **A shelf** of 115 things on this computer (`python run.py fun`), each with its source and with what is said in it. Your own folder comes first (settings `"fun_folder"`).
4. **10 to 15 minutes** when you name no length (`stream`, `--to 10-15`), never more.
5. **A stranger watches it** (the `editkaro-viewer` helper): it never saw the plan, says where it would leave and which joke doesn't land. At most two rounds.

**The trial:** 1 h 36 min of stream became **11 min 44 s**: a black-and-white teaser with "COMING UP" (10 seconds), your TV beep, 20 scenes in the order they happened, 15 funny
things (1.3 a minute), your face large six times, "Attempt 2" and "Attempt 4", and a running joke that turns around at the very end.
- The stranger gave it 6.0, then 6.5 of 10. What it asked for the second time is done too (four quiet stretches out, two jokes moved, another last line); nobody rated it after that.
- The quality check: nothing to fix. Loudness -14.2, the memes about as loud as your voice.

**Decided for him while he was away** (say it, and it changes):
- No fun in the teaser: none of the eight videos did that.
- Up to 0.8 memes a minute, more than in the eight videos (0.3 at most), because you want it as funny as it can be.
- No meme with a politician, a child, religion or a tragedy, none with another site's mark on it.
- The memes come from films and shows: a claim on YouTube is possible. Every one is in `polish/fun-credits.md` with its source, and each can be taken out alone.
- Your logo is not in the trial: it would cover the game's stars at the top right.
- Not built: showing a fail again slower (none of the eight did it), and a warning about songs (YouTube has already silenced them in your streams).

**Tests:** `tests/test_fun.py`, new ones in `test_face_moves.py`, `test_gaming_views.py`, `test_gaming_cut.py`.

**To check:** [ ] watch the trial. Which joke is not yours? Say "without U7", or "never this one again".
