# EK-034: The list of a long stream in about half the time

- **Status:** approved, building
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
<Filled when done: what was built, where, and what to check.>
