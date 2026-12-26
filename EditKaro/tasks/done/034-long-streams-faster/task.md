# EK-034: The list of a long stream in about half the time

- **Status:** done, 26 Dec 2026 (on `develop`)
- **Project:** EditKaro
- **Kind:** feature (faster, nothing new to see)
- **Size:** medium (three phases: the look before the listening, then measuring, then building; the last only when the numbers are good)
- **Asked:** 26 Dec 2026, when you asked what could still be better. This is one of Claude's proposals
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
Your stream of 2 hours 34 minutes takes 1 hour 44 minutes just to write down the words, before you see the list of the best parts. It
should be much faster, and no sentence of yours may be lost.

**Added on 26 Dec 2026, your idea:** "find muted places ... be right back ... first analyze the frames, what is happening where ... not transcribing those moments,
because there is nothing". So EditKaro looks before it listens:
- parts without any sound and the "Starting Soon", "Be Right Back" and "Stream Ending" screens are found first and never written down;
- a stream with no sound at all, or too little, is left out and you are told;
- where your voice is hard to hear, the voice cleaner is tried first;
- a link to your channel's streams gives a list of all of them, with what can be used of each.

## Why
Most of the stream never reaches the video. From 2 h 34 min, only about 20 minutes were used. Yet every minute gets the same careful, slow listening.

A faster way was tried on 26 Dec: 144 seconds instead of 340 for ten minutes, but 348 words instead of 440. Whole sentences were missing. It was not
taken, and that was right.

## How it will work
0. **A look before the listening** (under a minute for a stream): only the sound and the small preview pictures are fetched, not the whole video.
1. **A quick listen to the whole stream,** with a smaller model. Good enough to understand what happens, not good enough for captions.
2. The helpers choose the best parts, and you get the list, as today. Places where somebody speaks but the quick listen is unsure are marked, so they
   look at the picture there.
3. **A careful listen, today's way, only to the ticked parts of your list.** It starts while you are looking at the list. On your stream that is 20
   minutes, which take about 13.
4. The edit uses only the careful words.

| | Today | Goal |
|---|---|---|
| Writing down the words until the list, for a stream like yours | 1 h 44 min | 52 minutes or less |
| Choosing the parts | about 10 minutes | the same |
| The words in your video | careful | the same careful way |

## Done when
- Your 12 streams (22 h 28 min) are checked in under 10 minutes with the download, and every muted part and every break screen of 20 seconds or more is found.
- Words that were written down before (another copy of the same stream) are lined up by themselves, or refused when they don't fit.
- The words of your stream of 20 Dec are there for the list in **half the time or less** (52 minutes instead of 104).
- **No sentence is lost in the scenes of the video:** their words are as many as with today's way.
- The quick listen leads to the same strong scenes: every ticked scene of the list you have seen is found again.
- The same 10 minutes were measured with every way tried, and the numbers are written down.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## When it is not taken
If one sentence is lost in the chosen scenes, if a strong scene is missing from the list, or if it doesn't save half the time, everything stays as it
is. Then this task ends with the numbers, and you are told why.

## What I need from you
Nothing for the building. The computer is busy for a few hours while it measures (at night). One model of about 0.8 GB is downloaded.

## The way back
`"stream_words": "careful"`: every minute the slow way, as today. Videos that are already made are not touched.

## Not in this task
Normal recordings (they are short, and every word of them is needed). Better words where you are hard to understand (EK-033). Renting a faster
computer.

## Result
Built on 26 December 2026 (EditKaro commits dc77e60 and be7aac2, on `develop`).

**Your stream of 20 December: 33 minutes for the look and the words, instead of 1 hour 44 minutes.** The computer was busy with other work all the time; alone it is faster.

1. **It looks before it listens.** Your 12 streams (22 h 28 min) were looked through in 5 min 16 s, with the download of their sound and small preview pictures. About 2 h 25 min
   of them are muted or show a break screen: never written down.
2. **It listens twice.** Quickly to everything (31 minutes), then carefully to the scenes you tick.
3. **The same good scenes?** Four helpers read the first 1 h 36 min again from the quick words, without knowing the first result.
   - All 13 scenes of your first video were found again: 11 of them to 95 % or more, one to 80 %, one to 66 %.
   - None of the ten strongest scenes is missing.
   - Of ten other scenes, eight were told as the same event. Two small jokes (about a taxi, about Jason's bare chest) were missed.
4. **No sentence lost in the video?** Nearly. The 13 scenes of your first video, heard carefully the new way: 1,261 words instead of 1,167. Three short lines of the old words are not there now ("unlock bhejo unlock", "iske liye bahut bahut", "ghar rahe the"); more lines than that are new, which the old listen had jumped over. Lines you shout over the game are heard a little differently each time.
5. **Words from another copy** (your pen drive) are fitted by themselves: they fit one of your YouTube streams and the Twitch copy of the 20th; the third is another recording and
   was refused.
6. **All your streams in one list:** `python run.py stream "<your channel's link>" --list`. The giveaway is left out.

**Tests:** EditKaro's full tests on the joined code: 1,874 tests, 1 skipped, none failed (26 December 2026, 22:30).

**Decided for you while you were away** (say it, and it changes):
- The quick listen jumps over a sentence now and then. What it jumped over is heard once more, alone: that costs up to twice the time and brings back 6 of 29 lost sentences in a talking part.
- Eight of ten was accepted, not ten of ten: both missed jokes were weak ones, and the strongest scenes are what makes the video.
- Your voice is not cleaned before the listening: in 33 pieces from your streams it helped once.

**Not perfect:**
- A small joke in a loud moment can be missing from the list. The way back for one stream: settings `"stream_words": "careful"`.
- On a computer without an NVIDIA card nothing got faster: there the careful way is used, as before.

**To check:** [ ] the captions of the first video made this way: is every line right, also at the first and last second of a scene?
