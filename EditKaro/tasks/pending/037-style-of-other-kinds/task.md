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
