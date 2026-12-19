# CK-001: Webcam zoom (no empty room in the webcam)

- **Status:** done (19 Dec 2026)
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 19 Dec 2026, in a ClipKaro window, after the clips of one of his GTA 6 streams
- **Approved:** 19 Dec 2026: "yes, build it with auto on by default"
- **Spec:** [spec.md](spec.md)

## What you want
In gameplay clips the whole webcam goes below the game.
When the people sit to one side of the camera, a big part of the webcam shows only the empty room.
ClipKaro should then zoom into the webcam picture, so the people come closer and are seen clearly.

In his words: "left side is empty. So what we can do is we can simply zoom this frame so the two person in the
webcam come closer and be seen visible clearly".

- It must cost no Claude usage on any run: "I don't want to burn lots of token on every run to check this every
  time, even if we have perfect webcam frame for that video."
- Most streamers frame themselves well, so a well-framed webcam stays exactly as it is.
- People change how they sit during a stream, so the zoom follows them clip by clip.
- The webcam keeps its place, size and padding in the clip; only the picture inside it is zoomed.

## Why
In one of his streams the two players sat on the right two-thirds of the camera picture.
Every clip of that stream showed a third of empty room in the webcam, and their faces stayed small.

## Done when
- `python run.py cut <project>` prints `webcam zoom 1.3x` (or similar) for the clips of a webcam with empty room,
  and nothing new for a well-framed webcam.
- The zoomed clips show the people bigger, with no head or shoulder cut off, in the same webcam place.
- `frames/cam-zoom/NN.jpg` shows the zoom box on the webcam picture for each zoomed clip.
- `python run.py test` passes, with new tests for the zoom box.

## The way back
- `"cam_zoom": "off"` in settings.json: the whole webcam, as before.
- In clips.json, `"cam_zoom": false` on one clip turns it off for that clip.

## Not in this task
- A moving zoom that follows people inside a clip (one still crop per clip, so nothing wobbles).
- Round webcams (they keep the whole circle).

## Result
19 Dec 2026. ClipKaro commit `36f340e` on `develop` (pushed), in v3.1.1.

- On his GTA 6 stream, 24 of 47 clips zoom (1.13x to 1.4x); the other 23 already had the people filling the webcam
  well enough. About 2 seconds a clip, no Claude usage. Tests: 233 pass, 7 of them new.
- Different from the spec: the zoom limits are 1.12x to 1.4x (the spec said 1.15x to 1.5x). At 1.5x a clip where one
  player had his head turned away was zoomed too far. Only faces the finder is at least 0.85 sure of count, because
  a picture on his wall was found as a face (0.74, real faces 0.90 to 0.95). The room around the faces was tuned on
  his clips: 0.9 face heights at the sides, 0.5 above, 0.8 below.
- To watch: a player whose face stays turned away for a whole clip is not seen, so the zoom can cut his shoulder.
  `"cam_zoom": false` on that clip fixes it.
