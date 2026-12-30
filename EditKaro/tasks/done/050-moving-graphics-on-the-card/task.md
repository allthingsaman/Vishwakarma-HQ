# EK-050: Moving graphics drawn on the graphics card

- **Status:** done (31 Dec 2026)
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
- **Measured, and nothing changes:** the graphics card doesn't make these graphics faster. The same ten graphics (1,722 pictures, eight graphics in 4K, Hindi letters and a soft shadow among them), each way twice, on your laptop:

| | first time | second time |
|---|---|---|
| as today, on the processor | 211.5 s | 212.1 s |
| on the graphics card | 215.0 s | 214.4 s |
| on the card, with an experimental way of the engine | 172.3 s | 174.1 s |

- **Why:** a flat graphic is drawn in no time. What takes long is taking each finished picture out of the hidden browser, and the card doesn't help there. The 3D shot of Tulika's test was real drawing work, so it gained.
- **The pictures look the same** both ways (0.05 of 255 steps apart on average).
- **The experimental way** saves 18 %, less than the quarter you approved as the bar, and its makers call it experimental. Worth another look when they no longer do.
- `python run.py gpu` lists the moving graphics under "Drawing" with the reason, and `timing` names them. There is no new setting, because there is nothing to switch.
- Built in e1619bd and 0e55d3d. Numbers and method: EditKaro's `docs/research.md`.
- Tests: the whole suite on 0e55d3d (31 Dec 2026): 112 files, 2,682 tests, none failed, 1 skipped.
- Not tried: a card of another make; the drawn jokes of gaming videos, which open a browser of their own.
