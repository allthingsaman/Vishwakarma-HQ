# EK-051: In a stream, good action counts too, even when you are quiet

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

## Why the chase was missed
- The helper that rates the scenes reads your words and sees one picture every 12 seconds. A chase in which you say little looks almost empty to it: it got 3 of 5 ("a few good shouts, but long").
- The playing time counts what is said. Of the 100 seconds of the chase only 27 counted.
- It went to the reserve list without a reason, although the video had more than three minutes of room.

## How it will work
1. **A new mark: "the game is loud and you are quiet".** EditKaro measures the loudness already. Tried on your eight streams: it points at 17 of about 530 scenes, nearly all of them real action, and the ambulance chase is second on Lucia's list.
2. **There the helper looks closer:** a picture every 4 seconds instead of every 12.
3. **Every scene is rated twice:** what is said, and what one sees. The better of the two counts. The question for the second one: would a stranger enjoy this with the game's sound and music, even if nobody talks?
4. **It names the best seconds of the action** ("the police car burns"). Those count as playing time and stay in the cut.
5. **Strong action that stays out needs a reason you can read,** as strong jokes do today. When there is room and it fits the story, it goes in.

**What it is not:** no rule that every video must have action, and no number. A long gunfight in the dark where nothing changes still stays out.

## Done when
- The Lucia stream, rated again: the ambulance chase is chosen, or named with a reason you can read.
- For your other seven streams you get a list of what would be rated differently. Nothing in those videos is changed.
- A long, boring shootout is still left out.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
settings.json `"gaming_action": false`: scenes are rated as today.

## Not in this task
- The chase in the Lucia video itself: that is put back by hand on 29 Dec 2026.
- The other seven finished videos: they stay as they are.

## Result
