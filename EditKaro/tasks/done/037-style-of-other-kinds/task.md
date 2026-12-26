# EK-037: Learn how gaming and podcast channels you like edit

- **Status:** approved, building
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (three phases, one window each)
- **Asked:** 25 Nov 2026 (EditKaro's `docs/future-enhancements.md`, section 1), again 26 Dec 2026 in the list of what to improve
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
You give 2 or 3 links of gaming videos whose editing you like, and 2 or 3 of podcasts. EditKaro measures how they are edited, shows you the numbers in
one table, and after your yes edits your videos of that kind more like that.
- **Gaming:** when the webcam grows, how large, how long, how often, and what happened just before (a scream, a laugh, a fail). When the game comes
  closer. Text. Sounds.
- **Podcast:** how long one view stays, how often the person who listens is shown, how often both are side by side, how soon the picture follows the voice.

## Why
The style card (how your favourite channels edit) knows movie reviews only. Gaming follows numbers measured once by hand from eight videos
([EK-030](../../done/030-stream-to-youtube-video/task.md)); the podcast follows numbers chosen by Claude. Neither is learned from videos **you** chose.

## Done when
- `python run.py style gaming --add "<link>"` takes a single video, not only a whole channel.
- A made-up gaming video with known movements gives the right numbers back: how many, how large, how long.
- The table has three columns: what EditKaro does now, what these videos do, what would change. Before your yes nothing changes, not one number.
- After your yes to some lines, only those lines change; a line with too few examples says "too few to tell" and stays as it is.
- What you say, your preferences and your settings always come before the card.
- Movie reviews: the card and every edit stay exactly as they are.
- No channel's name is ever in a file that goes to GitHub.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
`"style_by_kind": false`: the numbers of today. Or `python run.py style gaming --override <number> --off` for one line. Without a card, everything is as today.

## What needs you
- Nothing. For gaming, the channels you named on 25 Dec are used. **Podcasts are left out** (26 Dec 2026: "I don't do podcast"): the machine can learn them later, when you
  have links.
- Your yes to the table, line by line if you want.
- A look at one of your own gaming videos made with it.

## Not in this task
Tutorials and news (the same machine can learn them later; say so when you have links). New kinds of effects: the card changes how much and how often,
it doesn't invent something EditKaro can't do yet. Copying one certain moment: that is `refclip`.

## Result
Built on 26 December 2026 (branch `ek-037`): gaming. **Podcasts are left out,** as you said ("I don't do podcast"); the place where another kind goes is ready.

1. `style gaming --add "<link>"` takes one video (a channel or a file on the computer too).
2. **Measured by code, picture by picture.** Checked on a piece of a real recording with 12 known movements put into it: all 12 found, each with the right kind (jump, glide, creep), none too
   many; the size right within 3 % on average (one single movement up to 13 % off), 3 of 3 closer games, 2 of 2 black cuts, 1 of 1 frozen picture. The made-up video in the tests: every number within 10 %.
3. **The table** with three columns; before a yes not one number changes. A yes counts for videos begun after it.
4. **Checked on two real learning videos** (small copies of 240 lines, so only a hint). In one (11 minutes) code had found 16 "the game comes closer" that were the game's own camera.
   Fixed: his webcam must move with the picture. After it: none in the stretch looked at again. In the other (17 minutes) 16 large faces, the first nine looked at one by one: eight right, one
   wrong (he was never larger; fixed too). 1.25 to 1.7 times as large, 2.8 seconds long in the middle: as the numbers once measured by hand.
5. **Still open:** the real numbers. YouTube refused downloads that night, so no card was made from real videos yet, and the eight videos of EK-030 were not measured again. Nothing in your edits
   changed.

**Decided for him while he was away** (say it, and it changes):
1. The limits: his face at most 45 % of the picture's height, 0.5 to 6 times a minute, 0.8 to 5 s, the game at most 1.6 times closer; the table says when a number was held.
2. `ALL_PER_MIN` (all the fun together in a minute) is not changed by a card, only memes, jokes, freezes and black cuts each; a meme with a length of its own plays whole.
3. The big face in the middle keeps its 3 seconds; only glides and jumps follow "how long it stays".
4. A smile he has a rule for ("always large") is offered even when the card's number for the whole video is reached: his rule is stronger. Never more in one minute than before.
5. The helper's words with a link or a name in them are left out of the card by code. `styles/gaming/style.json` would go to GitHub only when he commits it (numbers only).
6. A file on this computer can be added (`--add <path>`), because YouTube refused; his files are measured where they are and never deleted.
7. `develop` was joined into this branch by me, because EK-035 touches the same lines of `gameviews.py`.
