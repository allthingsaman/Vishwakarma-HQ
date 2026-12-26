# Spec EK-035: Learn from my edit: who is on screen

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Look at the newest `CHANGELOG.md` of DaVinci Resolve's scripting (in Resolve's own folder, `Support/Developer/Scripting/`): can a script read
   moving values (keyframes) of a clip now?
2. Check that the facts below still hold: the code as it is today, and whether a real saved edit exists by now
   (`~/.cache/editkaro/resolve-snapshots`).
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Read in Resolve's own files on this computer (`README.md` of 16 Nov 2026, `CHANGELOG.md` of 27 Nov 2026, version 21.2.1):
- `TimelineItem.GetClipEnabled()` is there (a clip switched off with D), and `GetIsTrackEnabled` for a whole track.
- `GetProperty()` gives Pan, Tilt, ZoomX, ZoomY, CropLeft/Right/Top/Bottom, Opacity and more, **one value each**. Nothing reads the moving values of a
  clip. So a zoom he moves by hand inside a clip can't be learned; EditKaro's own moves are clips of their own and can.

No outside tool or model is needed.

### The code today
- **`resolve_save.lua` saves enough already:** for each clip its track, start, length, place in the file, `enabled`, all the values above, the path;
  each track's `enabled`. His timeline ("v1") and EditKaro's untouched one ("v0"). Nothing changes there.
- `learn.py` `learn()` (1004): `alongside.resolve_tracks(timeline)` names the tracks of the second recording; clips on them are dropped from both
  sides, with the note "two recordings at once: which of the two is shown is not compared". **This is the place.**
- `plan_items()` (355), used when v0 is not in the project, says `'enabled': True` for every clip. `edit.json` has `"off": true` on those that are
  switched off: read it.
- **Gaming:** `category()` (481) calls every clip with `view` "view": the large faces (`F01`), but also `Z1 your webcam`, which only belongs to a
  closer game. A large face without a movement is two clips (`F01 behind your face` on V2, `F01 your face large` on V5), so it counts twice. What the
  timeline knows and `learn` drops: `move` (glide, jump, creep), `why` (the reason in words).
- **Two recordings:** `timeline['together']['views']`: `f0, f1, view` (`first`, `second`, `corner`, `both`), `why`, `id`, `corner`. In Resolve: V1 the
  first recording, V2 the second (switched off where it isn't shown), V3 he in the corner or side by side. Sizes come from `export.box_transform()`
  and `box_crop()`.
- `Mapper` (441) finds a moment of v0 in v1, also when he cut in between.
- `findings.py`: kinds `made_up_reaction`, `missed_reaction`, `wrong_view`, `covers_work` are there; `from_final_edit()` (310) doesn't use them.
  `rulefacts.py`: an offer at `MIN_VIDEOS = 2` or `MIN_IN_ONE = 3` places: exactly what is asked. Its text would be "Watch for: a real reaction whose
  face stayed small": too vague, no reason in it.
- **A written rule alone changes little here:** the large faces are offered by code (`gameviews.moments()`), the views are chosen by code
  (`twoviews.wants()`, `whotalks.py`). Claude can still answer "no" to a face, but code must know the rule too.

### The evidence
None real: Resolve was never opened with a gaming edit or two recordings. The list of what is missing comes from reading the code on 26 Dec 2026.

## The plan
### Phase 1: seen and told
1. **`viewlearn.py`** (new), called from `learn()`. Its core is one function for both kinds: `shown(items, tracks, W, H)` -> the picture a viewer
   sees, as stretches. At each edge: the highest clip that is switched on, on a track that is switched on, with opacity over 50 %; then what it is
   (first recording, second, a large face) and how (full, half, corner and which one, from zoom, position and crop). Differences under half a second
   are no change.
2. Both sides are read that way: v0 and v1. v0's stretches go through `Mapper`. A stretch he cut out is no change of view. A change of his cut alone
   gives no line: test it.
3. **Gaming, one line for each moment, not each clip:** `F01` with all its clips is one. Compared: gone or switched off; longer or shorter by 0.4 s;
   another movement (his own clip in its place); and his own large face: V1 zoomed so that his webcam's box (from `gameviews`) comes closer to the
   middle, a copy of an `F` clip, or the webcam cut out and enlarged. With the reason: from `polish-input` / `views` for the ones EditKaro knew (also
   the "maybe" smiles, `M01`), else "nothing noticed there". `Z` clips are left out here: they follow the game's zoom.
4. **Two recordings:** who was shown, who is shown now, how long, and EditKaro's `why`. The corner: moved, bigger, smaller, gone. Side by side: as a
   view of its own.
5. **A blurred private place he uncovers** (another file on V2): told as a fact with a warning before upload. Never counted, never a rule.
6. `changes.json` gets `"views": [{at, seconds, kind, was, now, why, move, id}]`. These clips leave the old lists (`clips`, `yours`, `zooms`), so
   nothing is told twice; the old line "Fewer large pictures of your face over the game" goes. The note "is not compared" goes. The report gets the
   part shown in the task, names from `together['names']`.

**Done when:** made-up saved edits of both kinds give exactly the expected lines, and an unchanged one gives none.

### Phase 2: offered, and followed after a yes
7. `findings.from_final_edit()`: a large face removed -> `made_up_reaction`; added -> `missed_reaction`; another person or the screen -> `wrong_view`;
   corner moved -> `covers_work`. New kinds for length and movement: `reaction_length`, `reaction_move`. Findings of earlier videos stay as they are.
8. Findings get a column `detail` (the reason or the direction: `smile`, `laugh`, `listener`, `corner:top left`, `longer`). `rulefacts.patterns()`
   groups by kind **and** detail when there is one: three removed smiles are one pattern; a smile, a laugh and a shock are none. The same three lines
   in one repeated passage count once (`_place`, as today).
9. **Plain rule texts**, a small table: `made_up_reaction/smile` -> "Don't make my face large for a small smile"; `wrong_view/listener` -> "Show the
   one who listens less often" or "more often"; `covers_work/corner:top left` -> "Put me in the top left corner"; `reaction_length/longer` -> "Let my
   large face stay about 2.5 seconds". Opposite changes (he removes two and adds two smiles) give no offer. Reach: that kind of video (`kind:gaming`,
   `kind:tutorial`, `kind:podcast`), or this project when there is only one.
