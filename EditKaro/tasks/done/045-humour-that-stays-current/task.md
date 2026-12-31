# EK-045: Humour that stays current in gaming videos

- **Status:** done (31 Dec 2026)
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
Built in the night of 29 to 30 December 2026, on `develop`, all four phases. The first stream edited with it was made in the night of 30 to 31 December and once more with EK-052 on 31 December. You watched it: "better than the previous one ... good, acceptable, and I will post it". So the task is closed.

**1. What people laugh about now** (`python run.py fun --now`)
- The first list has 27 things: 17 for the editor (4 rising, 13 everywhere), 1 old by now, 9 that wait because their use was only guessed. Each says how it is used, where it was seen and since when.
- Once a week code looks at new videos of ten channels, what several viewers write (no names kept), what editors put in and which sounds climb. Before a stream one helper looks up the rest, 14 pages at most. Code opens every page itself and takes the date from the page.
- A trend is used only where the moment fits, and the storyboard says why. None is fine.
- 7 clips people use now came into the library. 5 were turned down (a whole trailer, a notice card, two with people who may be children ...), 6 were not found and are searched again.

**2. Three ideas for every written joke**
- A fresh judge who never met the writer takes one, or none. In a check with 18 moments it did what was expected every time: it took the praised ones and threw out all nine weak ones. That check was easy: it shows that the obvious is thrown out, not that a machine knows what is funny.
- What you praise on the watch page is kept in your words (`fun --loved`). There are only two jokes you ever praised by name, so "eight of ten" could not be measured.
- **The page with 15 moments is ready:** each one twice, with the old and a new joke, unmarked. Your picks decide whether the new way stays.
- **Your picks (30 December 2026): a draw.** The new joke was better 3 times, the old one 3 times, both fine 9 times, both weak never. Your words: "all of are like both fine is the most good answer for all of them". So the new way did not
  win, and by the rule above it is not proved. **Your decision the same day: it stays on** ("you should keep that if you have made it"). Its next test is the first stream edited with it.

**3. What viewers watch again** (`fun --replays`)
- Read from the public "most replayed" curves of 34 good gaming videos of other people (993 places). Clear so far is one thing: a meme that fills the picture (67, everything else the editors add stands at 59, an ordinary second at 50). "Angry", "sad about nothing" and "a fail" may follow; four videos more every week.
- The editor is told only what is clear. It forbids nothing.

**4. Music**
- 186 pieces instead of 59, by eleven makers instead of one, each with its source, its licence and its maker's line. All may be used in a video that earns money.
- The pieces your videos had least often are offered first; before, the same ones wore out (each was in 2.8 of the eight videos on average).
- A new piece is checked by its sound: does it play, is it there already, does somebody sing in it. Nobody has listened yet: `library --memes --open`, then "Music". One away: "never use <its name> again".
- No comedy tabla and no shehnai was found with a clear free licence. No devotional music: the people who sing in those recordings were not asked.

**Tests:** the whole suite, 30 December 2026: 110 files, 2,639 tests, none failed, 1 skipped (393 s).

**The way back** stands above; for the music's order and check: `"music_new_first": false`.
