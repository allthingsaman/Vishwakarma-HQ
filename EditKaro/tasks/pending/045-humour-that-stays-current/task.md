# EK-045: Humour that stays current in gaming videos

- **Status:** approved
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (four phases, one window each)
- **Asked:** 28 Dec 2026, in the chat, after the first eight stream videos were finished
- **Approved:** 28 Dec 2026: "I am approving all the tasks from 45 to 48, and also a share 004 as well"
- **Spec:** [spec.md](spec.md)

## What you want
- "To be creative with memes and what's trending and to be humorous and keep updating yourself with latest trend and latest humor."
- For gaming videos: "editing is the most important, because you have to be a best editor out there ... an intelligent editor and updated with trending
  things and humor". Your film reviews stay as they are: there you say what you want yourself.
- "Learning from real views." What **your own** viewers do is its own task, because PostKaro has to read it:
  [SH-004](../../../../shared/tasks/pending/004-learn-from-real-viewers/task.md). What viewers of **other popular gaming videos** do is in here.

## Why
- EditKaro finds new meme files once a week. It does not know what people are joking about now: phrases, ways of telling a joke, news of the game.
- What I know by myself ends in October 2026. Everything newer has to be looked up, every time.
- The music is small: your eight videos used all 59 pieces, and 56 of them are in more than one video.
- The monthly watching of a good gaming channel is built but has never run, and only one channel is on its list.

## How it will work
1. **What India laughs about now.** Before a stream is edited, EditKaro looks at the newest gaming videos, at what their viewers write, at the sounds
   played most and at the news of your game. Out comes a short list: the words, how the joke is used, where it was seen, and whether it is rising or already old. A
   joke counts only when it was seen in two places.
2. **Better written jokes.** For every written joke I write three different ones. A fresh helper who doesn't know my favourite picks one, or says "none is
   funny", and then none is used. The jokes you praised ("Kanoon se upar", the biker, the blood group report) become the examples to learn from.
3. **What real viewers replay.** For popular videos YouTube shows which seconds people watched again, and many viewers write the time of their
   favourite moment. EditKaro reads both for good gaming videos and learns which kind of joke people really go back to.
4. **More music.** From 59 to at least 150 pieces, so your videos stop sharing the same tunes.

**A trend is never forced in.** It is used only when the moment really fits; a video without a single trend is fine. There is no number to reach.

## Done when
- `python run.py fun --now` shows the list with at least 15 things, each with how it is used, where it was seen and since when, and says which are already old.
- One of your streams is edited with it, and the storyboard says at each trend why it fits there.
- You get a page with 15 moments from your finished videos: the old joke and the new one, without saying which is which. You pick. The new ones win more
  often, or we change the way again before it stays.
- The library has at least 150 pieces of music, each with its source.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
settings.json: `"fun_now": false` (no list of trends), `"joke_versions": 1` (jokes written as today), `"fun_replays": false`. The new music stays; it harms nothing.

## Not in this task
- Your own viewers' numbers: SH-004.
- Trends for film reviews and other talking videos.
- Trends for thumbnails: Gravity has its own.

## Result
