# EK-040: Gaming videos that are fun (teaser, beep, memes, emojis, sounds)

- **Status:** approved, building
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
<Filled when done: what was built, where, and what to check.>
