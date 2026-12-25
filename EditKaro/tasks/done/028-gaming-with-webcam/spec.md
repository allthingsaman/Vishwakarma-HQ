# Spec EK-028: Gaming videos: the game and your webcam

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

**The recordings are ready** (25 Dec 2026, local only: `D:\EditKaro\raw\gaming-trial`, with a `README.txt`): from his stream of 20 Dec 2026, a
**5-minute piece from the exact middle** for the trial, a 4-minute piece with reactions of his to build the large face on, and an
**8-minute piece only for the last check**: don't use that one while building. The sound of the whole stream is there too. (Twitch deletes past broadcasts after days or weeks: that is why they were
fetched early.)

## What we know
### Research
- **A stream's recording is one file** with the webcam drawn on the game, so nothing has to be matched in time.
- `yt-dlp --download-sections` fetches a piece of a video; EditKaro uses it for clips already. For a stream's recording it also lists a
  sound-only version (`Audio_Only`). Both worked on his link: 2 h 34 min of sound (195 MB) in about a minute, and 13 minutes of picture (1080p60,
  about 510 MB) in 40 seconds.
- **How long must the trial be? 5 minutes is enough** to build on: at a normal pace that holds several of each case (a reaction, a quiet
  stretch, a menu), and transcribing, scanning and drawing it takes minutes. It isn't enough to prove it: a piece that was used
  while building always looks good. Hence the second piece at the end.
- **Which 5 minutes:** he said from anywhere. A blind pick can be five minutes of menus, so: fetch only the sound of the stream (small),
  find where he laughs, shouts and talks the most, and take a piece with both a loud and a quiet part.

### The code today
- `ingest.download()` (88) fetches the whole link, up to 1080p. No start or end.
- The playbook's "gaming" section has the rules (loading, travel and menus out; silence after a fail kept; the game's sound through
  scares; zoom on the webcam for big reactions only; "Attempt 3").
- `export.py` and `polish.py` already place a picture in a box on its own track in Resolve.
- **ClipKaro** (his own project; code is copied with a note at the top, never imported): `facecam.py` (finds a square or round webcam),
  `reactions.py` (laugh and shock on the face), `gameover.py` (WASTED, FAILED and such, read from the screen), `kind.py` (is it
  gameplay, a stream, a break screen), `eagleeye.py` (how much the picture moves; long, take only what is needed).

### The evidence
Measured on his stream, 25 Dec 2026:
- **His laughs can't be found by sound** here: YAMNet (EditKaro's sound listener, 6 s for the whole stream) found shooting and music, but not one
  laugh. So reactions must come from the webcam's picture. Movement in the
  webcam's box alone is not enough: the strongest one of the trial piece (13.5 times the usual) was no reaction, his face stayed calm; the
  strongest of the check piece (18 to 20 times) was a real one, a big grin and both fists up. So measure inside the circle and let the
  expression decide.
