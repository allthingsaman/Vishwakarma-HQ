# SH-004: EditKaro learns from your own viewers

- **Status:** approved; phase 1 (PostKaro) built (30 Dec 2026), phase 2 (EditKaro) to come
- **Project:** PostKaro (reads the numbers), EditKaro (learns from them)
- **Kind:** feature
- **Size:** big (two phases, one window each: PostKaro first, then EditKaro)
- **Asked:** 28 Dec 2026, in the chat, together with [EK-045](../../../../EditKaro/tasks/pending/045-humour-that-stays-current/task.md)
- **Approved:** 28 Dec 2026: "I am approving all the tasks from 45 to 48, and also a share 004 as well"
- **Spec:** [spec.md](spec.md)

## What you want
- "Learning from real views": which jokes, scenes and openings keep your viewers watching, and where they leave.
- EditKaro gets better with every video you upload, without you having to explain it.

## Why
- PostKaro already reads views, likes, comments and how much of a video was watched. EditKaro never looks at it.
- Nobody reads **where** people leave or go back, or what they write about a moment. YouTube gives both.
- EditKaro knows the exact second of every joke, meme, scene and zoom in the finished video. Put side by side, the two answer the real question: did it work?

## How it will work
1. **PostKaro** reads, 3, 7 and 28 days after the upload, the curve of who is still watching (100 points over the video) and compares it with videos of the same length.
2. **EditKaro** lays the curve over its own edit: this joke kept people, in this quiet part many left, this moment was watched twice. Comments that name a time ("3:41") count for that moment.
   No viewer's name is kept.
3. **You see it in plain words** on the watch page: "The opening lost a third of the viewers. The blood group report was watched twice."
4. **Few viewers, no lesson.** A video that only a few people saw is shown, but nothing is learned from it.
5. **A pattern becomes a rule only with your yes,** and only when several videos show it, as with every rule today.

## Done when
- For one of your uploaded videos, `python run.py viewers <project>` shows the curve over the edit and names the three best and the three weakest moments with their time.
- The same page says how many people that is based on, and "too few to tell" when it is so.
- A pattern in several videos is offered as a rule in one sentence; nothing changes without your yes.
- The tests of both projects pass, with new tests for what changed.

## The way back
EditKaro's settings.json `"learn_viewers": false`. PostKaro reads one number more; it changes nothing it does today.

## What I need from you
Nothing now. The eight stream videos have to be uploaded first; the first useful numbers come about ten days later.

## Not in this task
- What viewers of other people's popular videos replay: EK-045, phase 3.
- Titles and thumbnails: Gravity.

## Result
**Phase 1 (PostKaro reads the numbers) was built on 30 December 2026 (PostKaro 0.21.0, on `develop`). Phase 2 (EditKaro learns from them) is still to come,** so you see nothing new in EditKaro yet.

- Built (fd2dd41, afa5732, 41de9a4, 085deee): of every YouTube video over 3 minutes that PostKaro posted, it reads 3, 7 and 28 days after the upload how many are still watching at each of 100 points,
  how that compares with videos of about the same length, and how many plays it is based on. `python3 run.py stats --json --curves` hands it to EditKaro. Nothing changes on PostKaro's page or in posting.
- Tested: 148 tests (12 new), real requests to YouTube from a copy (reading only), and the app on another home and port. What ClipKaro reads is the same as before, post for post.
- **What we learned: YouTube gives this curve only to videos with about 1,000 real plays** (none up to about 900, a curve from about 1,100; measured on Shorts, because there was no long video with enough viewers yet).
  For a smaller video the honest answer is "too few to tell". So the first lessons come with the first long videos that reach that many, not ten days after any upload.
- **Only videos posted through PostKaro count.** One uploaded by hand in YouTube Studio is not in its list.
- PostKaro has to be restarted once before it reads the curves by itself.
