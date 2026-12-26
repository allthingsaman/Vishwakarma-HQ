# Spec EK-016: The graphics card everywhere, and a faster full edit

- **Written:** 23 Dec 2026
- **Research last checked:** 24 Dec 2026 (again before phases 2 to 4)
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- The models run through ONNX Runtime with its DirectML part on Windows. DirectML is now in "sustained engineering":
  still supported and fixed, new work goes to Windows ML, which uses the same calls and picks the best part for the
  hardware ([ONNX Runtime docs](https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html),
  [Windows ML's list](https://learn.microsoft.com/en-in/windows/ai/new-windows-ml/supported-execution-providers)).
  Decision: stay on DirectML now (it works here, measured about 4 times faster for the picture model); Step 0 checks
  whether Windows ML with NVIDIA's own part is faster on this card.
- OpenCV from pip has no NVIDIA support; only self-built or community builds do
  ([guide](https://opencv-windows.github.io/cuda-gpu.html)). So the hand and face models (run by OpenCV today) move to
  ONNX Runtime instead of a new OpenCV build: nothing new to install.
- Video on the card: NVIDIA's guide says decoding and encoding on the card with the frames kept there gives up to twice
  the speed for whole files ([NVIDIA](https://docs.nvidia.com/video-technologies/video-codec-sdk/13.0/ffmpeg-with-nvidia-gpu/index.html));
  for single pictures and very short pieces users report no gain
  ([forum](https://forums.developer.nvidia.com/t/should-i-use-gpu-for-generating-thumbnails-by-ffmpeg/79386)). So:
  measure each job with `-benchmark`, move only what is faster.
- **Linux:** DirectML exists only on Windows. On Linux the card path is ONNX Runtime's CUDA part (the NVIDIA
  libraries `run.py` already finds for transcription); `card.py` picks DirectML on Windows, CUDA on Linux, the
  processor elsewhere. The stopwatch (phase 1) and the planner are the same on both. A phase built on one system
  must keep the other's path tested with a faked session, and the Result says on which system it was measured.
- Unknown: how many models fit on a 4 GB card at once (a 1 GB cut-out model already ran out of memory there); whether the voice cleaner's layers all run on DirectML.

### The code today
- On the card already: transcription (`transcribe.py:712`), the picture and text models of the search
  (`vision.py:93-127`), the background blur (`bgblur.py:140`), its decode and encode (`bgblur.py:272-296`),
  `render.py:45`, `final.py:270`.
- Processor only: `voice.py:136` (voice cleaner), `meaning.py:50`, `sound.py:114,151` (the sound check),
  `gestures.py` and `actions.py` (hands and face through OpenCV), `style.py:313`.
- Video jobs with no card path: `fit.py` (blurred copies), `teaser.py`, `storyboard.py` stills, `polish.py`,
  `library_files.py`, the 360p reading in `broll.py` / `assets.py`.
- No record of how long a step took.

### The evidence
Local only: the film review edited on 22-23 Dec 2026 (EditKaro's `output/`, that project's `later.md`, `decisions.md` and `studio/corrections.jsonl`).

## The plan
1. **Phase 1, the stopwatch.** `common.py`: every `run.py` command writes a line (command, start, seconds, card or
   processor) to `output/<project>/timing.jsonl`; `run.py timing <project>`; `run.py gpu` lists every model and job.
   One shared helper `card.py`: `session(model, want_card)` and `ffmpeg_args(job)`, with the test "is the card free"
   (memory in use below a limit).
2. **Phase 2, the models.** Move, one commit each, with a same-answers test: voice cleaner, meaning, sound check,
   hands and face (through ONNX Runtime), the style card's voice split. A model whose answers differ beyond a small
   tolerance stays on the processor and `gpu` says why. Setting `"models_gpu"`.
3. **Phase 3, the video jobs.** Measure each job in "the code today" on the processor and on the card
   (`-benchmark`, three sizes); move those at least 1.3 times faster. Setting `"video_gpu"`.
4. **Phase 4, steps together.** What may run side by side: `qa` and the caption check; the storyboard's stills while
   `qa --listen` runs on the card; the reader's pictures while hands and face are measured; the researchers while the
   sketch is drawn. A small planner in `card.py` refuses two card jobs that don't fit together. Setting
   `"steps_together"`. Then measure a whole edit again and write the table in the Result.

## Tests
- Unit tests: `tests/test_card.py` grows (the planner, the fallback to the processor, the timing lines) with made-up
  models; same-answers tests skip by themselves on a computer without a card.
- The check on real files: a copy of a short recording through each moved step, both ways, answers compared.

## Docs to update
`docs/usage.md` (the new commands and settings), `docs/architecture.md`, `docs/installation.md` (what the card
needs), the full-edit skill (which steps to start together), `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
Four windows. No new downloads expected. Risk: a model gives slightly different answers on the card (kept on the
processor then); two jobs filling the card's memory (the planner); heat on a laptop during long runs.

## Changes while building
**Phase 1 (23 Dec 2026)**
- **run.py writes the line, not `common.py`.** Only run.py knows how long a command really took and whether it failed or was
  stopped; the command tells it the project and what ran on the card through a small temporary file (`common.clock`).
- **Lines without a project are not kept** (`style`, `library`), and `timing`, `gpu` and `test` are not measured. Only the names
  of a command's options are kept, never what was typed. A command killed from outside leaves no line.
- **`gpu` keeps its speech test** after the list; `gpu tiny` is the test alone (install.py uses it).
- **"Is the card free"** = at most half its memory in use. The steps already on the card don't ask it (as before); the ones
  phase 2 moves will (`card.session`, `if_free`).
- **The settings `"models_gpu"`, `"video_gpu"` and `"steps_together"` come with their own phases:** today they would do nothing.

**Facts for phase 2 (they correct "The code today")**
- The hand and expression models already run through ONNX Runtime (`vision._session`), not OpenCV. Only the two face
  models (finding a face, whose face it is) go through OpenCV.
- The search by meaning and the text half of the picture model are 8-bit files, and DirectML has no 8-bit support
  (EditKaro's `docs/research.md`): on the card they need a full or half-precision file (a download), or they stay on the processor.
- `teaser.py` already writes on the card (it uses `render.video_encoder`): only its reading is left for phase 3.
- NVIDIA's own part for RTX 30-series cards and newer is on PyPI by itself now (`onnxruntime-ep-nv-tensorrt-rtx` 0.5.1); NVIDIA
  says over 50 % faster than DirectML ([NVIDIA](https://developer.nvidia.com/blog/deploy-ai-models-faster-with-windows-ml-on-rtx-pcs),
  [what it needs](https://nvidia.github.io/TensorRT-RTX-EP-ABI/prerequisites.html)). Not measured here: it is a new download, so
  ask the owner first. Not through Windows ML's Python package: a user reports a crash there with exactly this part
  ([report](https://github.com/microsoft/WindowsML/issues/22)). DirectML's package is unchanged (1.24.4).

**Phases 2 to 4 (24 Dec 2026)**
- **Each small model decides on the computer it runs on,** not in the code: it answers the same made-up questions on the processor and on
  the card once, and moves at 1.3 times the speed with the same answers. On the entry-level card here the hand finder, the expression and
  the sound check moved; the hand's shape and the voice cleaner did not (the card is not faster there).
- **All models share one turn on the card:** two asked at the same moment crashed Python.
- **The search by meaning, the text half of the picture model and the style card's voice split stay on the processor:** the first two need
  other model files (a download), the third runs once a video and only for the style card. The two face models run through OpenCV, whose
  normal package has no part for the card.
- **Not everything gains from the card.** Clips over their blurred copy: the blur is the work, so three at a time instead. Pieces below 1080
  lines and single pictures of small files stay on the processor.
- **The biggest saving was no card at all:** his own 4K frame was unpacked for every picture of the storyboard and the critic, also under a
  clip that covers it. Now only when it shows.
- **A moving graphic's video** is written four times as fast by fixing its quality; drawing several graphics at once gave nothing.
- **A join heard once is not heard again** until it changes (not in the plan): listening was 4 of the 8 minutes of every rebuild.
- **"The reader's pictures while hands are measured" was built and taken out again:** both want the card's video reader, and one after the
  other was faster.
- **"The researchers while the sketch is drawn" was not built:** nothing is searched before the owner's yes to the storyboard, a rule that is
  newer than this plan.
- **The planner lives in its own file** (`together.py`), one command for the last checks; the steps beside `qa --listen` keep off the card.
