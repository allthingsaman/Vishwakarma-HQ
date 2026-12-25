# EK-026: A sample project to try, and a guide for the Claude app's Code tab

- **Status:** building: waits for the owner's yes to the voice, the video and the licences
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

Built on 25 Dec 2026 (EditKaro commits f42bfcb, 3dc542c, 51a734f, d3e4ebc and 3e1acaa, on the branch `ek-026`). **The recording and its pictures are not in EditKaro yet:** they wait
for the owner's yes, in a folder on his computer with a page to read first.
- **"Try the sample"** (`python run.py sample`): the mascot's 92-second recording with six mistakes and a six-second pause is written down, cut by
  Claude, and four pictures are laid over the words they belong to. No login, no search. Then DaVinci Resolve, or a video file.
- **`sample --check`** compares with the known answers: which mistakes are gone, which good lines are whole.
- **Tried as a new user,** in a fresh copy: 1 min 39 s of computer time with an NVIDIA card, with Claude's reading a few minutes. 6 of 6 mistakes
  gone, 13 of 13 good lines whole, 1:32 became 0:53, the finished sound at -14 LUFS. The cut was decided by the window that built the sample.
- **Without an NVIDIA card** the words come with the sample; the processor would need 3 to 17 minutes for them.
- **The folder is 10.2 MB,** each file with its source and licence in `LICENCES.md`.
- **The Code tab guide** (`docs/code-tab.md`) is one page, linked from the top of the README. It doesn't need the sample and can go in now.
- **Tests:** EditKaro's whole suite passes without the sample's files (1,395 tests, 5 skipped: 4 of them need the files), and the fast one with
  them; 22 tests are new (`tests/test_sample.py`). One of them edits the whole sample by its known answers.
- Open: [ ] the owner hears the voice, sees the video, reads the table and says yes, [ ] then the files and the README's line go in, [ ] the same
  in the real DaVinci Resolve, [ ] "try the sample" in a really new session, [ ] the guide with somebody who has never seen the app.
