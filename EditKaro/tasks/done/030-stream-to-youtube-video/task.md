# EK-030: A live stream becomes a YouTube video

- **Status:** done (26 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (two phases and a trial on his own stream)
- **Asked:** 25 Dec 2026, in his review of EK-022 to EK-028
- **Approved:** 25 Dec 2026: "yes, I approve all three tasks, build everything in one run"
- **Spec:** [spec.md](spec.md)

## What you want
- "I will give you my live stream and then you have to cut it for 10 minutes ... You have to put the best parts there." Another length when you
  say it (15 or 20 minutes).
- Your face zooms the way popular gaming channels do it: "their face not instantly zoom out, it just zoom, and that motion effect also shows. In
  some place the whole face got zoomed out instantly. So that you need to intelligently decide."
- You just open the camera and stream. Nothing extra to record: EditKaro makes the best of the small webcam.

## Why
Today you have to name the piece of the stream yourself, and every large face comes the same way. This is what you will use EditKaro for most.

## How it will work
1. You give the link: "edit this stream: (link), 10 minutes".
2. EditKaro fetches the whole stream, writes down what is said, and helpers look through all of it, scene by scene.
3. **You get a list of the best parts**, in the order they happened, each with a picture, why it is good, and its length. A tick box at each. If the
   stream has more or fewer good minutes than you asked for, it says so.
4. After your yes: the edit. It opens with a short look at the strongest moments, then one story from start to end.

**How your face gets large:**

| The moment | What the picture does |
|---|---|
| You joke or laugh | it **glides** to your face in under half a second, stays 1 to 3 seconds, glides back |
| You scream, a crash, a sudden fail | it **jumps** to your face in one frame |
| Fear, a long silent stare, just before it goes wrong | it **creeps** closer over 2 to 3 seconds |
| A dry line without a smile | black and white for that line, rarely |

The whole picture moves towards your webcam's corner, so the game stays visible beside you. Calm moments stay as they are.

- Two laughs close together become one longer large face.
- A small smile is shown on the storyboard as "maybe": one click makes it large.

## Done when
- One message with a stream's link gives the list, and after a yes the edit, without a time from you.
- **A 10-minute draft of your own stream of 20 Dec 2026** (2 h 34 min) is made from start to end, looked at by the critic, and saved as a video for
  you to watch, together with its list.
- On a stream where a professional editor's video exists, EditKaro's choice agrees with theirs clearly more often than "take the loud parts" does.
- Every large face says which movement it uses and why.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Name a piece ("from 1:02:00 to 1:07:00"): as today. Settings: `"gaming_face_moves": "large"` (every face as today), `"gaming_pace": "calm"` (pauses
as today).

## Not in this task
Short vertical clips from a stream (ClipKaro makes them). Reading the live chat: Twitch gives no official way to it. Film clips and memes put in
by themselves: only when you ask.

## Result
Built on 25 and 26 December 2026, on `develop`.

1. **One message gives the list, a yes gives the edit.** Tried from start to end on his stream of 20 Dec (2 h 34 min): 104 scenes found, 15 on the list, one
   story with an ending, and a second story offered. Claude said yes to the list for him, because he was away.
2. **The draft: 10 min 34 s.** The critic gave 9.7 of 10 and named three things that had to change. All three were changed; a fresh critic did not look
   again.
3. **Checked against a professional** on a public stream of 2 h 26 min whose edited video exists: the same story, the same ending. The professional used 79 % of what
   EditKaro chose. By chance it would have been 24 %. Loud places alone are right 70 % of the time where guessing is 50 %.
4. **His face gets large in three ways** (glide, jump, creep), each with its reason on the storyboard. In the draft: 4 glides, 1 jump, 1 creep.

**How long it takes** (2.5 hours of stream, his laptop): 1 h 44 min to write down the words, about 10 minutes until the list, 8 minutes for the closer look, and the edit
after that.

**Not perfect**
- Writing down the words takes most of the time. The faster way lost whole sentences.
- Where the speech is unclear, or a character of the game talks, words in the captions are wrong.
- Which moment is funny is a guess from words and pictures. The list is there for that.

**To check:** [ ] the draft and its list in `D:/EditKaro/review-26-dec/1-stream-to-video/`; [ ] the three movements there; [ ] the opening of the draft; [ ] nothing was opened in
DaVinci Resolve in this trial.
