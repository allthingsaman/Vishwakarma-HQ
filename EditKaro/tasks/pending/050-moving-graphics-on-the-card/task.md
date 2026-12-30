# EK-050: Moving graphics drawn on the graphics card

- **Status:** approved
- **Project:** EditKaro
- **Kind:** feature (speed), proposed by Claude
- **Size:** one small window
- **Asked:** 29 Dec 2026, in the chat, after a find in Tulika AI's research (TA-001)
- **Approved:** 30 Dec 2026: "yes, I approve EK-050"
- **Spec:** [spec.md](spec.md)

## What you want
"For any kind of work, if we can use the graphics card and the graphics card is free, use it instead of the processor."

## Why
EditKaro draws its moving graphics (numbers, lists, maps) with an engine that Tulika's tests use too. There we found out how to make this engine use your NVIDIA card: a 3D shot took 31 seconds instead of 10 minutes. EditKaro doesn't use that yet.
Its graphics are flat, not 3D, so the gain may be small. Nobody has measured it.

## Done when
- The same ten graphics are drawn both ways and measured, and you get the two times.
- It is clearly faster and the pictures are the same: it becomes the way by itself. It is not: EditKaro stays as it is, and the reason is written down.
- `python run.py gpu` says where the moving graphics are drawn.
- EditKaro's own tests pass.

## The way back
settings.json: `"graphics_gpu": false`.

## Not in this task
3D graphics in EditKaro. New kinds of graphics.

## Result
