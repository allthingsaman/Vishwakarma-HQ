# EditKaro

**A raw recording in, a finished edit out.** Record one long take, mistakes and all. EditKaro cuts the retakes,
finds the B-roll, adds the words, graphics, effects and sounds, and hands over the edit in DaVinci Resolve, where the
creator checks and exports it. Made for creators who talk to the camera, in Hindi, Hinglish or English.

- **Code:** [github.com/allthingsaman/EditKaro](https://github.com/allthingsaman/EditKaro) (its README, user guide and
  `CHANGELOG.md`)
- **State:** complete (2.5.0, 28 Dec 2026: EK-044, prepared on `develop`; the merge into `main` and the tag are the owner's step; 2.4.0 came out the same day). EK-039 (a desktop app) is on hold.
- **Building a task:** a fresh Claude window opened inside the `EditKaro` folder (its skills load only there), on the
  `develop` branch. How EditKaro tests and releases: its own `CLAUDE.md`.
- **Rules for its tasks:** tests use made-up examples (Ramayan ones), never a real video's lines. Never name the
  subject of the test video in a task or a spec: a fresh window re-edits that video as a fair test (`check.py` looks).
- **New tasks from an edit:** the studio skill offers EditKaro's own fixes noted during an edit as new tasks; each yes
  becomes a task here.

## Ideas waiting to become tasks

None right now: the last two (every make of graphics card, a desktop app) became EK-038 and EK-039 on 26 Dec 2026. The owner's next edits bring the next ideas; later ones are in EditKaro's `docs/future-enhancements.md`.

## Tasks

Tasks EK-001 to EK-014 were made inside EditKaro's repo as "vision 001" to "vision 014" (its `vision/` folder) and moved
here on 18 Dec 2026, unchanged. The commit ids in their results belong to EditKaro's repo, and file paths in them are
EditKaro's.

| ID | Task | Kind | Status |
|---|---|---|---|
| EK-001 | [The cut catches every fumble](tasks/done/001-cut-catches-fumbles/task.md) | default | done |
| EK-002 | [Names checked early, every name gets a picture](tasks/done/002-names-early/task.md) | default | done |
| EK-003 | [Your links first](tasks/done/003-your-links-first/task.md) | default | done |
| EK-004 | [The hook and the graphics in it](tasks/done/004-hook-and-graphics/task.md) | default | done |
| EK-005 | [An action without words stays](tasks/done/005-action-without-words/task.md) | default | done |
| EK-006 | [Your preferences reach every helper](tasks/done/006-preferences-reach-helpers/task.md) | preference | done |
| EK-007 | [Windows and Resolve fixes](tasks/done/007-windows-resolve-fixes/task.md) | bug fix | done |
| EK-008 | [The critic hears the cut](tasks/done/008-critic-hears-the-cut/task.md) | proposed by Claude | done |
| EK-009 | [A faster full edit](tasks/done/009-faster-full-edit/task.md) | proposed by Claude | done (17 Dec; ideas 1-4, 6; idea 5 dropped) |
| EK-010 | [A B-roll library that remembers](tasks/done/010-broll-library/task.md) | default | done (17 Dec 2026, all five phases; search by meaning kept) |
| EK-011 | [Learning from every video, and smarter searches](tasks/done/011-learning-and-smart-search/task.md) | default | done (17 Dec 2026, all five phases) |
| EK-012 | [B-roll beyond YouTube: GIFs from anywhere, other video sites](tasks/done/012-beyond-youtube/task.md) | default | done (17 Dec) |
| EK-013 | [A README you can see](tasks/done/013-visual-readme/task.md) | docs | done (17 Dec); README work needs no task from now on |
| EK-014 | [EditKaro's material on another drive](tasks/done/014-links-to-another-drive/task.md) | bug fix | done (17 Dec, 2.1.1) |
| EK-015 | [A thumbnail, titles and a description that earn the click](../Gravity/tasks/pending/001-thumbnails-titles-descriptions/task.md) | feature | moved (24 Dec 2026): it became its own project, [Gravity](../Gravity/), as GR-001 |
| EK-016 | [The graphics card everywhere, and a faster full edit](tasks/done/016-graphics-card-everywhere/task.md) | feature (speed) | done (24 Dec 2026, all four phases) |
| EK-017 | [A B-roll search that is faster and keeps going when YouTube refuses](tasks/done/017-broll-search-fast-and-steady/task.md) | feature (speed) | done (24 Dec 2026, both phases) |
| EK-018 | [The library gives its best: better quality first, and the right person](tasks/done/018-library-best-quality-right-person/task.md) | feature | done (24 Dec 2026) |
| EK-019 | [What a film review taught: EditKaro's defaults](tasks/done/019-lessons-from-a-film-review/task.md) | default | done (24 Dec 2026, both phases) |
| EK-020 | [Fixes from a film review edit](tasks/done/020-fixes-from-a-film-review/task.md) | bug fix | done (24 Dec 2026, both phases) |
| EK-021 | [Story order: arrange a video by topic, with a trailer-style opening](tasks/done/021-order-by-topic/task.md) | feature (optional) | done (24 Dec 2026) |
| EK-022 | [The background blur only when you say yes, and with the best model](tasks/done/022-blur-only-when-asked/task.md) | default | done (25 Dec 2026, both phases; two checks in DaVinci Resolve wait for the owner) |
| EK-023 | [The B-roll library sorted by type, franchise, title and character](tasks/done/023-library-by-franchise/task.md) | feature | done (25 Dec 2026; the next edit with B-roll is the real test) |
| EK-024 | [Newer footage, and a clearer copy as soon as there is one](tasks/done/024-newer-and-clearer-footage/task.md) | feature | done (25 Dec 2026; the next edit with B-roll is the real test) |
| EK-025 | [Proof on screen: articles, documents and links as moving B-roll](tasks/done/025-proof-cards-and-articles/task.md) | feature | done (25 Dec 2026, both phases; a real video with facts is the next check) |
| EK-026 | [A sample project to try, and a guide for the Claude app's Code tab](tasks/done/026-sample-project/task.md) | feature and docs | done (25 Dec 2026) |
| EK-027 | ["Make it 10 minutes"](tasks/done/027-make-it-n-minutes/task.md) | feature (optional) | done (25 Dec 2026; the check in DaVinci Resolve waits for the owner) |
| EK-028 | [Gaming videos: the game and your webcam](tasks/done/028-gaming-with-webcam/task.md) | feature | done (25 Dec 2026, both phases; the check in DaVinci Resolve waits for the owner) |
| EK-029 | [Two recordings at once: tutorials and podcasts](tasks/done/029-tutorial-and-podcast/task.md) | feature | done (26 Dec 2026, all three phases; his own two recordings and the check in DaVinci Resolve wait for the owner) |
| EK-030 | [A live stream becomes a YouTube video](tasks/done/030-stream-to-youtube-video/task.md) | feature | done (26 Dec 2026) |
| EK-031 | [Four fixes from the owner's review](tasks/done/031-four-fixes-from-the-review/task.md) | fix | done (26 Dec 2026) |
| EK-032 | [Documentaries (your voice, and the pictures tell the story)](tasks/done/032-documentaries/task.md) | feature | done (26 Dec 2026) |
| EK-033 | [Unclear words: you listen once, and it is right everywhere](tasks/done/033-unclear-words/task.md) | feature | done (26 Dec 2026) |
| EK-034 | [The list of a long stream in about half the time](tasks/done/034-long-streams-faster/task.md) | feature (speed) | done (26 Dec 2026) |
| EK-035 | [EditKaro learns when you change who is on screen](tasks/done/035-learn-view-changes/task.md) | feature | done (26 Dec 2026) |
| EK-036 | [Two recordings at once, when one of them comes in parts](tasks/done/036-two-recordings-in-parts/task.md) | feature | done (26 Dec 2026) |
| EK-037 | [Learn how gaming and podcast channels you like edit](tasks/done/037-style-of-other-kinds/task.md) | feature | done (26 Dec 2026) |
| EK-038 | [Every make of graphics card](tasks/done/038-every-graphics-card/task.md) | feature | done (26 Dec 2026) |
| EK-039 | [EditKaro as its own app on the desktop](tasks/pending/039-desktop-app/task.md) | feature | on hold (26 Dec 2026, his word) |
| EK-040 | [Gaming videos that are fun (teaser, beep, memes, emojis, sounds)](tasks/done/040-fun-in-gaming-videos/task.md) | feature | done (26 Dec 2026) |
| EK-041 | [Stream videos made for entertainment (many memes, music at the moment, a meme library that stays fresh)](tasks/done/041-entertainment-videos/task.md) | feature | done (28 Dec 2026) |
| EK-042 | [Autopilot: one word, no questions](tasks/done/042-autopilot/task.md) | feature | done (28 Dec 2026) |
| EK-043 | [The text animations creators use](tasks/done/043-text-animations/task.md) | feature | done (28 Dec 2026) |
| EK-044 | [The watch page: the finished video, its storyboard, and boxes for your feedback](tasks/done/044-watch-page/task.md) | feature | done (28 Dec 2026) |
| EK-045 | [Humour that stays current in gaming videos](tasks/done/045-humour-that-stays-current/task.md) | feature | done (31 Dec 2026) |
| EK-046 | [More than one video from a stream, only when it is really there](tasks/done/046-more-videos-from-one-stream/task.md) | feature | done (29 Dec 2026) |
| EK-047 | [An advert for your website, app or product, in your own voice](tasks/pending/047-adverts-in-your-own-voice/task.md) | feature | approved; phase 1 built (31 Dec 2026), waits for his recording; phase 2 to come |
| EK-048 | [Three modes: basic, standard and advanced](tasks/pending/048-basic-standard-advanced/task.md) | feature and docs | approved; phase 1 built (30 Dec 2026); phase 2 in two windows: the guides, then the measuring |
| EK-049 | [The gaming library comes with your first gaming video, not before](tasks/done/049-gaming-library-only-for-gamers/task.md) | feature | done (29 Dec 2026) |
| EK-050 | [Moving graphics drawn on the graphics card](tasks/done/050-moving-graphics-on-the-card/task.md) | feature (speed) | done (31 Dec 2026: measured, no faster on the card, so nothing changes) |
| EK-051 | [In a stream, good gameplay counts too, even when you are quiet](tasks/done/051-action-counts-too/task.md) | feature | done (29 Dec 2026) |
| EK-052 | [A stream video's teaser shows its biggest moments, and its jokes are understood and as many as before](tasks/done/052-stream-teasers-and-jokes/task.md) | fix | done (31 Dec 2026) |
| EK-053 | [A gaming video is judged by whether it is fun, and its jokes fit the video's own tone](tasks/done/053-fun-is-judged-not-only-faults/task.md) | fix | done (1 Jan 2027) |
| EK-054 | [The right film line for the moment: a shelf for every kind of moment](tasks/pending/054-the-right-film-line-for-the-moment/task.md) | feature | approved; phase 1 done (2 Jan 2027, the owner keeps its video), phase 2 to come |
| EK-055 | [Eight small faults from the last stream videos](tasks/pending/055-small-faults-from-the-last-videos/task.md) | fix | waiting for yes |

EK-001 to EK-007 came from the owner's review of a benchmark re-edit (15 Dec 2026). EK-008 and EK-009 were Claude's
ideas, approved by the owner. EK-010 to EK-012 were the owner's ideas of 16 Dec 2026, built in phases, one window
each. EK-013 was his idea of 17 Dec 2026, before a release. EK-015 is his idea of 23 Dec 2026, the first task written
here. EK-016 to EK-021 came from his full edit of a film review (22-23 Dec 2026): his asks, and what
EditKaro noted for itself during that edit. EK-022 to EK-029 came from a talk with the owner on 25 Dec 2026 about what
EditKaro should do next. EK-032 to EK-039 are what was left on 26 Dec 2026, when the owner asked what could still be better: the urgent things were
done at once, the rest became tasks. EK-040 is his wish of the same evening, for the videos from his live streams.

## What comes next (2 January 2027)

The order, what may run side by side, and a text to paste into a fresh window for each piece: [NEXT.md](../NEXT.md).

## Build order (EK-045 to EK-049, SH-004)

One fresh window for each line, opened in the EditKaro folder, on `develop`. Built in the night of 29 to 30 December 2026: EK-049, EK-046, EK-051, EK-045 (all four phases) and EK-048 phase 1. They become the
next release together with what is left:
1. EK-045: the first stream edited with it: one of his streams that has no video yet, so the test also gives him a video to post (30 Dec 2026) (his picks on the joke page were a draw; the new way stays on, his word of 30 Dec 2026)
2. EK-048 phase 2 (the modes measured in three real edits, then all the docs)
3. EK-047 phase 2 (the advert; phase 1, his own voice and Jahnavi, is built since 31 Dec 2026 and waits for his recording of the 11 lines)
4. SH-004 phase 2 (his viewers) is built (31 Dec 2026); its first real answer comes when a long video has about 1,000 real plays

EK-050 (graphics on the card) is done (31 Dec 2026: measured, no gain). The video of point 1 was made in the night of 30 to 31 December and waits for him to watch it. EK-047 phase 1 was built in the same night. After it: EK-048 phase 2, then EK-047 phase 2.

## Build order (EK-032 to EK-040)

After the owner's yes, one by one, on `develop`, a commit after every piece; the later phases of a task only when the one before is done and tested.
The order (changed 26 Dec 2026): what the videos from his live streams need comes first, so they get better even when the night is too short for all.

| | Task | What it needs from him |
|---|---|---|
| 1 | EK-034, long streams faster (with the look before the listening) | nothing; the graphics card is busy for some hours |
| 2 | EK-040, fun in gaming videos | nothing; his own memes if he has some |
| 3 | EK-037, the style of other kinds (gaming only) | nothing: the channels he named on 25 Dec; podcasts are left out |
| 4 | EK-033, unclear words | 5 minutes with the first list, afterwards |
| 5 | EK-035, who is on screen | nothing now; one real edit of his later proves it |
| 6 | EK-036, recordings in parts | nothing now; 3 minutes of a real recording in parts later |
| 7 | EK-032, documentaries | nothing: a Mahabharata story in his copied voice |
| 8 | EK-038, every graphics card | nothing: he allowed the download (up to 1.6 GB) on 26 Dec 2026 |
| - | EK-039, the desktop app | on hold (26 Dec 2026), not part of this run |

After EK-038: videos of 10 to 15 minutes from his 12 live streams, made with the new version (use of EditKaro, not a task).

All of it is more than one night. A night ends after a finished task or phase, never in the middle of one.

## Build order (EK-029 to EK-031, then release 2.3.0)

In one run, on `develop`, a commit after every piece. EK-030 and EK-031 come from the owner's review of 25 Dec 2026:
1. EK-030 phase 1 (the best parts of a stream), phase 2 (how the face gets large), then the trial on his own stream
2. EK-031 (four small fixes), beside it where the graphics card isn't needed
3. EK-029 phases 1 to 3 (two recordings at once), with recordings EditKaro makes itself; his own are checked later
4. The whole test run, the examples for him to look at, then the release on his word

## Build order (EK-022 to EK-029)

One fresh window per line, opened in the EditKaro folder, on `develop`. All eight are approved; EK-029 comes later (the owner, 25 Dec 2026):
1. EK-022 phase 1 (the blur only when asked), then phase 2 (the best model): done, 25 Dec 2026
2. EK-023 (the library's tree): done, 25 Dec 2026
3. EK-024 (newer and clearer footage: it goes by the tree): done, 25 Dec 2026
4. EK-025 phase 1 (facts and boxes on the storyboard), then phase 2 (the moving page): done, 25 Dec 2026
5. EK-026 (the sample and the Code tab guide: he hears and sees the sample before it is added): done, 25 Dec 2026
6. EK-027 ("Make it 10 minutes"): done, 25 Dec 2026
7. EK-028 phases 1 and 2 (gaming): done, 25 Dec 2026
8. EK-029 phases 1 to 3 (phases 2 and 3 need real recordings from him)

## Build order (EK-016 to EK-021)

One fresh window per line, opened in the EditKaro folder, on `develop`:
1. EK-016 phase 1 (the stopwatch: it proves every later gain): done, 23 Dec 2026
2. EK-020 phase 1 (fixes; no card needed): done, 23 Dec 2026
3. EK-018 (the library): done, 24 Dec 2026
4. EK-019 phase 1 (the picture), then phase 2 (the words): done, 24 Dec 2026
5. EK-017 phase 1 (the search keeps going), then phase 2 (fewer downloads): done, 24 Dec 2026
6. EK-016 phases 2, 3, 4 (on the computer with the card that edits the videos; measured there): done, 24 Dec 2026
7. EK-021 (Story order): done, 24 Dec 2026, before 6
8. EK-020 phase 2 (Resolve and the helpers): done, 24 Dec 2026, before 6 and 7 (the graphics card was in use)

Checks "on a copy of the last project" need that project and the B-roll library, which live only on the computer that
made the edit: elsewhere, build with the unit tests and leave that check as an open box in the Result.

## Shared tasks

| ID | Task | Projects | Status |
|---|---|---|---|
| SH-001 | [The Vishwakarma website](../shared/tasks/pending/001-vishwakarma-website/task.md) | all six | online since 26 Dec 2026: [its page on the website](https://allthingsaman.github.io/vishwakarma/editkaro.html) |
| SH-004 | [EditKaro learns from your own viewers](../shared/tasks/done/004-learn-from-real-viewers/task.md) | PostKaro, EditKaro | done (31 Dec 2026) |
