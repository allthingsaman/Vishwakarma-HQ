# ClipKaro

**A long video or a live stream in, short clips out.** ClipKaro finds the best moments and makes standing (9:16)
videos for YouTube Shorts, Instagram Reels and TikTok: framed on whoever is talking, opening on the best line, with
captions that appear word by word, in Hindi, Hinglish and English.

- **Code:** [github.com/allthingsaman/ClipKaro](https://github.com/allthingsaman/ClipKaro) (its README, user guide and
  every version so far)
- **State:** complete. What is left is polish and new ideas.
- **Building a task:** a fresh Claude window opened inside the `ClipKaro` folder (the clipping skills load only there).
  How ClipKaro tests, branches and releases: its own `CLAUDE.md`.

## Ideas waiting to become tasks

- **3.4.3:** the fixes from the owner's test of every part of 3.0 to 3.4.2 (ClipKaro's `docs/test-list.md`).
- **Cheaper models for the helpers,** where a blind test shows no drop in quality (on hold, the owner's call).

## Tasks

| ID | Task | Kind | Status |
|---|---|---|---|
| CK-001 | [Webcam zoom (no empty room in the webcam)](tasks/done/001-webcam-zoom/task.md) | feature | done (19 Dec 2026) |
| CK-002 | [Webcam zoom v2 (tighter, follows the people inside a clip)](tasks/done/002-webcam-zoom-follows/task.md) | feature | done (19 Dec 2026) |
| CK-003 | [Webcam zoom only where it is needed (a quick check once per video)](tasks/done/003-webcam-check-once/task.md) | feature | done (19 Dec 2026) |
| CK-004 | [Voice cleaning and noise removal (two optional sound cleaners)](tasks/done/004-voice-cleaning/task.md) | feature | done (21 Dec 2026) |
| CK-005 | [Eagle Eye: ClipKaro watches the video, not only hears it (quiet gameplay moments and webcam reactions)](tasks/done/005-eagle-eye/task.md) | feature | done (21 Dec 2026) |
| CK-006 | [Eagle Eye finds long fights too (it uses the gunfire and crash marks ClipKaro already makes)](tasks/done/006-eagle-eye-long-fights/task.md) | fix | done (22 Dec 2026) |
| CK-007 | [Lips and voice stay together, and "more clips" shows every good idea](tasks/done/007-lips-in-step-and-saved-ideas/task.md) | fix | done (23 Dec 2026) |
| CK-008 | [Use the graphics card wherever it saves time, and never crash when it is busy](tasks/pending/008-use-the-graphics-card/task.md) | feature | building (phase 1 of 4 done, 23 Dec 2026) |
| CK-009 | [Face on top, game below (the new default for gameplay clips)](tasks/done/009-face-on-top/task.md) | feature | done (30 Dec 2026) |
| CK-010 | [Decorated gaming clips (a meme, a large face or a freeze, where the moment needs it)](tasks/pending/010-decorated-gaming-clips/task.md) | feature | building (the trial was kept, 30 Dec 2026; phase 2 of 2) |
| CK-011 | [Fast listening in basic mode](tasks/done/011-fast-listening-basic/task.md) | feature | done (30 Dec 2026) |
| CK-012 | [Your Hinglish is recognised, also when the game talks English](tasks/pending/012-hinglish-under-game-voices/task.md) | fix | approved (30 Dec 2026; after CK-010) |

Work before December 2026 is recorded in ClipKaro's own docs (`docs/roadmap-v3.md` and the release pages).

## Shared tasks

| ID | Task | Projects | Status |
|---|---|---|---|
| SH-001 | [The Vishwakarma website](../shared/tasks/pending/001-vishwakarma-website/task.md) | all six | online since 26 Dec 2026: [its page on the website](https://allthingsaman.github.io/vishwakarma/clipkaro.html) |
