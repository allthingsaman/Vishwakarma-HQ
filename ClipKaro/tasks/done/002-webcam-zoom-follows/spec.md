# Spec CK-002: Webcam zoom v2 (tighter, follows the people inside a clip)

- **Written:** 19 Dec 2026
- **Research last checked:** 19 Dec 2026 (CK-001's check: YuNet is still the usual light face finder)
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first. This spec says how. A better way found while building goes under "Changes while
building"; a change to *what* needs the owner's yes.

## Step 0: research again
Done with CK-001 the same day; nothing new is needed (OpenCV and ffmpeg only).

## What we know
### The code today (after CK-001)
- `clipper/facecam.py`, `zoom_box()`: one box per clip from faces sampled every 2.5 s. It adds shoulder room beyond
  the webcam's edge and counts it, so a person at the edge stops the zoom. It is capped at 1.4x.
- `clipper/cut.py`, `cam_zoom_for()` and `build_clip()`: one webcam box for every piece of the clip. Each piece (the
  pieces between pause cuts) is its own ffmpeg input with its own filter chain.

### The evidence
His GTA 6 stream of 19 Dec 2026, clip 43: the right man's face ends at pixel 415 of a 454 px webcam; the left man's
face starts near pixel 150 for the first 8 seconds and near 200 after that.

## The plan
1. `clipper/facecam.py`:
   - Faces are looked for about every second of every piece (at least once per piece), sure faces only (0.85).
   - A person whose face is lost (head turned) is kept at the place where he was last or next seen, within 3 seconds.
   - The box needed at each moment: everyone, with about half CK-001's room (sides 0.5, above 0.4, below 0.6 face
     heights), cut at the webcam's edges first, then given the webcam's shape. No zoom cap; below 1.05x the whole
     webcam.
   - Framings: a new one starts when the needed box grows or shrinks by 8% of the webcam's width or more, and the
     current one has held for 3 seconds. Each framing's box covers every moment in it, so nobody is cut off inside it.
     The switch goes to a jump cut within 1.5 s, else to a pause between words within 1 s.
2. `clipper/facecam.py`, `filter_chain()`: a piece with more than one framing splits its webcam picture with
   `trim`, crops each part, and joins them with `concat`; the timestamps start at zero first.
3. `clipper/cut.py`: `cam_zoom_for()` builds the framings from the clip's pieces (as `build_clip` snaps them) and
   passes them per piece; it prints the zoom range and the framings; the clip's meta keeps them.

## Tests
`tests/test_clipkaro.py` on made-up face boxes: a person at the edge still zooms; a move makes a second framing; a
small move does not; no framing is shorter than the hold time; a lost face is kept; a switch moves to a jump cut;
the trim/concat filter is built for two framings; the settings switches still work.

## Docs to update
`docs/usage.md`, `docs/troubleshooting.md`, `docs/architecture.md`, `docs/since-v1.1.md` (CK-001's entry updated),
`CHANGELOG.md`, the clip-video skill.

## Cost and risk
- One window; code only, about 5-8 s a clip.
- A switch in the middle of a sentence can be noticed; that is why it prefers jump cuts and word pauses.
- A face that is never seen in the whole clip still can't be kept.

## Changes while building
- Room below the faces 0.2 face heights (0.6 blocked the zoom: the webcam is wide); above 0.3.
- A framing's box leaves out the most extreme tenth of its moments (one moment of leaning out loosened a whole framing).
- A remembered (turned) head gets half a face height more room at each side; with fewer faces than the clip's usual
  count, the nearest sighting counts however long ago.
- Hold time 4 s instead of 3 s.
