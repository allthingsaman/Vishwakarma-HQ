# Spec EK-038: Every make of graphics card

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": Windows ML for Python, ONNX Runtime's
   parts for other cards, whisper.cpp.
2. Check that the facts below still hold: versions, licences, sizes, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (26 Dec 2026)
**Reading and writing video (ffmpeg, already installed).** The Windows build in use (9.0.2, full) has AMD's encoder (`h264_amf`, `hevc_amf`), Intel's
(`h264_qsv`, `hevc_qsv`), Windows' own (`h264_mf`) and reading through Direct3D 11 (`d3d11va`), which works with every make. Nothing to install. On
Linux AMD and Intel go through VAAPI (`h264_vaapi`); its page could not be opened, so read it first.

**The small models (ONNX).**
- Today: DirectML, which runs on any DirectX 12 card. It is [still supported but gets no new
  features](https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html); Microsoft sends new projects to Windows ML.
- [Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview) fetches each maker's own part (AMD, Intel, NVIDIA) by itself, on
  Windows 11 24H2 and newer. [For Python](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/distributing-your-app) (3.10 to 3.13; EditKaro
  runs 3.13) it needs three packages **and** a system-wide Windows App SDK runtime of the same version. That is one more thing to install and to
  break. **Choice: stay with DirectML** (it is in use, 25 MB, works on all three makes); Windows ML when DirectML stops working.
- Intel's own way, [OpenVINO](https://onnxruntime.ai/docs/execution-providers/OpenVINO-ExecutionProvider.html), is a separate package again
  (`onnxruntime-ep-openvino`). Not now: DirectML covers Intel too, and nobody here can test the difference.
