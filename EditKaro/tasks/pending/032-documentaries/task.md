# EK-032: Documentaries (your voice, and the pictures tell the story)

- **Status:** approved, building
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (four phases, one window each, and a trial of 3 to 5 minutes)
- **Asked:** 26 Dec 2026
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
- A documentary: "like suppose rising of Ottoman Empire or some history. So that's good if our software is able to do that. I didn't think that in my
  vision."
- Claude's proposal for it: you record only your voice, and EditKaro fills the whole screen from start to end: old paintings and photos, old films,
  maps that move, dates and places.

## Why
EditKaro knows the word "documentary" and can move a photo slowly, but no documentary was ever made with it. Today it refuses a file without a
picture, it counts on your face for every second that has no clip, and it has no map and no line of years.

## How it will work
1. "Make a documentary from this: (your voice recording)". The mistakes are cut as always.
2. **You get the storyboard first**, every second of it planned. Each picture says where it comes from.
3. After your yes, EditKaro searches the old and free sources first (museums, Wikimedia, the Internet Archive), then the usual ones.
4. The edit goes to DaVinci Resolve as always, your voice under it.

| You say | You see |
|---|---|
| "In 1453 Constantinople fell" | a card: the date and the place, then a painting of the siege |
| "From a small state to three continents" | a map: the empire grows, year by year |
| "First this war, ten years later that one" | a line of years that moves along |
| "The palace still stands today" | the palace today, moving slowly |

**A map shows only what a source says.** Every border, road and place on it has its source on the storyboard. Without a source it is not drawn. Old
borders are written as "about 1450", because nobody knows them to the kilometre.

## Done when
- One voice recording and one message give a finished edit without a second of black and without a place that waits for a face.
- Old pictures and films from museums and archives are looked for first, and the names that must be credited are in the text for YouTube.
- A date and place card, a line of years and a moving map exist, each with its source.
- A map with today's India always shows India's own official outline.
- A trial documentary of 3 to 5 minutes is made from start to end, looked at by the critic, and saved for you to watch.
- Your other videos (gaming, film reviews, tutorials, podcasts) are edited exactly as before.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## What I need from you
- Nothing for the voice: on 26 Dec 2026 you said to use your copied voice (as in the demo video) with a story from the Mahabharata. Claude writes the text, 3 to 5
  minutes. The copied voice stays on your computer.
- One look at the map of India before the first video with a map goes online: does it match the official one?
- One look at the trial.

## The way back
A video with your picture stays as it is today. Each new part has a switch: `"voice_only"`, `"history_first"`, `"maps"`. "No maps in this one" is
enough.

## Not in this task
Writing the script, checking everything you say (proof cards do a part of that), a computer voice, and pictures made by AI. A map you can turn and
zoom in 3D. Fights and marches drawn as arrows without a source.

## Result
<Filled when done: what was built, where, and what to check.>