- **21 minutes are a "Be Right Back" screen** without sound (2:00 to 2:21): cut break screens first (ClipKaro's `kind.py` finds them).
- The webcam is round, about 330 of 1080 lines, at the right edge: made large it will be soft (step 7).
- The middle piece is calm: a ride, shooting, a walk, a phone. Good for cutting boring stretches; it has no face moment (looked at every
  12 seconds). The 4-minute piece has a shocked face and a jerk backwards.

ClipKaro's task CK-005 has what was learned on the same stream (two scenes with almost no words).

## The plan
**Phase 1: the piece, the webcam, the cut**
1. `ingest --from --to` for links (and files): only that piece is fetched; times shown to him are the stream's own ("1:03:20 in your
   2:31:00 stream").
2. `gamecam.py` (from ClipKaro): gameplay or not, where the webcam is, its shape. project.json `"genre": "gaming"`, `"webcam": {box}`; said in
   one line, and he can correct it.
3. What looks at his face (`gestures`, the middle of the picture, the critic's pictures) looks inside the webcam box only. The background blur
   stays off.
4. The cut: his fumbles as always, but silence is judged with the game: kept when the game is loud, moves a lot, shows a fail, or he
   reacts; cut when the picture stands still (loading), a menu is open, or nothing happens for long. Travel that he talks over stays.
5. The game's sound and his voice are one track in such a file: a cut must not chop an explosion or music in the middle (a short fade).

**Phase 2: the views and the finish**
6. Three views: the game with the webcam where it is (the normal one); **his face large** for 1 to 3 s on a strong laugh or shock; the game zoomed
   (120-150 %) on what he talks about. At most about two face moments a minute, never over a line of the game's story.
7. The large face comes from a small webcam picture, so it is soft: at most about half the height, on a blurred copy of the game. The
   exact size is chosen by eye with him.
8. In Resolve: the full picture on V1, the large face as a cropped copy on V2, so he can move or delete it.
9. The storyboard shows the view of each beat. B-roll only when he asks or names another game or film.
10. Few, quiet sounds; the "Attempt 3" counter when he tries something again (from the fail screens).

## Tests
- `tests/test_gamecam.py`: made-up pictures with a square and a round webcam, a game character's face that isn't one, no webcam at all.
- `tests/test_gaming_cut.py`: still picture and silence out; loud game and silence in; a fail screen's pause in; a fade at each cut.
- A talking-head project gives the same timeline as before.
- The two pieces of his stream: he looks at both.

## Docs to update
`README.md`, `docs/usage.md`, `docs/user-guide.md`, `BE-SMART-USER.md` (record game and voice on separate sound tracks), the playbook
(gaming), the edit-video, full-edit and polish skills, `docs/architecture.md`, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
Small downloads and a small share of Claude usage, thanks to the short pieces. Risks: the stream is deleted before
the window for this task opens (see the top); music in the stream may bring a copyright claim (EditKaro warns); game faces
taken for his (the webcam box solves most of it).

## Changes while building

**Step 0 (25 Dec 2026):** nothing newer changes the plan. The expression model EditKaro has is still the current small one; yt-dlp fetches one piece of a
link without encoding it again.

**Phase 1 (25 Dec 2026), what came out different:**
- **His face can be read** at webcam size (about 110 pixels high) when the webcam is cut out and enlarged twice: found in every picture, and a real
  grin (0.88 to 1.00) stands apart from talk with teeth showing (up to 0.91 for half a second). A shock is hardly ever seen by the model: over 0.55 at eight
  moments in nine minutes, one or two looks each, and only one of them was a real shock (corrected in phase 2).
- **What the game's characters say is read from the subtitles.** They are hardly in the transcript, so a cutscene looked like silence.
- **No pause is shortened by itself in a gaming video.** The stretches where nothing is said and nothing happens are a list (Q1 ...) with a row of
  pictures each; code takes them out, Claude looks, and "keep #3" brings one back.
- **A game without a webcam is only a "maybe":** an animated film looked like a game to the picture model.
- **The voice is not cleaned by itself** either: it would take the game's sound away with it.

**Phase 2 (25 Dec 2026), what came out different:**
- **A reaction is only an offer until it was looked at.** Code measures the strong moments, and a picture of each (five looks, from just before it to
  just after) is answered with "large" or "no". An answer that is missing stops the check.
- **A start with the head counts too:** after a fail he turns away first and makes a face 1.5 seconds later. Right after a fail screen, a head that
  jerks opens the reaction; in a calm moment it is nothing.
- **The game's words stay readable under his large face.** The plan said "never over a line of the game's story". In a story game a line is on the screen
  nearly all the time, so most real laughs would have stayed small. Now the letters are cut out of the recording and laid sharp on the blurred game;
  where his face would cover a line, it still stays small. The subtitles are read 4 times a second around each reaction and each closer picture.
- **In Resolve his large face is on V5, not V2.** It is round with soft edges, so it needs a see-through picture, and Resolve's scripts can't cut a
  circle. The blurred game behind it is on V2. Both are clips he can move or delete; with both gone the normal picture is back.
- **The size:** half the height, and 1.25 times closer inside the webcam (its own coloured ring falls away). Chosen by eye among four; a setting
  (`gaming_face_size`) for his own eye.
- **The game closer keeps the webcam as it is,** laid back over the closer picture. The game's camera turns while he talks, so a picture of the start,
  the middle and the end shows whether the thing he means stays in it. The first try lost a burning car after half a second.
- **The storyboard also shows the reactions that stayed small, and why.** The critic got four new kinds of mistakes for gaming videos.
- **Found on the way:** in a saved preview of any video, a text pop-up after the first half minute was never seen. Fixed, with a test.

**After the last check (25 Dec 2026):** the check piece showed two faults, and both were corrected: lines of one or two words were not read as lines, and a
closer picture was only checked against the look every 2 seconds. What the check found otherwise is in [task.md](task.md), "Result".
