# EK-052: a stream video's teaser shows its biggest moments, and its jokes are understood and as many as before

- **Status:** done (31 Dec 2026)
- **Project:** EditKaro
- **Kind:** fix
- **Size:** one window
- **Asked:** 31 Dec 2026, in the chat: your review of the video made in the night of 30 to 31 December
- **Approved:** 31 Dec 2026, "yes, I approve EK-052", with one wish more (the last point under "What you want")
- **Spec:** [spec.md](spec.md)

## What you want
- "The trailer you have made lack the hook movement ... you could choose better hook than that."
  - The first line "doesn't clearly hearable. So you could use words there, like if any best dialogue come from my side, you can use words there as well."
  - "You could choose where the building is falling. That would be better than that where I am saying kya scene hai yaar."
  - Where the phone blows up: "you could use that scene, and my reaction was there also good. But you pick just a random me sitting on bench."
  - "This is for only stream videos ... for last ... review, you have made it pretty good teaser with the hook. So I would say there your selection is top notch, but here it is lacking."
- A joke you did not get: your name and "Adha sahi hai bhai": "I didn't get the context."
- "Some of the joke were not up to the mark. And also ... you have uses less number of jokes, like as comparing of our other video ... I really liked your previous videos, but that I would not say exactly at the same level."
- **EditKaro's own jokes, always (added with your yes, 31 Dec 2026):** in an earlier video a man on a bike was hit by accident, and EditKaro made a joke of it by itself. "On most of the places, you make jokes yourself by seeing
  the picture and surrounding ... that's a good quality edit karo already have ... And not only for if the joke is less, you should always use your that capability. Maybe by that way you could find a better joke or a funny moment
  or entertaining factor which is like better than the whole jokes I made on the video or the reaction I made on the video."
- About the joke at your name: "a really bad joke because that needs explanation, and that also not for the user because you ... make that joke for me."

## Why
Looked up on 31 Dec 2026 in the video's own files:
- **The teaser is chosen by what you say, not by what is seen.** Its four parts are four spoken lines. For a film review the words are the content, so it works there. In a stream the picture is the content: the part taken
  for the fall is the seconds where you talk about it, and the part for the phone is you on the bench before it happens.
- **A line in the teaser that is hard to hear has no words on screen.** The video itself gets words in such places; the teaser did not.
- **The joke at your name** needs a thought the viewer never had: the hero calls his wife, whose name begins with yours, and the answer on screen means "half of it is right". A fresh judge picked it from three ideas, but
  that judge had read the explanation of the moment. A viewer has only the picture and the sound.
- **Fewer of everything, by count:** this video has 47 pieces of fun (21 written jokes, 13 memes, 7 pieces of music). The eight you liked have 75 to 105 (23 to 38 written jokes, 18 to 24 memes, 16 to 29 pieces of music).
  Nothing in the code sets a lower number. What changed that night: every written joke now gets three ideas and a judge (the new way you approved), and the editor chose about half as many moments. The judge threw
  none out (27 judged, 27 kept), so it is not strict where it should be and the choice of moments got thin where it should not.

## Done when
- **The teaser of a stream video shows the event itself:** each part holds the seconds where the big thing is seen (the fall, the blast, the fail) and your reaction to it when there is one; never only you talking about
  it or waiting for it. A check looks at pictures of each part before the video is built and says what is seen.
- **Words in the teaser:** a line that is hard to hear gets its words on screen, and so does your best line.
- **A joke is judged the way a viewer meets it:** the judge gets the picture and the last words only, never the explanation; "I don't get it" throws the joke out; "none of these" is used when it is true.
- **Jokes from the picture, in every video made to entertain:** the editor goes through the whole video a second time by what is seen, without your words: who is standing there, what happens behind you, what the game itself
  writes, who had bad luck. What it finds stands beside the jokes found by your words, and the better one wins the place, also against your own line. It never waits for the count to be low.
- **A joke is for the viewer:** never one that only you could get.
- **As rich as the ones you liked, without a number as a rule:** after the first pass the editor looks again at every long stretch with nothing in it and either finds the moment or says why there is none. The count is
  told beside the counts of your earlier videos.
- **The video of 30 December is made again with all of this** (its teaser, the joke at your name, the thin stretches) and stands on the watch page for you.
- EditKaro's tests pass, with new ones for what changed.

## The way back
`"stream_teaser": "words"` gives the teaser chosen by lines back; `"joke_stranger": false` the judge as before. The film reviews' teaser is not touched.

## Not in this task
- The teaser of film reviews and other talking videos: you called it top notch; it stays as it is.
- New kinds of jokes or memes.

## Result
- **The opening of a stream video is chosen by what is seen:** the seconds in which something falls, breaks or blows up, with your reaction. A fresh helper looks at pictures of each part before the video is built.
  For a video that is made already: `stream <video> --opening`.
- **Words in the opening:** a line of yours that is hard to hear stands on the picture, and so does your strongest one. Never what somebody in the game says.
- **The joke judge knows only what a viewer knows:** two pictures and the last words heard. "I don't get it" throws a joke out.
- **Jokes from the picture, always:** a helper who hears nothing goes through pictures of the whole video; its finds compete with those from your words, and nobody tells the judge which is which.
- **A second look at the quiet stretches,** and a count beside your earlier videos. No number is a rule.
- **The way back,** one by one: `"stream_teaser": "words"`, `"teaser_words": false`, `"joke_stranger": false`, `"fun_from_picture": false`. With all four set back a stream's project is made letter by letter as before (a test holds
  fingerprints made by the code before it).
- Built in 1499c20 to 9d4bf5b. Tests: the whole suite on 9d4bf5b (31 Dec 2026): 116 files, 2,773 tests, none failed, 1 skipped.
- **The video of 30 December, made again** (31 Dec 2026), as a project of its own; the first version stays as it was. It is 13:10 long and stands on the watch page.
  - The opening (23 seconds) shows three things that happen, with your reaction, and your hard-to-hear line with its words on the picture. The part you asked for (the fall) and the blast with both hands on the head are in it.
  - The joke at your name is out. 13 jokes come from the picture alone, one of them a running joke; the look at the pictures found 29 moments, the judge and two strangers threw the weaker ones out.
  - The count: 67 pieces of fun against 47 before (34 written jokes against 21, 16 memes against 13, 11 pieces of music against 7); the middle of your earlier videos is 80. The longest stretch with nothing in it is 21 seconds (33 before).
  - Two viewers who knew nothing about it gave 7.6 and 7.4 and would both watch to the end. The critic gave 9.4, and 9.9 after the corrections.
  - What the first real run showed: the helper who looks at the pictures and the strict judge work as planned. Small faults found on the way are written down for later (a stop with only a sound is drawn black; the check of the plan takes 74 seconds).
  - Found at the very end: 21 places where a frozen picture stood without any sound (your liked videos have 0 to 5). The jokes got sounds that last; 3 short ones are left. A check for this in EditKaro itself is on the later list.
