# EK-051: In a stream, good gameplay counts too, even when you are quiet

- **Status:** done (29 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window (small)
- **Asked:** 29 Dec 2026, in the chat, after you missed the ambulance chase in the GTA 6 Lucia video
- **Approved:** 29 Dec 2026: "Yes, I am approving EK051 as described and build it tonight after the current pieces."
- **Spec:** [spec.md](spec.md)

## What you want
- "Build this feature for future, so our future streams didn't get cut by that way. It also rate good of the good gaming sequence which worth adding."
- "I think that will be a small logical change in the code. Tell me what will it be, and I will see and will approve that as well."

- Added the same evening: "We have to say good gameplay count too. Because suppose we are playing Ghost of Tsushima, so there a good gameplay can be another action as well. ... you have to find that on your own. Like I don't
  have to tell you every time."
- And: "the good gameplay should also be part of the story. It shouldn't ... break the story flow. ... I mostly edit these kind of the streams in autopilot mode. So I will be not there to review anything. So it will all be
  onto you to decide and make a perfect edit."

## Why the chase was missed
- The helper that rates the scenes reads your words and sees one picture every 12 seconds. A chase in which you say little looks almost empty to it: it got 3 of 5 ("a few good shouts, but long").
- The playing time counts what is said. Of the 100 seconds of the chase only 27 counted.
- It went to the reserve list without a reason, although the video had more than three minutes of room.

## How it will work
1. **It finds good gameplay by itself,** whatever the game: a chase, but also a duel won without a hit, a silent kill, a narrow escape, a clever way through, a boss beaten at last. It asks first what players of this game admire.
2. **It looks closer wherever you play and say little:** a picture every 4 seconds instead of every 12. Loud stretches are named on top (tried on your eight streams: loud and quiet points at 17 of about 530 scenes, the ambulance chase among them).
   Loudness alone would miss a silent kill, so it is only one of the hints.
3. **Every scene is rated twice:** what is said, and how good the gameplay is to watch. The better of the two counts.
4. **It names the best seconds** ("the police car burns"). Those count as playing time and stay in the cut.
5. **The story decides.** A scene comes in for its gameplay only when it does something in this story: the obstacle, the escape, the turn, the payoff. Great play that belongs to another story stays out, with a reason you can read.
6. **On autopilot nobody has to check it:** a fresh helper looks at the chosen scenes in their order, as a stranger. What breaks the flow goes out before anything is cut. The message says in one line what came in, what stayed out, and why.

**What it is not:** no rule that every video must have such a scene, and no number. A long gunfight in the dark where nothing changes still stays out.

## Done when
- The Lucia stream, rated again by helpers who were told nothing: the ambulance chase is chosen, or named with a reason you can read.
- For Lucia, Tsushima, Wukong and GTA 5 episode 1 you get a list of what it found by itself and what would be rated differently. Nothing in those videos is changed.
- A long, boring shootout is still left out.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
settings.json `"gaming_gameplay": false`: scenes are rated as today.

## Not in this task
- The chase in the Lucia video itself: that is put back by hand on 29 Dec 2026.
- The other seven finished videos: they stay as they are.

## Result
- Built (5aade61, cc5636c, 6226019, 9560477, c3adec3): `editkaro/gameplay.py`, settings `"gaming_gameplay"`. Off = every input text, every sum and every list of his eight streams is letter for letter what the old code made (both codes run on the same copies
  of them). On = a stream that was read before opens with the same scenes ticked, all eight.
- Tests: the whole suite on c3adec3 (29 Dec 2026): 106 files, 2549 tests, none failed, 1 skipped.
- **The check on four real streams** (fresh helpers; trial lists on copies, no video was made or changed). All parts of lucia and tsushima were read again, and the half of wukong and of gta5-ep1 with the most quiet play. No scene got a 5, and most are 1 or 2.

| Stream | Good gameplay found (a 4) | Comes in only for it | Good for the words too | Stays out | New trial list |
|---|---|---|---|---|---|
| lucia | 5 | 3, the ambulance chase among them | 1 | 1: it does the same as the scene before it | 22 scenes, 14:53 |
| tsushima | 4 | 3: a ride into a battle, a yard cleared without one hit, a view | 1 | 0 | 22 scenes, 13:27 |
| wukong (half) | 1 | 0 | 1 | 0 | 21 scenes, 13:13 |
| gta5-ep1 (half) | 0 | 0 | 0 | 0 | 22 scenes, 13:14 |

- Of these ten scenes his finished videos had shown four for more than ten seconds.
- **The ambulance chase:** rated 3 in December, on the reserve list, never chosen, no reason written down. Now: words 3, gameplay 4, and the one who chose took it by itself as "the biggest moment: the escape with everybody behind you".
- **The look at the story** (two streams had such scenes): both times the version with them was preferred. For three of the six scenes it said by itself that the story jumps without them. Nothing had to go out. In one stream it also found two holes at other
  scenes; two short scenes that had stayed out close them (53 seconds).
- **Do jokes lose?** Two parts were read once more without the second number. In one nothing was better without it. In the other two scenes had a 4 without it and a 3 with it. Two parts, once each, are too little to be sure. As a cheap care every scene is now rated for the words
  first, and only then the helper goes through its part again (the four streams were read before that change).
- **How blind it was:** the helpers were not told which scene had been missed or that there was a chase. They could read that good gameplay is wished for. So: blind to the scenes, not to the wish.
- The other four streams were not read again.
- What the closer look costs (lines and sheets together):

| Stream | Pictures | Sheets | More to read | Stretches where he plays and says little (loud ones) |
|---|---|---|---|---|
| lucia | 668 to 1085 | 25 to 39 | +28 % | 71 (13) |
| gta5-ep1 | 274 to 345 | 10 to 13 | +14 % | 17 (3) |
| gta5-ep3 | 365 to 474 | 13 to 18 | +18 % | 29 (0) |
| gta5-ep4 | 183 to 262 | 7 to 9 | +17 % | 17 (0) |
| gta6-chapter3-a | 277 to 297 | 10 to 11 | +5 % | 5 (0) |
| gta6-chapter3-b | 394 to 417 | 14 to 16 | +7 % | 6 (0) |
| wukong | 270 to 424 | 10 to 15 | +29 % | 35 (7) |
| tsushima | 398 to 500 | 15 to 19 | +14 % | 26 (3) |

**Decided for him while he was away** (say it, and it changes):
- Good gameplay leaves before a joke when a video gets too long. To change it: "don't treat gameplay as weaker" (`gameplay.by_words` in `stream.fit`).
- The look at the flow is made only on autopilot. To change it: "always check the flow" (`gameplay.waits`).
- A scene that breaks the flow goes out by itself; a missing link is only named, Claude looks whether it is really that scene. To change it: "tell me before you take one out".
- A walkthrough gets none of this. To change it: "good gameplay in walkthroughs too" (`gameplay.on`).
- The message names at most four left-out scenes, the others are counted (`MESSAGE_MOST`).

Checked by the main window: the whole suite again on c3adec3, none failed; the page with the ten scenes looked at; the helpers' texts name no scene of a stream.
