# Spec CK-008: Use the graphics card wherever it saves time

- **Written:** 23 December 2026
- **Research last checked:** 30 December 2026 ([the report](../../../../research-2026-12-30/CK-008-step0.md))
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

Worth a search in each phase:
- Phase 1: how to read free card memory without `nvidia-smi` (for cards of other makes).
- Phase 2: whether ffmpeg can now do the scale and the blur on the card on a normal install.
- Phase 3: whether the library that writes down the words (CTranslate2) now runs on AMD, Intel or Apple cards, or
  whether another ready engine does it as well in Hindi and Hinglish.
- Phase 4: the card build of onnxruntime for the Python version in use, and its download size.

## What we know
### Research
No search online was made for this spec; it rests on what is installed on the owner's laptop and on measurements
there (23 December 2026). Step 0 does the searching.
- ffmpeg 7.1.5 on the laptop has these card encoders: `h264_nvenc` (NVIDIA), `h264_vaapi` (AMD and Intel on Linux),
  `h264_amf` (AMD on Windows), `h264_qsv` (Intel). On a Mac it is `h264_videotoolbox`. Which one really works can
  only be found by a short test encode, which is what `edit.video_encoder` already does for NVIDIA.
- The same ffmpeg has **no** `scale_cuda` or `overlay_cuda`, so the filters cannot run on the card on a normal
  install. The filters, not the encoder, are the slow part of cut (see the evidence).
- The installed onnxruntime (1.31.1) is the processor build. A card build exists for the laptop's Python.
- CTranslate2 (4.8.5), which writes down the words, uses NVIDIA cards only.
- The laptop has two cards: an NVIDIA one with 4 GB and an AMD one built into the processor. The second lets phase 3
  be tested for real.

### The code today
All in ClipKaro at `e5b63ed`.
- `clipper/gpu.py:22` `cuda_device_count` and `:30` `pick_device`: find an NVIDIA card. Nothing looks at free memory.
- `clipper/live.py:104` `free_vram_mb` and `:114` `pick_device(cfg)`: the only place that checks free card memory
  first (setting `live_vram_mb`, 2800). Live clipping keeps the processor's encoder on purpose, so the streaming
  program keeps the card's encoder. That stays.
- `clipper/fetch.py:1118` `transcribe`: tries the card in full quality, then the card in a lighter mode, then the
  processor (`:1139`, `:1144`). It does not look first, and each try starts the whole video again.
- `clipper/hearing.py:80`: careful listening, `device='cuda'` fixed. A failure ends the run with "run again".
- `clipper/edit.py:386` `video_encoder`: `"encoder": "auto"` picks NVIDIA when a test encode works, else libx264.
  Tested once. `:506`: a failed encode in the middle ends the whole edit.
- `clipper/cut.py:884`: `libx264 fast crf 17`, fixed. The `"encoder"` setting is not read here.
- `clipper/facecam.py:287`: the background behind the webcam is scaled to full size and then blurred
  (`boxblur=30:3`). This is the slowest thing in cut.
- `clipper/compile.py:333`: `libx264 veryfast crf 15`, fixed.
- `clipper/motion.py`: reads the whole video on the processor (4 pictures a second, 256x144). Its comment says the
  card was measured slower for this. `clipper/eagleeye.py:165` `_read_chunk` then reads the whole video again, on the
  card and the processor together. A failed card piece goes to the processor: the pattern to copy.
- `clipper/soundclean.py:172`: the voice cleaners run on the processor. The file already sizes its work from free
  **RAM** (`SIDON_NEED_GB`, a safety factor, 1 GB kept free): the pattern to copy for card memory.
- `clipper/common.py:118`: the `encoder` setting and its comment.

### The evidence
Measured on 23 December 2026 on one 30-second webcam clip (1080x1920, 60 pictures a second) of the project
`output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/` in ClipKaro. No project file was changed.

