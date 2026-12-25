# EK-022: The background blur only when you say yes, and with the best model

- **Status:** building: phase 1 done (25 Dec 2026), phase 2 open
- **Project:** EditKaro
- **Kind:** default (it replaces the rule "blur a busy room by default" of 1.2.0)
- **Size:** big (two phases, one window each)
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- The blur is **never applied by itself**.
- When you approve the edit (the final storyboard), you get one BEFORE and one AFTER picture (JPG), the minutes the blur
  takes for this video, and the question "do you want it?". This comes before DaVinci Resolve opens.
- **Yes:** EditKaro blurs, only where your face is on screen. A shot without you stays as it was recorded.
- A scene you name stays sharp too: "blur it, but not the scene where I show my room".
- **No:** nothing is blurred, and you are told how to do it yourself in DaVinci Resolve.
- "Use the best possible model ... that nothing from body, hair, or something got blur", on your graphics card. A model
  whose licence is for non-commercial use is fine for your own computer: "just use that".

## Why
The first blur takes about 6 minutes for each minute of 60 fps talking on your card: about 40 minutes for a 6-minute
video, 1 h 47 min for a 16-minute one. That time is lost when you like the video better without it. Deciding once, at the
end, saves it.

## Done when
- A full edit of a busy room makes no blurred copy before your yes (a test).
- `python run.py blur <project> --offer` writes `BEFORE.jpg` and `AFTER.jpg` and says the minutes.
- The blurred copy leaves out what a full-screen clip hides, shots without you, and the scenes you named.
- The new model and today's were compared on your own recording (hair, ears, moving hands), you saw the stills, and the
  better one is the one your computer uses.
- `BE-SMART-USER.md` says why to decide at the end.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Settings `"background_blur": "auto"` (a busy room blurred by itself, as before), `"background_blur_model"` (today's
model), `"background_blur_visible_only": false` (the parts under full-screen clips too).

## Not in this task
Blurring B-roll. A new background instead of a blur.

## Result
**Phase 1, only when you say yes (25 Dec 2026, EditKaro commits 45e3ce4, ae5bce9, eeac8b0 and 264954c, on `develop`):**
- Nothing is blurred before your yes (a test). After you approve the edit, `python run.py blur <project> --offer` writes `BEFORE.jpg`,
  `AFTER.jpg` and a close-up of your edge, and says the minutes. Said in your first message, you are not asked.
- Only where you are on screen. Parts under full-screen clips, shots without you and scenes you name stay as recorded, and your clips
  stay whole.
- Checked on two 50-second copies of a real edit: 4 min 50 s said and 4 min 28 s taken; 3 min 53 s said and 4 min 12 s taken. The copy has exactly as
  many pictures as the recording, and all 35 pictures compared at the edges were the right ones.
- For a 16-minute video: about 87 minutes instead of about 114, worked out, not timed.
- Fixed on the way: the blurred picture could play one frame ahead of the voice.
- EditKaro's full tests pass (1,313, 21 of them new).
- Still open: phase 2 (the better model). The AFTER pictures show why it is needed: small cuts in dark hair and in a raised arm.
- To check: [ ] the question on the next full edit; [ ] the blurred copy in Resolve; [ ] the way by hand in the free Resolve.
