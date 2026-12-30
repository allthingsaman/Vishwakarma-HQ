# CK-009: Face on top, game below (the new default for gameplay clips)

- **Status:** done
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 29 December 2026, in the talk about gaming clips
- **Approved:** 29 December 2026: "So let's make that our default setting, but user can change that."
- **Spec:** [spec.md](spec.md)

## What you want
In his words: "for my default mode, we keep our face below and the game on top. But as you said, most of the YouTubers
put their face above ... So let's make that our default setting, but user can change that. Like in prompt, if user
specify the game screen should be above and the person should be below, then click karo do exactly that way."

- Clips of gameplay with a webcam show **the face on top and the game below**, with the captions on the line between.
- "Game on top, me below" in the message gives today's layout for that video. A setting gives it for good.

## Why
- 45 Shorts of seven big Hindi gaming channels were watched picture by picture (29 December 2026): the face is on top
  in 36 of them.
- The apps write the title and the channel's name over the bottom of a Short or Reel. Today the webcam sits there, so
  the text covers part of it. On top, the face is clear.

## Done when
- A gameplay clip cut without any wish has the webcam above and the game below, and the captions on the line between.
- "Game on top" in the message, or the setting, gives exactly the picture of today (a test compares the two).
- A video whose clips were already made with the game on top stays that way when one clip is made again, unless he asks.
- `python run.py test` passes, with new tests for both orders.

## The way back
`"facecam_order": "game_top"` in settings.json, or "game on top" in the message for one video.

## Not in this task
- Memes, freezes and the large face at a reaction: CK-010.
- The size of the webcam, its zoom and its margins stay as they are.

## Result
Built on 30 December 2026 on ClipKaro's `develop` (not released yet): `fb3bd7d` (code and tests), `ec3c586` (the b-roll
fix), `e963cd2` (docs and the new GIF), `d4ea446` (a broken picture description in the README). 302 tests pass (8 new), and the
start-to-end test too.

- A gameplay clip now shows the face on top and the game below, with the captions on the line between.
- "Game on top" gives the picture of before: the filter is the same letter for letter, and a clip of the Lucia stream
  cut again came out the same frame for frame.
- Looked at on real clips: three with the face on top (one with a hook title), one with the game on top, one with a
  made-up 16:9 webcam. The face was clear on top and no text or emoji covered it.
- Different from the plan: see the spec's "Changes while building". Still to judge on a phone: the game's own
  subtitles at the bottom.
