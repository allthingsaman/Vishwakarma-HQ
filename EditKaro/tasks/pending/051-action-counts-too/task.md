# EK-051: In a stream, good gameplay counts too, even when you are quiet

- **Status:** approved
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
7. **A second cut never loses a scene quietly.** Found while building: the scene he missed was in the first version and fell out when the video was cut again. If that happens, the message names the scene and says why.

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