10. **What code follows.** An accepted rule of this family keeps a small `"set"` beside its text in `library.db`, read by `rulefacts.view_rules(pdir)`
    in one place:

| Set | Who reads it |
|---|---|
| `faces_off: ["smile", "dry"]`, `faces_more: ["shock"]` | `gameviews.moments()` and `maybes()` |
| `stay_s: 2.5`, `move: {"laugh": "jump"}` | `gameviews`, `facemoves.offer()` |
| `corner: "top left"` | `twoviews.corners()` (still away from what he works on) |
| `hold_s: 4.0`, `listener: "less"`, `face_off: ["intro"]` | `twoviews.settle()` and `wants()`, `whotalks.py` |

Each has its limits (a view never under 2 s, at most 3 large faces in a minute). What fits none of these stays a written rule for the helper, and
the offer says so: "Claude will watch for it".
11. The storyboard's line for a face or a view it changed ends with "(your rule R12)". His click on one place wins over a rule. Taking a rule back
    (`learn --retire`) removes its `"set"` too.
12. His test video stays parked, as today. `"learn_views": true` (false = the note of today, nothing compared).

**Done when:** three removed smiles in a made-up edit give one offer; after the yes a new made-up gaming edit has no large face for a smile; the same
for one rule of two recordings; nothing changes without a yes.

### When his first real edit is there
13. `learn` on it, read together with him: is every line true, is one missing? Correct the limits (half a second, 0.4 s) with what is found. This may
    be weeks after the building; the task stays open on `docs/test.md` until then.

## Tests
- New `tests/test_viewlearn.py`, with made-up saved edits in the form of `resolve_save.lua` (two people called Ram and Sita): switched off with D,
  deleted, a whole track off, trimmed, corner moved, half and half made full, his cut in between, a cold open that shows the same moment twice, v0
  missing (then `edit.json` with `"off"`), nothing changed.
- `test_learn.py`: every old case gives the same result. `test_learning.py`: two places no offer, three an offer, two videos an offer, opposites none,
  `detail`, retire removes the `"set"`.
- `test_gaming_views.py`, `test_views.py`: each `"set"` is followed and stays in its limits; without rules the result is the same as before.

## Docs to update
`docs/usage.md` (`learn`), `docs/user-guide.md`, `docs/architecture.md`, `docs/knowledge/gaming.md`, `docs/test.md` (the two edits he makes), the
skills `edit-video`, `full-edit` and `polish`, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
- **Size:** medium. Phase 1 is most of the work, phase 2 touches more files. No downloads, no graphics card, hardly any Claude usage.
- **Risks:** he does it in Resolve in a way nobody thought of (a compound clip, a new track on top): then the line says "something else is on screen
  at 3:10", and nothing is learned from it. A wrong rule (only after his yes, limited to the kind of video, taken back in one step). A new column in
  `library.db`: add it the way the earlier ones were, with a copy of the file first.
- **Honest limit:** without a real edit of his, "it works" means "on made-up edits".

## Changes while building
**Step 0:** the facts still hold. A script still can't read moving values. `~/.cache/editkaro/resolve-snapshots` is empty: no real saved edit.

**1. Seen and told**
- What is compared is what a viewer sees in the recording's own time, not clips one by one: he can switch off, delete or cover, it is the same change.
- The clips are known by their file, not by their track. The second recording's times are read from the tracks EditKaro laid, not from "shift" and "speed": so it also works with
  several files for a side (EK-036).
- `resolve_save.lua` got one line after all: a clip without a file is marked `nested`, so a compound clip is recognised, whatever it is called.
- More kinds than planned: his face at another place or size on the screen, and a moment changed only in the opening. Both are told, neither is learned.
- A view beside a changed one is not told a second time. A view only made longer teaches "views stay longer" only when it was under 6 seconds.
- Without EditKaro's timeline in the project, `plan_items` now reads the switched-off clips and the crop from `edit.json`.
- Found on the way: the black-and-white copies of the teaser were told as "yours: B-roll" (mended).

**2. Offered and followed**
- The column is called `follows`, not "set" (a word SQL keeps for itself). `library.db` is version 12: `findings.detail`, `findings.value`, `rules.detail`, `rules.follows`; a copy of
  the file is made first, as for every new version. **Another branch that also makes version 12 must take 13.**
- Reach: always the kind of video, also from one video (the spec said this project only). A rule for one finished video would help nobody: the task wants the next one to follow.
- A rule counts only for videos begun after it was made. So a rule never changes a video he already has, also when it is built again.
- The seconds in a rule are the middle one of his, inside limits (his face 1 to 4 s, a view 3 to 8 s, the corner 20 to 50 % of the height).
- Opposites: more than a third as often the other way = no offer.
- When he takes a change back in Resolve and learns again, that finding stops counting.
- Other words for a rule later (`--change`) drop the part code follows, unless they name a number; `learn` says so.
