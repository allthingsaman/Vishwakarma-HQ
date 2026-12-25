# EK-026: A sample project to try, and a guide for the Claude app's Code tab

- **Status:** approved
- **Project:** EditKaro
- **Kind:** feature and docs
- **Size:** one window
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- Someone who finds EditKaro through your reel, and has no raw recording ready, says **"try the sample"** and sees a real edit
  within minutes.
- The sample is a short made-up recording (about 90 seconds): EditKaro's mascot, the clapperboard, talks in Hinglish, with retakes, a
  long pause and a few named things on purpose. You record nothing.
- Everything in it may be shared in a public repo. You are told the source, licence and size **before** it is added.
- It costs a user little of their Claude plan: "don't use big videos because that will use our credit a lot".
- A one-page guide for the **Code tab** of the Claude desktop app, for people who don't use a code editor.

## Why
Today a new user needs their own recording before they see anything. The sample is also a test for us: the right answers are
known (which takes must go), so each new version can be checked against it.

## Done when
- "Try the sample" in a fresh copy makes the clean cut without a YouTube login, and the B-roll from the pictures that come with it.
- `python run.py sample --check` says which retakes and pauses the cut got right, against the known answers.
- The sample's folder is under 20 MB and has a `LICENCES.md` with a line for every file in it.
- You heard the voice and saw the video, and said yes, before it was committed.
- The Code tab guide is one page, linked from the top of the README.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Delete the `sample/` folder; nothing else needs it.

## Not in this task
EditKaro's own desktop app: later, "first, we will build all the essential feature". A random YouTube video: it isn't ours to share.

## Result