- Linux with AMD: [MIGraphX](https://onnxruntime.ai/docs/execution-providers/MIGraphX-ExecutionProvider.html), Ubuntu builds for Python 3.10 and 3.12
  only, matched to one ROCm version. Too narrow: the processor stays there.

**Speech to text.** Today's engine (CTranslate2) knows NVIDIA cards and the processor only. The way for other cards is
[whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT) through Vulkan, which every make's driver has.
- Its own Windows downloads have no Vulkan build ([asked for, closed as not planned](https://github.com/ggml-org/whisper.cpp/issues/3673)); the Python
  package [pywhispercpp](https://pypi.org/project/pywhispercpp/) comes ready for the processor only.
- **But it is on the computer already:** the ffmpeg in use has a `whisper` filter, and its file contains whisper.cpp's Vulkan part (found by looking
  for `ggml_vulkan` in it; not yet seen running). Options: `model`, `use_gpu`, `gpu_device`, `queue`, `format=json`, `max_len`, a voice detector. With
  `max_len=1` the filter asks for times per word ([its source](https://github.com/FFmpeg/FFmpeg/blob/master/libavfilter/af_whisper.c)).
- Models in its format (MIT, [list](https://github.com/ggml-org/whisper.cpp/blob/master/models/README.md)): large-v3-turbo 1.5 GiB, or 547 MiB in the
  smaller form `q5_0`. A fine-tuned model such as EditKaro's Hinglish one (Apache 2.0) can be changed into the format with `convert-h5-to-ggml.py` (a
  developer's job, once; the result needs a place to download from).
- Speed: version 1.8.3 [was reported 12 times faster on graphics chips inside processors](https://phoronix.com/news/whisper-cpp-1.8.3-12x-perf) (AMD
  and Intel) than before; no number found for this model on a chip like the laptop's. Measure.
- Its word times are called experimental. EditKaro cuts on word times: this decides whether it may be used.

### This laptop, measured 26 Dec 2026
Two chips: **AMD Radeon Graphics** (inside the Ryzen 5 5600H, 512 MB of its own memory, the rest shared) and the **NVIDIA RTX 3050 Laptop** (4 GB). No
Intel graphics, no NPU.
- `h264_amf`, `hevc_amf` and `h264_mf` write a test video; `av1_amf` doesn't (the chip can't); QSV can't (no Intel).
- DirectML runs on the AMD chip as device 0 and on the NVIDIA card as device 1 **here**. The numbers can be the other way round elsewhere: always find
  the device by its maker.

| | processor | NVIDIA | the AMD chip |
|---|---|---|---|
| palm model, one picture | 7.3 ms | 1.6 ms | 9.9 ms |
| expression model, one picture | 13.3 ms | 7.5 ms | 27.0 ms |
| 240 pictures of 1080p written | 1.13 s (x264 veryfast) | 1.54 s | 1.95 s (`h264_amf`), 1.12 s (`hevc_amf`) |
| likeness to the original (SSIM) | .9982 | .9991 | .9770 (`h264_amf` at qp 19/21) |

  Same answers from all three. **What it teaches:** a small chip can be slower than the processor, so *everything* has to try itself; and AMD's
  encoder needs its own quality numbers. (Short made-up clips: starting costs count for much. Measure again with a real 4K minute.)
- **A trap:** reading with `d3d12va` on the AMD chip printed "not implemented" and went on *on the processor* with exit code 0. An empty error text is
  part of the test, as `reads()` does it already.

### The code today (`EditKaro/editkaro/`)
- `card.py` is the one place a step asks: `state` (37, asks `nvidia-smi`; any other make gives None), `free` (50; None counts as free), `room` (57;
  None: no), `provider` (89), `try_card` (103), `session` (121), `model` (244: a small model tries itself once, on the card only when 1.3 times as
  fast with the same answers; kept in `~/.cache/editkaro/card.json`), `reads` (443), `sampled` (452), `one_picture` (468), `stays` (480), `writes`
  (508), `ffmpeg_args` (517), `MODELS`, `JOBS` (each with a fixed `h264_nvenc` or `hevc_nvenc`), `listing`, `x264_or_card` (660), `reads_at_all`,
  `print_listing`. All reading says `cuda`.
- NVIDIA by name elsewhere: `render.py` (`NVENC`, `video_encoder`), `final.py` (262-280), `bgblur.py` (`encoder`; the room laid behind him with
  `overlay_cuda`), `streamscan.py` (134), `gpu.py` (`pick_device`), `transcribe.py` (`hinglish_model`, 193-201, 702-717, 811-816), `stream.py`
  (`WORDS_S`), `sample.py`, `install.py` (`setup_gpu`), `run.py` (`with_nvidia_libs`), `handoff.py` (186).
- Settings: `device`, `encoder` (`auto`, `nvenc`, `x264`), `models_gpu`, `vision_gpu`, `video_gpu`, `background_blur_gpu`.
- `docs/requirements.md`, "Graphics cards": AMD and Intel are "tested only on an NVIDIA card".
- `python run.py gpu` on this laptop: 22 of 33 steps on the card.

### The evidence
None from users yet. The numbers above, and `docs/requirements.md`: 2 min 36 s of Hinglish are written down in 40 s on the NVIDIA card and in 4
minutes on the processor. There is a second loss without an NVIDIA card: the Hinglish model runs only there. On conversation it gets 21 % of the words
wrong, large-v3-turbo, which the processor uses, 50 % (the note in `transcribe.py`, 170). So step 4 of phase 3 is worth as much as the speed.

## The plan
**The first commit, before anything else: a photograph of today.** A test with a made-up NVIDIA card (a fake `state`, `reads`, `writes`) writes down,
for every entry of `JOBS` and `MODELS` and for `render`, `final`, `bgblur` and `streamscan`, the exact ffmpeg arguments and the exact ONNX part asked
for. It must pass unchanged after every later commit. That is how "NVIDIA must not change at all" is kept.

**One setting:** `"card": "auto"` (NVIDIA first and exactly as today; else AMD; else Intel; else the processor), or `"nvidia"`, `"amd"`, `"intel"`,
`"off"`. `"amd"` on this laptop hides the NVIDIA card: that is the test bench of this task.

### Phase 1: know the card, and the video jobs
1. `cards()` in `card.py`: every chip with maker, name, own memory, driver, and whether it sits in the processor. Windows: DXGI through `ctypes`
   (vendor 0x10DE, 0x1002, 0x8086), else `Win32_VideoController`; Linux: `/sys/class/drm`. No new package. `chosen()` picks one by the setting.
2. `state()` stays as it is for NVIDIA. For the others: own memory and memory in use from DXGI or Windows' counters; not known: None, as today, and
   then `room()` says no and only one job at a time goes to the card.
3. **One table per make** instead of fixed words: `{'read': [...], 'stay': ..., 'h264': (encoder, quality arguments), 'hevc': ...}`. The NVIDIA row
   holds today's text. AMD: `-hwaccel d3d11va -hwaccel_device <its number>`, `h264_amf`, `hevc_amf`. Intel: the same reading, `h264_qsv`, `hevc_qsv`.
   `JOBS` says `'h264'` or `'hevc'` instead of `h264_nvenc`; `render`, `final` and `bgblur` ask the table. `"encoder": "nvenc"` keeps working;
   `"encoder": "card"` is new.
4. **A card's encoder has to earn it, once a computer:** 4 seconds of a real recording written by x264 and by the card with 3 quality steps; taken
   only when the likeness is not more than 0.002 below x264's, the file at most 1.5 times as large, and it is faster. The step that was good enough is
   kept in `card.json` (name, driver and ffmpeg version beside it, as `model()` does). For `final`, the likeness is measured against the export.
5. Reading: the same picture as the processor gives (compare three), really on the card (no error text), and faster; else the processor. `sampled` and
   `stays` (pictures left on the card) stay NVIDIA's; the others get the plain way.
6. The blurred room (`overlay_cuda`) stays NVIDIA's; the others keep today's way on the processor with the card's encoder.
7. `python run.py gpu`: every chip on its own line, the one in use, and for every step the reason, in plain words. `gpu --report`: the same as one
   text without names or paths, to send.

**Done when:** with `"card": "amd"` on this laptop `render`, `final`, `export` and `blur` run through; the photograph is unchanged.

### Phase 2: the small models on every make
1. DirectML asks for the chosen chip by its device number, found by maker (never "0"). ONNX Runtime can list devices with their maker
   (`get_ep_devices` in newer versions: check whether the add-on's 1.24.4 has it); else the order of DXGI.
2. On a card that isn't NVIDIA's **every** model goes through `model()` and its own trial, also the ones that go straight to the card today (what a
   picture shows, words on a picture, the outline). The trial needs an exam for each: a few made-up pictures, as `picture_exam` does.
3. Memory: a chip that shares the computer's memory counts its use as the computer's own. The better outline model needs 1.5 GB: only when that much
   is free; else the usual one.
4. An error in the middle: the processor goes on, as `OnCard` does today.

**Done when:** `gpu --try` with `"card": "amd"` gives a verdict and a reason for each model, and an edit's checks (`read`, `gestures`, a small B-roll
search) give the same results as on the processor.

### Phase 3: your words on every make
1. **Half an hour first:** does ffmpeg's `whisper` filter run on the AMD chip? (`use_gpu=1`, `gpu_device` by maker, a small test model of 75 MB; its
   log names the Vulkan device.) No: try whisper.cpp built by EditKaro's own GitHub job from a fixed version, with its checksum in the code (the owner
   pushes that job). Never a build from a stranger.
2. `hear_vulkan` in `transcribe.py`, behind the function that hears one piece today: the same pieces, the same clean-up, the same `words.json`. Sound
   events, language and spelling stay as they are.
3. **The exam decides**, on recordings with checked text (public test sentences in Hindi, Hinglish and English; the earlier trial that a note in
   `transcribe.py` calls `asr-bench` is not in the repo, so write a small one), against the processor with the same model: words wrong at most 1 in
   100 more; the start of a word within 0.05 s in the middle case and never more than 0.2 s off; no repeated lines; at least 1.5 times as fast. When
   the times are the weak point, take only the words from it and set their times with today's own tools; when that isn't enough, **leave speech on the
   processor and say so**. A cut in the middle of a word is worse than waiting.
4. The Hinglish model: changed into the format once here, compared with today's. Good: the owner decides where it is offered for download (its licence
   allows it, with its name and licence beside it). Until then other cards use large-v3-turbo, as the processor does.
5. The download (547 MiB or 1.5 GiB) only on a computer without an NVIDIA card, after a question that names the size.

**Done when:** a 10-minute recording is written down on the AMD chip with a passed exam, or the task's Result says why not, with the numbers.

### Phase 4: Intel, Linux, and an honest guide
1. Intel's row by the documentation: tests with made-up answers only. It is used because every step tries itself and falls back; the guide says
   "should work, not tested by us".
2. Linux: VAAPI reading and writing for AMD and Intel under the same trial; models and words stay on the processor.
3. `install.py`: no NVIDIA card is no warning any more; it says what this computer will use. It downloads nothing for a make it doesn't see.
4. `docs/requirements.md`: a table by make with three columns: works and tested (on what), should work, doesn't. A line how to send `gpu --report`.

One commit after every numbered step. One phase per window.

## Tests
`tests/test_card.py` (it has `Card`, `OnePlaceForTheCard`, `TriesItself`, `TheVideoJobs`, `TheList`).
- The photograph (see above); `"card"` in all five values; a computer with two chips, with one, with none; the two in the other order.
- A card that goes silently to the processor; one that writes bad pictures; one that is slower; one that stops in the middle.
- Speech: `words.json` from a made-up answer of the filter, with odd times put right.
- By hand on this laptop with `"card": "amd"`: the full run of phases 1 to 3, one heavy job at a time.

## Docs to update
`docs/requirements.md`, `docs/installation.md`, `docs/usage.md` (`"card"`, `"encoder": "card"`, `gpu --report`), `docs/architecture.md`,
`docs/research.md` (why DirectML stays, why whisper.cpp), `README.md` (what you need), `CLAUDE.md`, `CHANGELOG.md`.

## Cost and risk
- Four windows; phases 1 and 2 are the sure part. Phase 3 can end with "no".
- **What can't be tested here:** Intel graphics of any kind; a real AMD card (its speed, its memory); Linux; a laptop with one chip only. The honest
  promise: "it tries, and falls back".
- **NVIDIA:** the photograph is the protection. Never "tidy up" the NVIDIA row.
- **Drivers:** a card's part can crash the whole program, not only fail. The first trial of each kind runs in its own process.
- **Two chips:** Windows may give a program the small one. Always choose by maker.
- Many trials at the first use cost a minute or two: once, said, and `gpu --try` does them all at a quiet moment.

## Changes while building
- **DirectML's number** comes from onnxruntime's own list with the maker (`get_ep_devices`; the add-on's 1.24.4 has it), else Windows' order.
- **Quality steps:** three were too few (22, 19, 16 jumped over the good one). Now a halving over 16 to 23, at most 4 tries. At least 1.3 times as fast, as for the models, instead of just "faster".
- **120 pictures** in each writing trial (2 to 4 seconds), reading 3 seconds, each way twice.
- **`sampled` is for other makes too,** against the spec: plain reading gains nothing on the AMD chip (8.1 s both ways), only "pictures stay on the card" does (3.7 s), bit for bit the same.
- **The encoder's trial is kept per picture size** (1080, 2160): at 1080 lines the chip isn't faster enough, in 4K it is 3 to 4 times.
- **The better outline model** has a speed limit there (0.3 s a picture), because nothing on the processor can be compared with it.
- **The first trial of a model runs in its own process,** also of the small ones: the first try inside `blur` ended Python without a word while the outline model worked on the same chip.
- **The text reader** did not take the chip's number from its own setting (it went to the processor silently). Put in where it asks.
- **Linux: reading through VAAPI is in, writing through VAAPI is not.** Its encoders only take pictures that are already on the chip: every job that writes would need another step in its filters, and
  nobody here can run it. Intel's (`h264_qsv`) and AMD's (`h264_amf`) encoders take ordinary pictures there too and try themselves.
- **An NVIDIA card the system's list leaves out** (Linux without the card's screen part, a card for computing only) answers its own tool, `nvidia-smi`, so it stays the one that is used, as before.
- `hear_vulkan`, the Hinglish model's conversion and the download question (phase 3, steps 2, 4, 5): not built, because step 3 said no.
Sources: onnxruntime's DirectML page; Microsoft's DirectML and Windows ML pages; ffmpeg's documentation (hwaccel, QSV, VAAPI) and its filter `af_whisper.c`; whisper.cpp's releases. The numbers and
links: `docs/research.md`, "Every make of graphics card".
