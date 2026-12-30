# Spec CK-009: Face on top, game below

- **Written:** 29 December 2026
- **Research last checked:** 30 December 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   above all, how much of the top and the bottom Shorts, Reels and TikTok cover today.
2. Check that the facts below still hold: the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- 45 gaming Shorts of seven channels, about one picture a second: face on top in 36, captions on the line between the
  face and the game in one channel, no captions at all in two.
- `clipper/layout.py` already keeps the strictest numbers of the apps: the top 210 to 230 px and the bottom 484 px of
  1920 can be covered.

### The code today
All in ClipKaro at `5c82b47`.
- `clipper/facecam.py:19` `TOP_H = 1150`: the game's height, on top. The webcam gets the other 770 px.
- `clipper/facecam.py:242` `geometry()`: every position. `caption_y` is just below the seam (1160).
- `clipper/facecam.py:270` `filter_chain()`: `[top][bot]vstack` puts the game above the webcam.
- `clipper/cut.py:809`: the shot's `focus` is the middle of the game. `:893` saves `layout` and `caption_y`.
- `clipper/cut.py:982` `facecam_layout()`: finds the webcam and prints "Gameplay on top, cam below".
- `clipper/plan.py:656`: emojis go beside the caption first, because the game's own subtitles sit above the seam.
- `clipper/layout.py` `TITLE_LINES`: the hook title starts in the upper part, which is now the face.
- `clipper/broll.py` `frames()`: "fit" shows its picture in the upper half, which is now the face.
- `parts` keeps the user's wishes in project.json `"wish"`.

### The evidence
The project `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/` (a round webcam). A second video with a 16:9
webcam is needed for the other shape.

## The plan
1. **The setting.** `"facecam_order": "face_top"` (new default) or `"game_top"` in `common.py`; `cut --order face-top |
   game-top` for one video. The order used is saved in project.json, so the Studio and "make clip 3 again" keep it.
   A project that already has clips in the webcam layout and no saved order counts as `game_top`.
2. **The positions.** `geometry(..., order)`: with the face on top the webcam's panel is y 0 to 770 and the game 770 to
   1920. The margins turn around with it: 50 px towards the seam, 30 px at the outer edge. A 16:9 webcam, which does
   not fill the height, sits near the seam, away from the apps' buttons at the top. `caption_y` is just above the seam (760).
3. **The filter.** `filter_chain` stacks the two the other way round. With `game_top` its text is the same as today,
   letter for letter.
4. **What else looks at the order:** the shot's `focus`, the emojis' first place, the hook title (under the captions,
   over the game), b-roll "fit" (over the game, not over the face).
5. **The skill.** "game on top", "face below", "me below" → `--order game-top`; "face on top" → `--order face-top`.
   The line `cut` prints names the order used.

## Tests
- Unit tests in `tests/test_clipkaro.py`: both orders for a round, a 16:9 and a 4:3 webcam (nothing outside the picture,
  no overlap with the caption line); `game_top` gives today's filter text; an old project keeps its order; the setting,
  the option and the saved wish in the right order of strength (message, then project, then setting).
- On real files: three clips of the project above, into a folder of their own. `qa` finds no caption over a face.
  Look at pictures of each clip before showing them.

## Docs to update
README (the gameplay part and its picture), `docs/usage.md`, `docs/user-guide.md`, `docs/architecture.md`, the skill,
`CLAUDE.md`, CHANGELOG, `docs/since-v1.1.md` (marked ↔, different on purpose, with the way back).

## Cost and risk
- No extra Claude usage and no extra time per clip.
- The game's own subtitles sit at the bottom of its picture. With the game below, the apps' title text can cover them.
  Today they sit right above the seam. If that hurts on real clips, move the game's crop up a little.
- PostKaro's posted clips and drafts are finished files and do not change.

## Changes while building
Checked again on 30 December 2026: no app publishes safe zones for normal posts, guides still disagree, and face on
top with the captions on the line between is still a common layout. The numbers in `layout.py` stay.

- **The order of an old video** is also read from its clips: each clip now notes its order, so a video that lost the
  note in project.json still keeps it. A clip without the note counts as game on top.
- **The margins turn around with the order:** `"top"` in `facecam_margins` is the side towards the captions and
  `"bottom"` the outer edge.
- **The "LATER" label** (off unless asked) sat at the top, on the face now. It goes under the webcam.
- **A "fit" b-roll picture** first came out in the middle of the screen, behind the captions (the old filter took the
  smaller of "centred" and "this far down"). Fixed, with a test that renders both places.
- **A compilation** carries the saved order of its first video.
- **The game's own subtitles** now sit at the very bottom of the clip, where the apps write the title. The crop was
  not moved: the game panel already shows the whole height of the game, so moving the lines up would mean zooming
  in or an empty strip. To look at on a phone.
- **The 16:9 webcam** was checked on a made-up video (a webcam rectangle pasted over the Lucia stream), not on a
  real stream.
- **The pictures:** the README's gameplay GIF is new, made from the Lucia stream. The other pictures of gameplay
  clips still show the game on top; the README says so.
