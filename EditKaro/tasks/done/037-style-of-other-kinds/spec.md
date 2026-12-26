# Spec EK-037: Learn how gaming and podcast channels you like edit

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked" (measuring how a video is edited; face
   detection in small pictures).
2. Check that the facts below still hold: the code as it is today, YouTube's downloads.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- **Measured, not watched.** In [EK-030's research](../../done/030-stream-to-youtube-video/spec.md) a model that watches video called nearly every
  movement "instant", while code found one-frame, quick and slow ones in the same video. So every number here comes from code; the helper only names
  what code can't (is this text a joke or the game's own?).
- **The mistake to avoid:** in one of those eight videos a cartoon character's face was counted as the player's. A face counts only when its print is
  the player's.
- The numbers of today (`EditKaro/docs/knowledge/gaming.md`): the face from 13 % of the height to 20-27 % (1.5 to 2 times), 40 % at the strongest; 1
  to 3 seconds; 0.7 to 3.4 times a minute; about 13 cuts a minute.
- **No new model.** Everything needed is installed: face detection and face prints (OpenCV's YuNet and SFace), `gamecam.find_webcam`, shot cuts
  (`shots.detect`), text on screen (rapidocr), voice prints (`whotalks`), laughs and screams (sound events), the words (`transcribe`).
- The videos: downloaded small (480p) as the style card does today, measured, deleted. Only numbers stay. They are other people's work: nothing of
  them is shown, kept or published.

### The code today (`EditKaro/editkaro/`)
- `style.py`: `--add <channel>`, `add_channel` (needs his yes; the name goes only into `styles/<niche>/sources.json`, which git ignores),
  `latest_videos`, `download`, `measure`, `--card`, `--show`, `--override FIELD=VALUE --why`, `--confirm`, `--redo`, `--keep-videos`. A link to one
  video isn't taken.
- `stylecard.py`: `video_numbers`, `combine`, `per_channel`, `make`, `render_md`, `override`, `confirm`. The card (`style.json`, `style.md`) is in git
  and says channel-1, channel-2.
- `common.py`: `CARD_GENRES = {'movie-review': ('review', 'talking-head')}` (325), `card_fits(niche, genre)` (347). A folder called `gaming` already
  "fits" the genre `gaming`. But the card itself is chosen by **one** setting for all videos, `"style": "movie-review"` (`broll.py` 320, 377, 588;
  `polish.py` 258-263): a gaming card would never be read.
- The numbers a card would change (all constants or settings today):
  - `facemoves.py`: `PER_MIN` 3, `APART_S` 6, `TIMES` (1.5, 2.2), `STRONGER` 1.15, `IN_S` .35, `OUT_S` .3, `CREEP_S` 2.5, `BIG_MOST` 2, `GREY_APART`
    180; the choice glide / jump / creep by what happened.
  - `gameviews.py`: `LONGEST` / `SHORTEST` 3.0 / 1.0, `ZOOM` (1.2, 1.5), `ZOOM_DEFAULT` 1.3, `TRY_TEXT_S` 2.5, `SOUNDS_PER_MIN` 1, `share_of(cfg)`
    (`"gaming_face_size"`).
  - `twoviews.py`: `HOLD_S` 3.0, `LEAST_S` 2.0. `whotalks.py`: `AFTER_S` .25, `SHORT_S` 1.2, `YES_S` 2.5, `BOTH_S` 1.5, `QUICK` (5 changes in 10 s),
    `LOOK_S` (.7, 1.7), `LOOK_APART_S` 20.
- The skill `style-card`, the helper `editkaro-style-analyst`, `docs/phase-2-style-card.md`.

### The evidence
The trial programs of EK-030 and the list of its eight videos are on this computer only, in `../../done/030-stream-to-youtube-video/` under `private/`
(git ignores it): `facefast.py` (the face 5 times a second and every frame around a change), `watch.py`, `strip.py`, `kept.py`, `sources.md`. Start
from `facefast.py`; never copy a name out of there.

## The plan
**The heart of it:** a card for another kind has its own measures and a short list of *lines*. A line is: the number's name, what EditKaro does now,
what the videos do (middle, lowest, highest, how many examples), the value it would set, and `"use": false`. Only `--confirm` turns `use` to true. One
function reads them everywhere: `stylecard.number(genre, name, default)` returns `default` unless the kind's card has that line in use. Order: what he
says for this video, his preferences, `settings.local.json`, the card, EditKaro's own number.

### Phase 1: single videos, the card per kind, and gaming measured
1. **Links to one video.** `style <niche> --add "<link>"` takes a channel or a video. A video is stored in `sources.json` as `video-1`, `video-2` ...;
   the card says only that. No age or length rule for a video he chose himself.
2. **The card by the video's kind.** `common.card_for(genre)`: `movie-review` for the genres it speaks for, exactly as today (`"style"` is still read
   first); for `gaming` and `podcast` the folder of that name when it has a confirmed card. `"style_by_kind": true` in settings.json.