| Way | Time | Processor work | Card memory | File |
|---|---|---|---|---|
| Today: libx264 fast crf 17 | 25 s | 170 s | 0 | 19 MB |
| Card encoder only | 20 s | 62 s | 295 MB | by `-cq` |
| Cheaper blur, libx264 | 21 s | | 0 | |
| **Cheaper blur and card encoder** | **10.5 s** | 54 s | 295 MB | 22 MB at `-cq 26` |
| The same, reading on the card too | 9.6 s | | 644 MB | |
| Two clips at once, cheaper blur and card | 9 s each | | | |

- Where the time goes, on a 10-second piece: reading 0.8 s, the top part 1.1 s, the background scale and blur 4.9 s,
  the webcam and its mask 1.5 s. The blur on a quarter-size picture, enlarged after: 1.3 s.
- Picture quality against a perfect copy (SSIM, 1 is the same): today 0.9920; card `-cq 23` 0.9936 (34 MB);
  **card `-cq 26` 0.9923 (22 MB)**; card `-cq 29` 0.9905 (14 MB). So `-cq 26` matches today.
- The quarter-size blur against today's blur: 0.997, and no difference to the eye.
- Before ffmpeg starts, cut spends about 9.5 s a clip on its own checks. Not looked into yet.
- A busy card is real: while this was measured, another ClipKaro window took 2.3 GB of the 4 GB, and one timing
  doubled.
- Not measured: compilations, the shared reading, the voice cleaners on the card.

## The plan
Four phases, one window each, in this order. One commit per numbered step.

