# EK-033: Unclear words: you listen once, and it is right everywhere

- **Status:** approved, building
- **Project:** EditKaro
- **Kind:** feature
- **Size:** medium (two phases, one window for both when all goes well)
- **Asked:** 26 Dec 2026, when you asked what could still be better. This is one of Claude's proposals
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
Where your speech is unclear, or a character of the game talks, EditKaro writes wrong words. You said of the stream: "the voice is very
unclear, so I would not blame you for that". So: a short list of those words, each with a play button and a box. You listen, you correct once, and it
is right in the whole video.

## Why
In the 10-minute video made from your stream, EditKaro was unsure about 251 of 1,334 words. Nobody wants to check 251 words, and many of them are
right anyway. Today they go into the captions without a word to you.

## How it will work
1. EditKaro listens to the unsure places a second time, with another model. Where both hear the same, nothing is asked. A name it already knows from
   the video is put right by itself, and told in one line.
2. **What is left is a short list, 8 at most.** First the words that many people will read: titles, pop-ups, names, the first lines. The same word
   heard five times is one question.
3. A page opens, one row for each:

| On the row | What it does |
|---|---|
| Play | you hear the line, with a second before and after |
| Two buttons | what EditKaro thinks it could be |
| A box | you write it yourself |
| "Leave it" | it stays as it is |
| "Not me" | the game is talking: these words stay out of the captions |

4. One click on Send. The captions, the transcript, the pop-ups and the texts for YouTube all use your words.
5. **Names are remembered.** Correct the name of a game's character once, and the next video of that game has it right. You see it in one line and can
   undo it.

You can also answer in the chat, or not at all: then everything stays as it was heard, and the edit goes on.

## Done when
- On your stream's 10-minute video the list has 8 rows or fewer, and at least 6 of them are words that really are wrong or unclear.
- One corrected word is changed in the captions, the transcript, the pop-ups and the posting texts, and it stays changed when the edit is built again.
- A word with "nahin" in it is never changed by itself.
- A second video of the same game uses the names you corrected, and says so.
- You are asked once, never twice for the same word.
- A video with a clear voice gives no list at all.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## What I need from you
Five minutes with the first list, on your stream's video. Only you know what you really said.

## The way back
`"ask_unclear_words": 0` (or "no questions about words"): as today. The words as first heard are always kept.

## Not in this task
Reading all captions with you. Captions for everything the game says. A better model for the whole recording (that is EK-034). Teaching the model your
voice.

## Result
<Filled when done: what was built, where, and what to check.>
