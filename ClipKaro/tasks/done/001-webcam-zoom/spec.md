# Spec CK-001: Webcam zoom (no empty room in the webcam)

- **Written:** 19 Dec 2026
- **Research last checked:** 19 Dec 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Done on 19 Dec 2026 (see Research). The owner asked to keep Claude usage low, so it was one search.

## What we know
### Research
- YuNet (OpenCV's `FaceDetectorYN`) is still the usual light face finder on a processor in 2026: LearnOpenCV's face
  detection tutorial (updated July 2026, https://www.learnopencv.com/face-detection-opencv/) uses it as its main path.
- It is known to be weaker on small faces. A webcam on a stream is small (in his stream 454x260 pixels), so the
  webcam picture is enlarged to 640 pixels wide before looking for faces.
- ClipKaro already ships YuNet (`clipper/reframe.py`, `_faces`), so nothing new is installed.

### The code today
- `clipper/cut.py`, `facecam_layout()`: finds the webcam box once per video and the layout geometry.
- `clipper/cut.py`, `build_clip()`: passes the same webcam box to `facecam.filter_chain()` for every clip.
- `clipper/facecam.py`, `filter_chain()`: crops the webcam box and scales it into its place in the clip.
  Nothing looks at where the people are inside the webcam.

### The evidence
- His GTA 6 stream of 19 Dec 2026 (its project folder in ClipKaro's `output/`, on his laptop):
  the two players fill about the right two-thirds of the webcam.

## The plan
1. `clipper/facecam.py`:
   - `zoom_box(faces_per_sample, cam_w, cam_h)`: a pure function on face boxes (easy to test).
     It keeps faces of a normal size that are seen in more than one sample (a poster on the wall is smaller and
     drops out), draws one box around everyone with room for hair, shoulders and hands, gives it the webcam's own
     shape (so the webcam's place in the clip does not change), and keeps it inside the webcam.
     No zoom below 1.15x (not worth it); never more than 1.5x (the webcam is often small on a stream, and more zoom
     makes it soft).
   - `clip_zoom(video, cam, ranges, sheet)`: samples the clip's webcam about every 2.5 s (6 to 16 frames), finds the
     faces, calls `zoom_box`, and draws the box on one webcam picture in `frames/cam-zoom/NN.jpg`.
     A round webcam gets no zoom.
2. `clipper/cut.py`: for each clip in the facecam layout, `cam_zoom` from settings.json (`auto` / `off`) and the
   clip's own `"cam_zoom"` (false, or a box `[x, y, w, h]` in video pixels) decide; the zoomed box replaces the
   webcam box for that clip only. It prints `webcam zoom 1.35x`.
3. `clipper/common.py` and `settings.json`: `"cam_zoom": "auto"`.

## Tests
- Unit tests in `tests/test_clipkaro.py` on made-up face boxes: two people on the right two-thirds give a zoom
  between 1.15x and 1.5x on the right; people who fill the webcam give no zoom; no faces give no zoom; a small face
  (a poster) is left out; a single far face is capped at 1.5x; the box always keeps the webcam's shape and stays
  inside it; the setting `off` and a clip's `"cam_zoom": false` turn it off.
- The check on real files: his GTA 6 stream, cut again; look at `frames/cam-zoom/*.jpg` and a few clips.

## Docs to update
`docs/usage.md` (the setting and the clips.json field), `docs/since-v1.1.md` (different on purpose, with the way
back), `CHANGELOG.md`, the clip-video skill (section 3, one line).

## Cost and risk
- One window. No Claude usage on runs: code only, about 2-4 s per clip on the processor.
- Risk: a face found on a poster or a game picture inside the webcam box. Size and repeat checks keep it out, and
  the most it can do is a smaller zoom.
- Risk: the zoom softens a small webcam. Capped at 1.5x.

## Changes while building
- Limits 1.12x to 1.4x instead of 1.15x to 1.5x, and a face counts only when the finder is at least 0.85 sure:
  both found on his stream (see the Result in task.md).
- Room around the faces tuned on his clips: 0.9 face heights at the sides, 0.5 above, 0.8 below (1.3 below gave no
  zoom at all, because the webcam is wide).
