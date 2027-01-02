# What comes next

Written 2 January 2027. One line for each open piece of work, the order, and a text to paste into a fresh Claude window for each.
The owner opens the window in the folder that is named, pastes the text, and that is his yes to start that piece.

## The order

| Step | Window 1 (may use the graphics card) | Window 2, at the same time (no graphics card) | What it needs from the owner |
|---|---|---|---|
| **1** | **EK-054, phase 2**: the film lines look after themselves | **EK-055**: eight small faults | a yes to EK-055 |
| **2** | **Stream "day one"** as a finished video, the first with everything of step 1 | **EK-048, phase 2a**: every guide read against the program | nothing |
| **3** | **Stream of 18 December** as a finished video | **EK-047, phase 2**: the advert, built with the ready voice | his look at the video of step 2 |
| **4** | **EK-048, phase 2b**: the three modes measured | ClipKaro: the next release prepared | one new recording of about 10 minutes that names films |
| **5** | **The release** of EditKaro, prepared | - | his word; the merge, the tag and the push are his |

**Waits for the owner, fits in beside any step:** Gravity (example channels, then his face photos), his own voice (EK-047), ClipKaro's fourth phase (an install), the website's contact form (SH-001), the free domain (SH-003, then
SH-002), Vidur's messages (VD-002).

**On hold, not to be started or brought up:** EK-039, TA-002 to TA-004.

## Rules for every window

1. **Read first:** [HOW-WE-WORK.md](HOW-WE-WORK.md), the task and its spec ("Start here" in the spec), and the project's own `CLAUDE.md`. Nothing else is needed from older chats.
2. **Who uses the computer:** `D:/EditKaro/tools/night/NOW.md` has two lines, `card:` and `editing:`. Look before a heavy job (the graphics card, hearing words, drawing, saving a video), write your task's number in, and write `free` afterwards. One heavy
   job at a time: the laptop has 14 GB of memory.
3. **Building in EditKaro** happens in a copy of the code, never in the main folder while another window is open:
   `git worktree add D:/EditKaro/night-work/code-ek055 -b ek-055 develop` (with the task's own number). There is no `.venv` in it: use the main folder's Python, and `EDITKARO_OUTPUT` with a folder of your own. How exactly:
   `D:/EditKaro/tools/night/BUILDER.md` ("Your place" and "How to build").
4. **Joining:** when the whole test suite passes and `editing:` says `free`, put the branch on top of `develop` (rebase, run the tests again, fast-forward), then remove the copy. The window that is ready second puts its work on top of the first.
5. **Making a video** happens in the main folder; its code is not changed until the video is saved. What is found goes into the video's `later.md`. One video for each improvement, never a row of them.
6. **Commits:** after every piece, in the owner's name alone, no co-author line and no AI name. Nothing is pushed, merged into `main`, tagged, posted or deleted without his word. In this repo commit only your own files, after `check.py`.
7. **Decide open questions yourself,** the careful way, and write them down. Ask only for what is his: money, logins, licences, downloads that the task doesn't name, his recordings, rules.
8. **The end:** the task's "Result" here, the changelog there, and one short message in simple words: what is done, what was decided, what he should look at (as links), what is not done.
9. **Keep the window short.** One piece of work, then it is closed. A new piece gets a new window.

## The texts to paste

**EK-054, phase 2** (folder: EditKaro)
> Build EK-054 phase 2. Read ../Vishwakarma-HQ/NEXT.md and the task's spec first ("Start here"). You may use the graphics card. Decide on my behalf and give me one report at the end.

**EK-055** (folder: EditKaro)
> I approve EK-055 as written. Build it. Read ../Vishwakarma-HQ/NEXT.md and the task's spec first ("Start here"). Work in your own copy of the code; another window uses the graphics card. Decide on my behalf and give me one report at the end.

**Stream "day one"** (folder: EditKaro; after step 1)
> Edit this stream on autopilot: D:\EditKaro\raw\streams\full\NbNe7E7ftl4.mp4 (its words have to be heard new). Read ../Vishwakarma-HQ/NEXT.md first ("Making a video"). About 10 minutes, as long as the story needs. This video is 18+. Give me the link to the watch page at the end.

**Stream of 18 December** (folder: EditKaro; after the owner has seen "day one")
> Edit this stream on autopilot: D:\EditKaro\raw\streams\full\EyXINizqelM.mp4. Its words are ready: D:\EditKaro\raw\streams\words-wapas. Read ../Vishwakarma-HQ/NEXT.md first ("Making a video"). About 10 minutes, as long as the story needs. This video is 18+. Give me
> the link to the watch page at the end.

**EK-048, phase 2a** (folder: EditKaro)
> Build EK-048 phase 2a, the guides. Read ../Vishwakarma-HQ/NEXT.md and the task's spec first ("Start here"). Work in your own copy of the code, without the graphics card. Decide on my behalf and give me one report at the end.

**EK-048, phase 2b** (folder: EditKaro; needs the recording)
> Build EK-048 phase 2b, measure the three modes. My recording: (path). Read ../Vishwakarma-HQ/NEXT.md and the task's spec first ("Start here").

**EK-047, phase 2** (folder: EditKaro)
> Build EK-047 phase 2, the advert. Read ../Vishwakarma-HQ/NEXT.md and the task's spec first ("Start here"). Work in your own copy of the code. Decide on my behalf and give me one report at the end.

**The owner's voice** (folder: EditKaro; five minutes of reading, `docs/your-voice.md`)
> Make my voice: (path of the recording)

**Gravity** (folder: Gravity; when the examples are there)
> Go on with GR-002. Here are my example channels: for landscape (links), for vertical (links). Read ../Vishwakarma-HQ/NEXT.md first. Study them, tell me what you learned, and make one thumbnail for one of my videos. Show it only when it is good.

**ClipKaro, the next release** (folder: ClipKaro)
> Prepare ClipKaro's next release. Read ../Vishwakarma-HQ/NEXT.md and CK-008 first. Without phase 4. List what I have to look at. Don't merge, tag or push.

**The release of EditKaro** (folder: EditKaro; when steps 1 to 4 are done)
> Prepare the release 3.0.0. Read ../Vishwakarma-HQ/NEXT.md first. Everything that is done since 2.5.0, the release text in simple words, all tests, the guides. Don't merge, tag or push.

## Time and usage

Measured on the owner's laptop on 31 December 2026 and 1 January 2027; the rest is an estimate from it. Tokens: what Claude writes and reads for the first time.

| Piece | Time | Tokens |
|---|---|---|
| EK-054, phase 2 | 3 to 4 hours | 2 to 3 million |
| EK-055 | 2 to 3 hours | about 2 million |
| Stream "day one" (3 h 07 min long) | 6 to 8 hours | 8 to 11 million |
| Stream of 18 December (4 h 08 min long) | 6 to 8 hours | 9 to 12 million |
| EK-048, phase 2a (the guides) | 3 hours | 2 to 3 million |
| EK-048, phase 2b (one recording, three modes) | 7 to 9 hours | 9 to 12 million |
| EK-047, phase 2 (the advert) | 4 to 5 hours | 3 to 4 million |
| The owner's voice, once | 30 minutes | 0.2 million |
| ClipKaro's release | 2 hours | about 1 million |
| EditKaro's release | 2 to 3 hours | 1 to 2 million |
