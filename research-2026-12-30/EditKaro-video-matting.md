# EditKaro: faster, steady background blur (research, 30 Dec 2026)

Marks: **[read]** I opened the page or file. **[search]** only a search result said it. **[laptop]** already measured in EditKaro's own notes. **[my view]** my judgement. Nothing was run or changed.

## Summary

1. I found no newer free video matting model that is clearly better than what you have. Do not start a model hunt. [my view]
2. "40 minutes for 6 minutes" looks old. It was written before the faster second phase. The newer note says about 5 minutes per minute, so about 30 minutes for 6. [read]
3. The speed to win is probably in how the model runs and in moving pictures around, not in a new model. [my view]
4. Watch the licence: the model in use now, MatAnyone-E, is for non-commercial use only. The free-for-everything choice is still RVM. [read]
5. For voice, one new model is worth a listen: Inworld Voice Isolator (Apache-2.0, 48 kHz). [read]

## How the blur works today and where the time likely goes

Files: `EditKaro/editkaro/bgblur.py`, `matanyone.py`, `wrist.py`; notes in `docs/research.md`. [read]

- **Models.** RVM ResNet-50, ONNX, **fp32**. Your settings use MatAnyone-E (3 ONNX files at 1280x720, half precision). Both run through DirectML on Windows. [read]
- **Mask size.** The work picture is 1920x1080. MatAnyone-E sees 1280x720. RVM looks at 480x270. The mask is then scaled up. So "low-res mask, then upscale" is **already done**. [read]
- **Every 2nd frame.** The model sees every other frame. The ones between are blended. [read]
- **Frame flow.** ffmpeg decodes and scales to 1920x1080 RGB, through a pipe into Python. The model runs on the card. Three Python threads shape the mask and blur the room on the processor. A 1920x1080 RGBA frame is piped back. A second ffmpeg scales it to 4K, lays it over the original and encodes with NVENC. [read]
- **Measured per source frame** (4K60): model about 40 ms per look, so about 20 ms per frame; reading 10 ms; mask and blur 22 ms (processor); lay-over and encode 17 ms (card mode) or 29 ms. A blurred part costs about 55 ms per frame in all. [laptop]
- These steps overlap, so the table does not say which one is the real limit. **I could not tell.** My guess: the model plus the processor work (mask shaping, and scaling the room picture to 4K before upload). [my view]

### Already tried or rejected (do not repeat) [laptop]

- SAM2Matting: as good, 2.5 times slower.
- MatAnyone 2: non-commercial, too much memory at 4K.
- µMatting: no licence or numbers found.
- One-picture models: flicker.
- MatAnyone-E at 1920x1080: looked the same, took twice as long.
- Mask and blur on the card: faster alone, but slower in the whole run. Two models on the card at once also crashed.
- NVIDIA's blur: left out earlier because it is C/C++ only.

## Candidates

| Model or tool | Date | Licence | Steady? | Memory | Speed claimed | Windows / ONNX | Link |
|---|---|---|---|---|---|---|---|
| RVM (in use) | 2021, no newer release [read] | GPL-3.0; use is allowed, sharing changed code has duties [read; my view] | Yes, keeps memory | Fits (runs today) [laptop] | 4K 76 fps on GTX 1080 Ti, model only [read] | Yes; fp16 and small MobileNet files exist [read] | https://github.com/PeterL1n/RobustVideoMatting |
| MatAnyone-E (in use) | code Dec 2026 [read] | **Non-commercial** [read] | Yes; 2 to 4 times calmer than RVM on your clips [laptop] | 1.09 GB at 1080p, 3.18 GB at 4K [read] | 97 fps at 1080p on H200; a TensorRT version 71.7 fps on RTX 3080 [read] | Your own ONNX files [read] | https://github.com/Shuyun-Wang/MatAnyone-E |
| MatAnyone-E "fast studio" (community) | late 2026 | Non-commercial [read] | Same model | 1.17 GB at 1080p [read] | 40 to 58 fps model speed on a 96 GB workstation card [read] | Windows, PyTorch + Triton, not ONNX [read] | https://github.com/filliptm/matanyone-e-fast-studio |
| NVIDIA AI Green Screen (VFX SDK 1.3.1) | 2026 | NVIDIA's own terms; commercial use **not confirmed** [read] | Says it keeps state between frames [read]; quality on your room unknown | Not stated | 1.8 ms (RTX 3080), 3.6 ms (RTX 2060) at 720p [read] | Windows, C library, soft mask; needs free NGC account and key [read]. The `nvidia-vfx` pip package does not list it [read] | https://docs.nvidia.com/maxine/vfx/1.3.1/Filters/AIGreenScreen.html |
| SAM2Matting | ECCV 2026 | CC BY-NC-SA, non-commercial [search] | Yes | 3.6 GB at 1080p (tiny) [search] | 40 fps on A6000 [search] | No ONNX found | https://github.com/FudanCVL/SAM2Matting |
| MatAnyone 2 | CVPR 2026 | Non-commercial [laptop] | Yes | 5.5 GB at 1080p [read]: too big | 23 fps on H200 [read] | PyTorch | https://github.com/pq-yang/MatAnyone2 |

