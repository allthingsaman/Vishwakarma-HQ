# EK-019: What a film review taught: EditKaro's defaults

- **Status:** approved
- **Project:** EditKaro
- **Kind:** default (from his review of an edit)
- **Size:** big (two phases, one window each)
- **Asked:** 23 Dec 2026, in the session after his full edit of a film review
- **Approved:** 23 Dec 2026: "I am approving this, your task and all"
- **Spec:** [spec.md](spec.md)

## What you want
Your review of the edit in Resolve, as defaults for everyone (each one is yours to strike out before the yes):

1. **No strict share for the face.** "There is no strict rule for that. If in video the references and b-roll is
   required, we should use that." The "about 60 % face" rule becomes a soft note, never a reason to leave a picture out.
2. **B-roll is full screen.** "Use full screen for that. That would make video look more premium." Small pictures
   beside the face only when asked for.
3. **B-roll to the end.** "You used less b-roll as we are going to the end of the video." The last part of a video
   gets pictures like the first.
4. **A hook looks like a teaser.** Black and white with "COMING UP" until the TV beep, by default when a video opens
   with lines from later and is longer than 10 minutes. His yes (23 Dec): "For me, take it as default. If another
   user just use it, they can just remove it if they don't want it ... If the video is like longer than 10 minutes,
   then we will use that."
5. **The face in the middle** (built during the edit): written into the skills and docs.
6. **One thought, one line.** "Sometimes the similar word doesn't repeat, I completely change the whole sentence." A
   thought said again in other words: the last one stays. But the same words in two different contexts both stay
   ("you are becoming too harsh on cuts").
7. **The right look.** When you name a look (a character's clean-shaven look, a costume), the picture shows that look.
8. **No low-quality GIF full screen** when a video of it exists.
9. **Times in your own recording**, named by the video's length, in every question.
10. **A question is asked once.** An open question is kept in a list and never asked a second time.
11. **Hindi "aa" is a word** ("aa raha hai"), not a filler to cut.

## Why
All eleven came up in one edit and cost a second round: bearded pictures where you meant the clean-shaven look, small
corner pictures, thin B-roll near the end, a blurry GIF, a repeated thought left in, a question asked twice.

## Done when
- The planner's, judge's and critic's inputs no longer say "at most about 60 % clips"; `broll --place` prints the face
  share as a number, without "bring the face back".
- A made-up plan with a corner picture and no ask for it: `broll --check` turns it full screen and says so.
- A made-up transcript with a thought said twice in other words: `takes` offers the pair, the last one kept.
- A cold open of a video longer than 10 minutes gets the teaser look without being asked (a shorter one stays plain); `"teaser_look": "none"` leaves it plain.
- EditKaro's own tests pass (`python run.py test --full`), with a new test for what changed.

## The way back
Settings, each giving the old behaviour: `"face_share_rule": true`, `"corner_pictures": true`, `"teaser_look":
"none"`, `"retakes_by_meaning": false`. Rules 7-11 are fixes with no switch.

## Not in this task
Bugs found in the same edit (EK-020). Arranging a video by topic (EK-021). His private preferences (already in his
own file).

## Result