### Phase 1: the card manager
1. **`clipper/card.py`** (new; `gpu.py` keeps finding the card and its libraries).
   - `free_mb()`: free card memory now, or `None` when it cannot be read. Moved from `live.py`.
   - `ask(step, need_mb, wait_min)`: answers "card", "card, lighter" or "processor". When the memory does not fit
     and `wait_min` is above 0, it waits, looks again every 20 s, and prints one line a minute ("the card is busy,
     waiting, 3 of 15 minutes"). After the wait it takes what fits.
   - Each step states its need in one table at the top of the file, measured, with the safety factor that
     `soundclean.py` uses for RAM.
   - A context helper for a piece of work: on a card "out of memory" error it frees the model, asks again, and
     re-runs **that piece only**.
2. **Settings:** `"card_wait_min": 15` (0 = never wait). `"device": "cpu"` turns the whole manager off.
3. **Writing down the words** (`fetch.transcribe`): ask first; wait when the card is busy; keep the finished part
   when the card fills up, and carry on from there in the lighter mode or on the processor.
4. **Careful listening** (`hearing.py`): ask first; lighter batch when memory is short; on a failure go to the
   processor for the lines left. Never "run again".
5. **Edit** (`edit.py:506`): a clip whose card encode fails is made again on the processor; the others carry on.
6. **Live clipping** uses `card.py` instead of its own copy. No change in behaviour.
7. `python run.py gpu` (the card self-test in `gpu.py`) also shows the card found, its free memory, and what will run where.

Which steps wait: only the long ones (the words, careful listening). The encoder needs about 300 MB, so it nearly
always fits; when it does not, that clip goes to the processor at once, because the difference is seconds.

### Phase 2: cut and compilations
1. **The cheaper blur** in `facecam.filter_chain`: scale the background to a quarter, blur, enlarge. Setting
   `"webcam_blur": "fast"` (`"full"` = today's). Compare ten clips by eye and by number before it becomes the default.
2. **One encoder choice for all:** move `video_encoder` out of `edit.py` into `card.py`, with a quality level per
   step. `cut.py:884` and `compile.py:333` use it. For cut: `-cq 26` on NVIDIA, today's line on the processor.
   Measure the right `-cq` for compilations the same way (against a perfect copy) before picking it.
3. **Two clips at once** in cut when memory and the card allow, with the same rule `edit.workers` uses.
4. Look at the 9.5 s cut spends before ffmpeg. Fix only what is plainly wasted work.

### Phase 3: cards of other makes
1. `card.video_encoder` tries, in order, the encoders ffmpeg lists: NVIDIA, Apple, Intel, AMD (Windows), then the
   Linux one for AMD and Intel. Each gets a short test encode; the first that works is used; none means libx264.
2. A quality level for each, measured against a perfect copy where it can be tested. On this laptop that is NVIDIA
   and the built-in AMD card. The others get a careful starting value and a line in the docs that says "not tested
   on a real machine yet".
3. `"encoder"` takes the new names too (`auto`, `x264`, `nvenc`, `vaapi`, `qsv`, `amf`, `videotoolbox`).
4. Free memory for other makes: where it cannot be read, the manager skips the memory check and relies on the test
   encode and on the fall back to the processor.
5. The words on other cards: only if Step 0 found a ready, proven way. Otherwise write what was found in the docs
   and leave it.

### Phase 4: one reading, and the voice cleaners
1. **One reading of the video** for the action scan and Eagle Eye: measure first. If one pass can feed both without
   making either worse, build it; the two scans must give the same answers as before on a real stream.
2. **Voice cleaners on the card:** this needs the card build of onnxruntime, a new install, so ask the owner before
   installing. Measure one 1-minute clip on the card against the processor. Build it only if it is at least twice as
   fast; it stays optional, and the processor build stays the default install.

## Tests
- Unit tests in `tests/test_clipkaro.py`, with a made-up card (no real card needed):
  - `ask` gives "card" with enough memory, "card, lighter" with less, "processor" with none;
  - it waits no longer than `card_wait_min`, and not at all at 0;
  - an unreadable card memory never raises an error;
  - an "out of memory" in piece 3 of 5 re-runs piece 3 only, and pieces 1 and 2 are kept;
  - the encoder choice falls to libx264 when every test encode fails;
  - `"webcam_blur": "full"` and `"encoder": "x264"` give exactly today's ffmpeg line.
- The check on real files, on a copy of the stream above:
  - time ten clips before and after, and compare each pair against a perfect copy;
  - fill the card with another program (a second transcription), then run fetch, careful listening, cut and edit:
    all finish, and the screen says what waited and what moved to the processor;
  - a clip made with the built-in AMD card plays and matches in quality.
- `python run.py test --full` before every commit that changes behaviour.

## Docs to update
`CHANGELOG.md`, the user guide (what the card does, the four settings, what "the card is busy, waiting" means),
`CLAUDE.md` (the rule: every new heavy step asks `card.py` first), `settings.json` and `clipper/common.py`, and the
install notes for other makes of card.

## Cost and risk
- About one window per phase. Phase 1 is the biggest.
- Heavy jobs are run one at a time, and the busy-card test needs two on purpose: keep 1 GB of RAM free and use a
  short video for it.
- Risks:
  - a wait that never ends: the wait has a hard limit and always ends in work;
  - a clip that looks worse: every quality level is measured against a perfect copy before it is picked;
  - larger files: `-cq 26` gave 22 MB against 19 MB; check it on ten clips;
  - other makes of card cannot all be tested here: the test encode and the fall back to libx264 are the safety net;
  - reading card memory costs a moment each time: ask per piece, not per picture.

## Changes while building
### Phase 1 (23 December 2026)
Step 0: nothing newer replaces the plan. For phase 3, the README of CTranslate2 now offers builds for AMD cards (ROCm)
([source](https://github.com/OpenNMT/CTranslate2)): check them there. On Linux, AMD's free card memory can be read from
`/sys/class/drm/card*/device/mem_info_vram_*` ([source](https://docs.kernel.org/gpu/amdgpu/driver-misc.html)).
- **Card memory, measured** (`card.NEED_MB`): the Hinglish model 3.4 GB, not the 2.3 GB the docs said. The extra 1 GB
  is Whisper's five guesses at a hard stretch; the lighter way makes one guess.
- **On the processor while the card is busy, the Hinglish model stays** (about 4x the length of the sound, against 1.5x
  for the model used without a card). Reason: half the mistakes, one alphabet in the whole transcript, and the work goes
  back to the card within a minute of it being free. A broken or too small card gets the faster model, as before.
- **A lighter way that fits now is taken at once;** the wait is only for when nothing fits.
- **Careful listening does not always finish on the processor:** only when at most 15 minutes of sound are left. More is
  left out and can be heard later (`run.py hear` goes on where it stopped), because clipping works without it.
- **The wait is one limit for a whole job,** not for each stretch, and there is none during live clipping.
- `run.py relisten` and the wide copy (`landscape`) use the manager too. `"device": "cpu"` also covers Eagle Eye.
- One commit, not one per step: the steps share one file and one set of tests.

### Phase 2 (30 December 2026)
Measured on the owner's laptop on Windows (ffmpeg 9.0.2, RTX 3050) with ten clips of 17 to 36 s from a 1080p60 stream.
- **Cut's quality is `-cq 21`, not 26.** 23 was enough for 12 clips with ffmpeg 7.1. With 9.0, 4 of 10 clips fell below
  `libx264 -crf 17` at 23 (worst clip 0.9912 against 0.9924), one at 22, none at 21 (average 0.9948 against 0.9937, files
  1.27x; the webcam part alone is up to 0.0005 lower on two clips). Compilations: `-cq 21` against `-crf 15` holds (0.9957 against 0.9933 on 6 pieces, 1.46x).
- **The encoder is tested with each step's real arguments,** once a run (0.6 s), not with a bare test picture: ffmpeg refuses
  temporal AQ, B-frames or B-frames as reference on older cards. Refused = a simpler set without those three, then libx264.
  A card with no room for the test is not judged: the next clip asks again.
- **Two clips at once only with the card.** With libx264 four clips took 61 s either way: one encode already keeps every core
  busy. With the card: 29 s instead of 34. The memory rule counts the pieces of a clip (1.0 GB for one piece, 2.4 GB for 11).
- **The seconds before the first clip** went from 36 to 30 s for ten clips, not more: every picture of a 60 fps stream has to
  be read, and one reader already fills the processor. Idea for later, not built: let the card read them.
- **`edit` shares cut's rule** for two at once; its own could not read the free memory on Windows.

### Phase 3 (31 December 2026)
Measured on the same laptop and clips as phase 2, on the AMD chip inside a Ryzen 5 5600H (Windows, ffmpeg 9.0.2, `h264_amf`).
- **AMD stands before Intel in "auto"** (the plan had Intel first), because AMD is measured and Intel is not.
- **AMD's levels:** a fixed quality number, 16 and 17 for cut and compilations, 17 and 19 for the edit. SSIM 0.9943 against
  libx264's 0.9936 (cut, 5 clips), 0.9945 against 0.9934 (3 compilation pieces), 0.9935 against 0.9932 (edit, 4 clips); no
  clip below libx264. No B-frames: the small chips have none.
- **A slow chip is left out of "auto":** more than 1.5 s for a test of 2 s of video, twice. The limit is fixed, it is not
  measured against that computer's own processor.
- **VAAPI (AMD and Intel on Linux) needs the pictures on the chip:** `card.line` puts that into the finished command, so no
  step has to know it. Only the form was tested, with a stand-in.
- **Only NVIDIA's encoder is judged by NVIDIA's free memory.** A card without room means the processor, never the next card.
- **Two clips at once helps with AMD too** (4 clips: 32 s instead of 36), so it is on there; for makes nobody measured it is off.
- **Windows' own encoder (`h264_mf`) is left out:** it can't be known which chip it uses. `h264_vulkan` and `h264_d3d12va` did
  not work here.
- **The words on other cards: not built.** The speech engine has begun to run on Apple Silicon (experimental) and on newer AMD
  cards. It looks possible, nobody has tested it with ClipKaro's models, and it needs such a machine
  ([the report](../../../../research-2026-12-30/CK-008-step0.md)).