**Not a model, but the main speed lever:** NVIDIA's TensorRT-RTX add-on for ONNX Runtime, `onnxruntime-ep-nv-tensorrt-rtx` 0.5.1, 30 Nov 2026, Apache-2.0 [read]. It runs ONNX files like yours. EditKaro's notes quote NVIDIA: over 50% faster than DirectML, on RTX 30 and newer; not measured here. [laptop]

## My suggestion (ranked)

Use the same test for all three: one fixed 20-second 4K60 piece of your own recording with a raised hand, the dark bag and a watch. Record (a) total wall time and ms per frame, (b) flicker: the average change of the mask between neighbouring frames in still moments, (c) a side-by-side crop of hair and hands. Run on Windows, one job at a time.

**0. First, 10 minutes of measuring.** Add a timer around each stage (read wait, model, mask and blur wait, write wait) in a throwaway copy. This shows the real limit. Without it, the speed-ups below are guesses. [my view]

**1. Run the same models faster (no quality change).** [my view]
- TensorRT-RTX instead of DirectML, for the MatAnyone-E `look` graph first. Test: time 500 looks on each, and compare the masks. Then run the 20-second piece. Risk: some parts of the graph may not convert; first start may be slow; only NVIDIA, so keep DirectML as the fallback.
- If you use RVM: try the official fp16 file. Today's code loads fp32. Test: same masks, time per look.

**2. Move less data through the processor.** [my view]
- Upload the room-and-mask picture to the card at 1920x1080 and scale it there, instead of scaling to 4K on the processor first. I have not checked that your ffmpeg's `scale_cuda` handles the see-through channel. Test: one ffmpeg run on 600 saved frames, both ways, compare time and pictures.
- A quick knob: the model looks at every 3rd frame, not every 2nd (`STEP = 3`). Test: flicker and hand edges on fast moves. Keep it only if you cannot see it.

**3. Try NVIDIA AI Green Screen, only as a short side test.** It is far faster on paper. It may also remove the non-commercial problem, but read NVIDIA's current terms first. Test: run NVIDIA's sample app on the same 20 seconds (scaled to 1080p), view the mask next to today's. Stop if it loses the hand or keeps the bag. A C library also means more work to plug in. [my view]

**Licence note.** If your videos earn money, MatAnyone-E's licence does not cover that without the makers' permission [read]. EditKaro already warns about this. RVM is the fallback that needs no permission. You decide.

## Voice: nearby talkers and room echo

One thing is new and worth a listening test: **Inworld Voice Isolator**. Its "foreground" mode keeps the louder main voice and drops a quieter one. Voices at similar loudness usually both stay. Its realtime checkpoint also removes the late room echo; the offline one keeps the room sound. So it could help both gaps. Test it on one noisy clip with a second talker, next to Sidon and DPDFNet, by ear. Hindi is not named. 4 GB fit is not stated; I expect it fits in chunks. [my view]

| Model | Date | Licence | Adds | Limits | Link |
|---|---|---|---|---|---|
| Inworld Voice Isolator | 18 Nov 2026 [search] | Apache-2.0 code and weights [read] | Drops quieter talker; realtime one cuts late echo; 48 kHz [read] | 58M to 131M parameters; no VRAM figure, no ONNX mentioned [read] | https://huggingface.co/inworld/voice-isolator |
| VoxLock | Nov 2026 [read] | Apache-2.0 [search] | Keeps one speaker, no voice sample needed (picks the loudest early talker); ONNX [read] | 16 kHz only [read]; no echo removal described | https://huggingface.co/papers/2610.40727 |

## Could not check

- Any speed on your RTX 3050. All new speed numbers are from other cards.
- Which stage limits today's run.
- NVIDIA's **current** terms for the Green Screen filter. The older Maxine SDK licence (2021) lets apps ship parts of the SDK, with attribution [read: https://developer.download.nvidia.com/licenses/Maxine_SDK_License_1Apr2021_updated.pdf]. Today's download page names NVIDIA's newer Software License Agreement and AI Product terms [read]; I did not read those.
- MediaPipe's newer segmenters, SAM 3 small variants' licence, BiRefNet video versions: not looked up properly.
- Matting releases in the last weeks of December: searches found none, which does not prove there are none.
- Echo-only (dereverberation) models: nothing solid found. Your room echo is still unmeasured; measure it before picking a model.
