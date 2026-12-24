# EK-019: What a film review taught: EditKaro's defaults

- **Status:** done (24 Dec 2026, both phases)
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
- **Phase 1, the picture (24 Dec 2026, EditKaro commits 6e5762d to 326e6e0 and the docs after them, on `develop`, one
  commit a piece):** points 1-5, 7 and 8 are built.
  - **1, the face:** the helpers' inputs hold no share any more; `broll --place` and the storyboard show it as a number.
  - **2, full screen:** `broll --check` turns a small picture nobody asked for full screen and says which.
  - **3, to the end:** the pictures are counted in each quarter of the video, with a NOTE when the last one is thin; the
    planner is told where it starts.
  - **4, the teaser:** a hook in a video over 10 minutes is black and white with "COMING UP" until the TV beep, by itself;
    the plan says so before the yes.
  - **5, the face in the middle:** in the skills and the playbook.
  - **7, the look:** a look in his words ("clean shaven look mein") is part of what the place needs: searched for, and
    the judge must see it.
  - **8, small GIFs:** a GIF under 480 lines comes after the videos on the judge's sheet and needs a written reason to go
    full screen; without one, a purple card and a line that says so.
  - Checked on a copy of the last edit's plan (the edit itself was not touched): no picture changed its place or size; the
    two places that were asked clean-shaven are found by themselves; one GIF (406 lines) would have been stopped.
  - Edits he has already seen keep their small pictures and their plain opening.
  - Different from the spec: spec.md, "Changes while building". EditKaro's full tests pass, 25 of them new.
  - Open: [ ] the owner's next video: `docs/test.md` in EditKaro, "EK-019, phase 1". No real edit was made with these
    rules yet.
- **Phase 2, the words (24 Dec 2026, EditKaro commits 0a27cfd to 71a1a19, on `develop`, one commit a piece):** points 6, 9, 10 and
  11 are built.
  - **6, one thought, one line:** `takes` also offers a thought said again in other words within 90 s. Code guesses from the
    meaning, and a helper reads the lines that stay once; `takes <project> --by-meaning` shows both as M groups, the last
    one kept. Nothing goes by itself: a removal needs a reason, one take always stays, one left undecided stays whole.
  - **9, times:** the plan, its questions and the skills say "1:41 in your 3:13 video", also after lines were moved and with
    several recordings.
  - **10, asked once:** `questions <project>` keeps every question of a video with his answer; the plan's check refuses one he
    has already seen, also when he passed over it.
  - **11, "aa":** a word; only one held for half a second, or "aaa", is a filler sound.
  - **Checked on a copy of the last project** (24 minutes; the edit itself was not touched): of the 15 repeats found by hand
    there, 6 were offered before, 7 with code's guesses, **12 with the reading; 3 are missed**. The reading offers 23 thoughts:
    18 of them the final cut says only once too, 5 it still says twice (one marked "not sure" by the helper).
  - **What the reading costs:** one helper, about 3 and a half minutes and 59,000 tokens for that recording.
  - EditKaro's full tests pass, 25 of them new.
  - Different from the spec: spec.md, "Changes while building".
  - Open: [ ] the owner's next video: `docs/test.md` in EditKaro, "EK-019, phase 2". No real edit was made with these rules
    yet.
