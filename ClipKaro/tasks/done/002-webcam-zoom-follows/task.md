# CK-002: Webcam zoom v2 (tighter, follows the people inside a clip)

- **Status:** done (19 Dec 2026)
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 19 Dec 2026, in a ClipKaro window, after looking at the clips CK-001 made
- **Approved:** 19 Dec 2026: "yes, build it with instant switches"
- **Spec:** [spec.md](spec.md)

## What you want
CK-001 zooms the webcam once per clip, and not enough. In his words: "don't care about how zoom it is",
"It should be more cropped, more zoom", and "there is more space left when we move forward in the video, so we have
to handle these kind of things."

- Zoom as far as needed, with no limit: the people fill the webcam, and a cut shoulder is fine.
- When the people move during a clip, the framing follows: an instant switch to the new crop (his choice over a
  glide), at a jump cut where there is one, else at a short pause between words.
- No twitching: small moves are ignored, and a framing holds for at least about 3 seconds.
- Someone who turns his head away is not cropped out.
- Still code only: no Claude usage on any run.

## Why
On one of his GTA 6 streams, clip 43 kept the whole webcam: the man on the right sat against its right edge, and
CK-001 counted room beyond the edge, so the zoom looked too small to bother. In other clips the people moved, and one
box for the whole clip left empty room again later in the clip.

## Done when
- `python run.py cut <project>` prints, per zoomed clip, the zoom and how many framings it used.
- `frames/cam-zoom/NN.jpg` shows every framing of the clip, one webcam picture each, with its box.
- On his stream, clip 43 zooms in, and the later part of a clip where the people moved is framed tighter.
- `python run.py test` passes, with new tests for the edge, the switches, the hold time and a turned head.

## The way back
`"cam_zoom": "off"` in settings.json (the whole webcam, as before CK-001); `"cam_zoom": false` on one clip.

## Not in this task
- A smooth glide between framings (he chose instant switches).
- Round webcams.

## Result
19 Dec 2026. ClipKaro commit `8ccbc57` on `develop`, in v3.1.1 (the push waits for his SSH key to be unlocked).

- On his GTA 6 stream all 47 clips now zoom, with 81 framings in all (zooms from about 1.1x to 1.9x). Clip 43 zooms
  1.30x, then 1.46x after the left player moves at about 9 seconds. Tests: 237 pass, 11 for the zoom.
- The zoom costs about 5 seconds a clip (clip 26: 43 s to cut without it, 48 s with it).
- Different from the spec, all found on his clips:
  - Room below the faces is 0.2 face heights, not 0.6: with more, the wide webcam shape blocked the zoom.
  - A framing's box leaves out its most extreme tenth of moments, so one moment of leaning out doesn't loosen it.
  - A turned head gets half a face height more room at each side.
  - When a moment has fewer faces than the clip usually has, the missing person is kept however long ago he was
    seen (clip 26: a player ducked for more than 3 seconds).
  - Framings hold 4 seconds, not 3 (clip 4 switched too often).
