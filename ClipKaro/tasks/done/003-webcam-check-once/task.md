# CK-003: Webcam zoom only where it is needed (a quick check once per video)

- **Status:** done (19 Dec 2026)
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 19 Dec 2026, in a ClipKaro window, after CK-002
- **Approved:** 19 Dec 2026: "yes, build the quick once-per-video check, And I think it should be on by default for
  all the mode, basic, advanced and standard. because if it's not using Claude usage, then I am fine with that."
- **Spec:** [spec.md](spec.md)

## What you want
Most of his streams have the webcam framed well; the GTA 6 stream of 19 Dec was the exception. In his words: "we
didn't want to apply this feature for all of the videos, clips, because they may not need it, and if the time it will
consuming, it just consume more time."

- Once per video, a quick look at the webcam decides: empty space in it, then every clip gets the webcam zoom
  (CK-002); the people fill it, then the whole video keeps the full webcam, as before CK-001, with no work per clip.
- On by default in every mode (quick, standard and deep): it uses no Claude.

## Why
CK-002 searches every webcam clip for faces (about 5 seconds a clip) and can zoom a well-framed webcam slightly.

## Done when
- `cut` prints one line per video: the webcam is well framed (no zoom) or has empty space (zooming), with the zoom
  it would need.
- His GTA 6 stream still zooms; a well-framed webcam costs about 4 seconds once and keeps the full webcam.
- `python run.py test` passes, with new tests.

## The way back
`"cam_zoom": "always"` in settings.json: every clip is checked, as in CK-002. `"cam_zoom": "off"`: never.
`"cam_zoom": true` on one clip in clips.json: that clip is checked whatever the video check said.

## Not in this task
Nothing else.

## Result
19 Dec 2026. ClipKaro commit `2cdc79b` on `develop`, released in v3.2 (`4f3b76b`).

- On his GTA 6 stream the check looked at 15 moments in 2.5 seconds and said the webcam needs 1.46x, so the clips
  zoom, as before. The answer is kept in the project, so it runs once per video.
- A well-framed stream was tested only with made-up faces (no such stream is on the laptop now); his testing guide
  asks him to check one.
- Tests: 243 pass (`run.py test --full`), 5 new.