3. **`stylekinds.py`** (new): `measure_gaming(video)`.
   - *The player:* `gamecam.find_webcam` on calm stretches gives the resting box. The player's face print is the most frequent one inside it. A face
     elsewhere, or with another print, is not his.
   - *The face's height* 5 times a second; around every change of 15 % or more, every frame. A rise over 1.25 × the resting height for at least 0.4 s
     is one moment: size before and after, how long, how it came (within 2 frames: jump; up to 0.6 s: glide; longer: creep), how it went.
   - *What grew:* the picture outside the webcam compared before and after. Grew too: the whole picture moved (what EditKaro does). Didn't: only the
     webcam's box grew. Said in the card; it changes nothing.
   - *What came before,* up to 1.5 s: a scream, a laugh, a loud moment, a fail on the game's screen (`gamecut.fails`). Gives "which movement for what".
   - *The game closer:* the game's part grows without the face: how many times, how large, how long.
   - *Text:* words outside the webcam that come and go within 5 s and are not part of the game's fixed display. This stays **rough**: the helper looks
     at the sheet and says which are the editor's.
   - *Sounds and cuts* as the style card counts them today; in a game, cuts are counted on the webcam's picture (his head jumps), since the game's own
     picture jumps too. See how EK-030's trial did it.
4. **The numbers put together.** A line gets a value only with at least 2 videos and 20 moments; else "too few to tell". The value is the middle one,
   kept inside limits that are safe to look at (a table in the code: the face at most 45 % of the height, 0.5 to 6 moments a minute, 0.8 to 5 s, zoom
   at most 1.6).
5. `style gaming --card` writes `style.json` / `style.md`; `--show` prints the three columns.

**Done when:** a made-up gaming video (moving picture, a small face in a corner, known growths) gives every number back within 10 %; the videos of
EK-030, measured again on this computer, give numbers close to the ones in `gaming.md` (within a fifth; where not, find out which one was wrong).
Nothing in any edit has changed.

### Phase 2: podcasts measured
1. `measure_podcast(video)` in `stylekinds.py`. The people: their face prints, grouped over the whole video. Each shot gets a view: one person (who),
   two halves side by side, both in one wide picture, something else.
2. Who talks: the voice prints of `whotalks`. A voice belongs to the face that is alone on screen most often while it talks; not clear for a voice:
   its moments are left out, not guessed.
3. The numbers: how long a view stays (middle, shortest, longest); the share of time and how often the listener is shown while the other one talks,
   and for how long; the share side by side and wide, and what brings it (both talk, a laugh); how long after a new voice the picture changes; what is
   shown while they talk in quick turns; names on screen: when and how long.
4. More than two people: measure, but only what is about "the one who talks" and "the others" goes into the card.

**Done when:** a made-up podcast (two still faces with moving mouths and two voices, a known plan of views) gives its plan back; a real free talk is
looked at by eye beside its numbers.

### Phase 3: the card changes the edit, after his yes
1. Put `stylecard.number(...)` in the places listed above, one file per commit. With no card, or `"style_by_kind": false`, each gives today's number:
   a test compares all of them.
2. `style gaming --confirm` asks nothing by itself: it prints the table and waits; `--confirm all` or `--confirm 1,3,4` writes his yes with the date.
   `--override <name>=<value>` and `--override <name> --off` as in the review card.
