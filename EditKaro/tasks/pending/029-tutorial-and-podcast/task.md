# EK-029: Two recordings at once: tutorials and podcasts

- **Status:** building
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (three phases, one window each)
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- You give two recordings of the same moment: **camera and screen** (a tutorial) or **two cameras** (a podcast). EditKaro lines them up by
  itself.
- **Tutorial:** the screen is full while you show something, with your face small in a corner. Your face is full for the opening and your
  opinions.
- **Podcast:** the person who talks is on screen, the other one for a strong reaction, both when both talk or laugh.
- Every recording gets its own track in DaVinci Resolve, so you can change any choice there.
- After gaming (EK-028): "go with first gaming ... then you could go with tutorial and podcast".

## Why
EditKaro plays several files one after another. It can't play two at the same time, so tutorials and podcasts can't be edited with it.

## Done when
- "These two belong together: <camera>, <screen>" lines them up within one picture, at the start and at the end.
- A cut removes the same moment from both.
- A tutorial and a podcast, 5 minutes each, edited from start to end and looked at by you.
- When it can't line them up, it says so and asks for one moment that is in both. It never guesses.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Give one file: everything is as today. Settings `"auto_views": false` lines them up and leaves the choice of view to you in Resolve.

## Not in this task
Three or more cameras. A live stream. Making a missing camera with AI.

**Since 25 Dec 2026 ("make a task on that along with task 8, and let's do that"):** all three phases are built now, with recordings EditKaro makes itself (one video split in
two, shifted, one slowed a little; a talk that is free to use). His own two recordings are the check that stays open.

## Result
