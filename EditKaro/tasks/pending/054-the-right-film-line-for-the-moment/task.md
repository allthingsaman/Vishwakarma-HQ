# EK-054: the right film line for the moment, also when it is not in the library yet

- **Status:** waiting for yes
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (two phases, one window each)
- **Asked:** 1 Jan 2027, in the chat: your review of the video made again for EK-053
- **Approved:**
- **Spec:** [spec.md](spec.md)

## What you want
- "The jokes were better than previous one, but ... still we can do better." The fun mark of 6.5 "is not above 9 ... and that's right, it should be above 9."
- You named two moments and the film clip you would have put at each (which films: `private/notes.md`): the three of you staring with big eyes when she comes in, and all of you rushing to the door when she changes.
  "Similarly, there are lots of funny clips which I can think of."
- "You have to think on a broader way. Like, if you think that this thing can be funny, then you have to search for what makes this thing funnier than what is currently is, and what clips here we can put. Then you can query
  the internet like you do for my movie reviews channel, but then ... it's like searching a pin in the desert, so it would be hard. So we have to find a way to handle these kind of thing."
- "In future I want my complete editing, what I do right now, is handled by EditKaro."
- "I want to present this video as 18 plus, so there should be 18 plus jokes ... its content will be amplified if we put this kind of jokes." Most of your viewers are around 24.
- The new video is shorter than the one before, "and that's why it feels so fast".

## Why
Looked up on 1 Jan 2027:
- **The editor can only choose what is in the library.** It holds 440 clips. Neither of your two was in it, so nobody could have picked them, however well they fit.
- **The idea is the hard part, not the search.** Tried the same day: searched by the words said in them, both of your clips came up in the first results, as short clips of 10 to 18 seconds. Searched by a description of
  the scene, one of them did not come up at all. So it is no pin in the desert once somebody knows the line.
- **Nobody is asked for the line.** The editor is shown the library and asked "which of these fits?". It is never asked the question you ask yourself: "which line from a film would a friend shout here?"
- **A well-known clip alone is not funny** (EK-053: strangers laughed at 8 of 126). Your two are a different kind: the line says exactly what is seen on the screen at that second. That is the kind to look for.
- **"Adult" is only on or off.** A video you call 18+ gets the same amount of such jokes as one that merely has a flirt in it.

## Done when
**Phase 1: the line first, then the clip**
- **For every funny moment somebody is asked for film lines, without seeing the library:** what is seen and said at that second goes in, and up to three lines come back, each with the film, who says it, the words, and why
  it says what is on the screen. "None fits" is a good answer.
- **Code fetches each line by its words,** listens whether these words are really said in what it found, cuts the clip to them, and keeps it in the library with the kind of moment it fits. Not found = said plainly; the
  moment keeps its next best idea. Nothing is guessed.
- **A clip you name is taken at once and remembered:** "2:40: <film>, <the line>" in the chat or on the watch page puts it there, and the library keeps it with that kind of moment, marked as your pick. The next video with
  such a moment is offered it first.
- **"This video is 18+":** then every flirty moment is looked at for an adult joke or clip, bolder than today, and the check counts them. Your three limits stay as they are.
- **The proof, on the video of EK-053:** a fresh helper that was never told your two examples names lines for those two moments and for all others. You get the list. Done when you say of most moments "yes, one of these
  I would have picked", and strangers laugh at such clips clearly more often than at the clips of before (8 of 126).

**Phase 2: a book of film lines, sorted by the moment they fit**
- **A book of the lines people quote most,** from the comedy films and shows of the last 25 years (you can add films in one line), each with the kind of moment it fits (staring, can't wait, a lie, greed, thrown out,
  scared, a plan that fails ...). Filled slowly in the background, each clip checked by ear, as the gaming library is filled today.
- **`python run.py fun --book "staring"`** lists what it has for a kind of moment; the editor is shown the book's lines for each moment beside the fresh ideas.
- **That video made again with all of it,** no shorter than its story needs, on the watch page with both marks.
- EditKaro's tests pass, with new tests for each point (made-up examples).

## The way back
- Settings: `"film_lines": false` = the editor chooses from the library alone, as today. `"adult_humour": true` instead of `"18+"` = as today. Clips fetched stay in the library; `library --memes --remove` takes them out.
- Only videos begun after the build follow it.

## Not in this task
- Film reviews and other kinds of video: unchanged.
- Songs and music: the library has its own way for them (EK-041).
- Thumbnails (on hold).

## Result