3. The skill's words for him: the table in simple words ("your webcam grows 3 times a minute now; in these videos 1.6 times"), one recommendation, one question.
4. **The comparison:** one stretch of 2 minutes of a gaming project he has, before and after, as two small videos side by side. Only when he asks for
   it (it is a render).
5. The storyboard says in one line when a card's numbers were used. The critic is told, so it doesn't count "seldom" as a mistake.

**Done when:** with a made-up confirmed card the edit of the made-up gaming video follows it; without it the edit is the one of today, to the clip.

One commit after every numbered step. One phase per window. **Without his links** phases 1 and 2 can be built and tested completely; the card itself waits.

## Tests
New `tests/test_style_kinds.py`, and `tests/test_gaming_views.py`, `test_face_moves.py`, `test_views.py`.
- Made-up videos: growths by jump, glide and creep; a second face (another print) that grows and must not count; text that belongs to the game; a
  podcast with a known plan.
- "Too few to tell"; the limits; the order (message, preferences, settings, card, default).
- The review card: `style.json` read, chosen and shown as before; `card_fits` for every genre.
- No name or link in `style.json` or `style.md` (a test looks for `http` and for the names in `sources.json`).

## Docs to update
`docs/phase-2-style-card.md`, `docs/usage.md` (`style`, `"style_by_kind"`), `docs/knowledge/gaming.md` (which numbers a card can change),
`docs/future-enhancements.md` (section 1: what is there now), `BE-SMART-USER.md`, the style-card skill and the `editkaro-style-analyst` helper (the
two new kinds), the polish and full-edit skills (one line), `data/editing-playbook.md` (gaming, podcast: "a confirmed card wins"), `CLAUDE.md`,
`CHANGELOG.md`.

## Cost and risk
- Three windows. The measuring runs on the card, one video at a time (it is a heavy job). Claude: one helper per reference video, once.
- **A small face in a small picture:** 13 % of 480 lines is 62 points, enough to find a face. When it is lost often (under 60 % of the frames),
  download that video at 720p once.
- **Few videos say little.** 2 or 3 videos of one editor are his habits, not a rule. That is what he wants, but the card says how many examples stand
  behind each line.
- **A number can fit their game and not his** (a slow story game, a fast shooter): the kind of game is written into the card, and the yes is line by line.
- YouTube may ask for a login: the rules in `CLAUDE.md` for that.

## Changes while building
- **`stylecard.number(...)` became `stylekinds.in_use(...)`:** one small dictionary of the lines in use for this video, handed on as `look`; empty = today's numbers. One place decides who
  wins, not each number for itself. The table is in `stylekinds.py`, the measuring in `gamestyle.py`, the side by side in `stylecompare.py`.
- **How many examples:** "how often" needs 2 videos and 20 minutes, "how large / how long / which" 2 videos and 20 examples; the closer game at least 5 seen.
- **A yes counts only for videos begun after it** (as with his rules, EK-035), else an old edit would change its look at the next build. One video: project.json `"style_by_kind": true` / `false`.
- **Not measured, and said so:** the editor's sounds, slow zooms, zooms of the game alone: code can't tell them from the game's own. Cuts, black and white, "leaned in", whether the picture or only the
  webcam grew: told under the table, they change nothing.
- **The number he said yes to is kept beside the measured one:** measuring again never changes an edit.
- **"How often" is a limit for the whole video,** and the old limit in one minute stays: he laughs when it is funny, not on a clock.
- **His own rules (EK-035) win line by line:** a rule about how long his face stays or about a movement takes that line of the card out for the video.
- **No new model or package.** Step 0, 26 Dec 2026: the face finder in use reads faces from about 10 to 300 pixels (https://huggingface.co/opencv/face_detection_yunet), a newer copy
  (https://huggingface.co/pollen-robotics/face_detection_yunet_2026may) shows no better accuracy; one scale between two pictures: `estimateAffinePartial2D`, as OpenCV's forum recommends
  (https://forum.opencv.org/t/measure-pan-rotate-and-resize-between-frames/16149).
- **The movements are laid against EditKaro's own curves,** so a measured number can be used as it is.
