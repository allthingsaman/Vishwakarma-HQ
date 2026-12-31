# EK-052: a stream video's teaser shows its biggest moments, and its jokes are understood and as many as before

- **Status:** waiting for yes
- **Project:** EditKaro
- **Kind:** fix
- **Size:** one window
- **Asked:** 31 Dec 2026, in the chat: your review of the video made in the night of 30 to 31 December
- **Approved:**
- **Spec:** [spec.md](spec.md)

## What you want
- "The trailer you have made lack the hook movement ... you could choose better hook than that."
  - The first line "doesn't clearly hearable. So you could use words there, like if any best dialogue come from my side, you can use words there as well."
  - "You could choose where the building is falling. That would be better than that where I am saying kya scene hai yaar."
  - Where the phone blows up: "you could use that scene, and my reaction was there also good. But you pick just a random me sitting on bench."
  - "This is for only stream videos ... for last ... review, you have made it pretty good teaser with the hook. So I would say there your selection is top notch, but here it is lacking."
- A joke you did not get: your name and "Adha sahi hai bhai": "I didn't get the context."
- "Some of the joke were not up to the mark. And also ... you have uses less number of jokes, like as comparing of our other video ... I really liked your previous videos, but that I would not say exactly at the same level."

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
