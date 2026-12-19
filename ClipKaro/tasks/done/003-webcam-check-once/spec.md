# Spec CK-003: Webcam zoom only where it is needed (a quick check once per video)

- **Written:** 19 Dec 2026
- **Research last checked:** 19 Dec 2026 (no new tools: OpenCV's YuNet, as in CK-001)
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first. This spec says how.

## Step 0: research again
Not needed: it reuses CK-002's face search.

## The plan
1. `clipper/facecam.py`, `video_check()`: about 15 moments spread over the video (not in break screens), sure faces,
   the box everyone needs at each; the result is the zoom it would need at most moments (the median), or none when
   faces are seen too rarely.
2. `clipper/cut.py`, `with_cam_check()`: settings.json `"cam_zoom"`: `auto` runs the check (kept in project.json with
   the webcam box, so it runs once per video), and zooms the clips only at 1.2x or more; `always` zooms every clip
   (CK-002); `off` never. A clip's own `"cam_zoom": true` checks that clip anyway.
3. One printed line per video with the decision.

## Tests
The decision on made-up faces (people filling the webcam, people on one side, too few faces); the settings and the
clip's own switch.

## Docs to update
`docs/usage.md`, `docs/troubleshooting.md`, `docs/architecture.md`, `docs/since-v1.1.md`, `CHANGELOG.md`, the skill.

## Cost and risk
About 4 seconds once per video. A video whose people move between well framed and not: the median decides; the
owner can say "zoom the webcam" (`"cam_zoom": "always"`).

## Changes while building
