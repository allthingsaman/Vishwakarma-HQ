# CK-008, Step 0 again, for phases 2, 3 and 4

Written 30 December 2026, evening. Nothing was encoded, benchmarked or installed. No ClipKaro or HQ file was changed.

Marks used: **[read]** = I opened the page or file. **[search]** = from a search summary only. **[laptop]** = read on this laptop. **[memory]** = my own knowledge, not checked today.

## Read this first
1. **Phase 2 is being built right now.** ClipKaro has a phase 2 commit from today (`2b3f896`) and uncommitted changes in `card.py`, `common.py`, `compile.py`, `cut.py`, `edit.py` and the tests. HQ still says "phase 1 of 4". Whoever builds it should get points 2 and 3 below. [laptop]
2. **Possible gap in the encoder test.** `card._works` tests `h264_nvenc` with no quality options. The real line uses `-temporal-aq 1` and `-b_ref_mode middle`. ffmpeg stops with "not supported" on cards that lack them (some older NVIDIA cards). There the test passes and every real encode fails. The processor fallback saves the clip, but the card is never used. Fix: test with the step's real arguments, and try a simpler set if that fails. [read: ffmpeg 7.1.5 `nvenc.c` has both errors. Which card models lack them: memory]
3. **This laptop's AMD card cannot encode H.264 today.** Its video driver lists only MPEG-2, JPEG and VP9, no H.264. `mesa-va-drivers-freeworld` is not installed. Vulkan shows H.264 encode on one card only, apparently the NVIDIA one. So the "Done when" line "the AMD card makes a clip" needs that driver package from RPM Fusion first. It is free, but needs the owner's sudo. [laptop] [search: freeworld is the usual fix, https://github.com/LizardByte/Sunshine/issues/4464]

## Local ffmpeg facts [laptop]
- `ffmpeg 7.1.5` (`ffmpeg-7.1.5-1.fc43`), built with `--enable-nvenc --enable-libplacebo --enable-vulkan --enable-opencl --enable-libvpl --enable-libx264`.
- H.264 card encoders listed: `h264_nvenc`, `h264_amf`, `h264_qsv`, `h264_vaapi`, `h264_vulkan`.
- hwaccels: vdpau, cuda, vaapi, qsv, drm, opencl, vulkan.
- CUDA filters: only `hwupload_cuda`. No `scale_cuda`, `overlay_cuda` or npp filters.
- Other card filters: `libplacebo`, `gblur_vulkan`, `avgblur_vulkan`, `scale_vulkan`, `overlay_vulkan`, `boxblur_opencl`, `avgblur_opencl`, `overlay_opencl`, `scale_vaapi`, `overlay_vaapi`.
- NVIDIA RTX 3050 Laptop, driver 580.196.07, 4096 MB, 3757 MB free when read.
- AMD (Cezanne, Vega): `/sys` shows 512 MB own memory (486 MB in use) and about 8 GB shared memory.
- Python 3.14.10. Installed: ctranslate2 4.8.5, faster-whisper 1.2.1, onnxruntime 1.31.1.
- Newest ffmpeg upstream: 9.1 (20 Nov 2026). The 7.1 branch is at 7.1.6 (1 Dec). [read: https://ffmpeg.org/download.html]

## Phase 2: cut and compilations

### Keep as planned
- Cheaper blur on the processor: no CUDA blur filter exists upstream except `bilateral_cuda`, which keeps edges and is not a background blur. [read: FFmpeg `libavfilter` file list on GitHub; https://ffmpeg.org/ffmpeg-filters.html]
- No GPU filter chain: this normal install has no `scale_cuda` or `overlay_cuda`. [laptop]
- One encoder choice in `card.py` with a level per step: still the simplest way. [laptop]
- Quality measured against a perfect copy, not copied from the web: I found no trustworthy NVENC number for this kind of video. [search]
- Two clips at once: `edit.workers` already has the rule (4+ cores, 4+ GB free). [laptop]

### Better option found
- Only the encoder test fix (point 2 above). It changes plan step 2: "test with the real arguments".

### Worth knowing
- YouTube's figure for 1080p60 uploads is H.264 High, about 12 Mbps. [read: https://support.google.com/youtube/answer/1722171] The spec's cut clips are about 5 to 6 Mbps, today and with the card. Quality measured the same, so no change is needed. A higher bitrate would be a separate choice.
- The spec says `-cq 26` for cut. The uncommitted code says `CUT_CQ = 24`. The builder should write why under "Changes while building".

### Step 0 question
- "Can ffmpeg now do the scale and blur on the card on a normal install?" **Answered: no, not in a useful way here.** Vulkan and OpenCL blur filters are listed, but I did not test them. Using them with NVENC means moving frames between systems.

### Could not check
- Whether the Vulkan blur would be faster (no encodes allowed).
- What ffmpeg the Windows and Mac installs get.

## Phase 3: cards of other makes

### Keep as planned
- Try encoders in order with a short test encode, else libx264: it is the only safe detection. This laptop proves it: `h264_vaapi` is listed but cannot work. [laptop]
- Skip the memory check where it cannot be read. [laptop: `card.ask` already does this]
- A careful starting quality value plus "not tested on a real machine" for Intel, Apple and Windows AMD. [memory: no such machines here]

### Better option found (changes the plan)
**a) VAAPI needs more than new encoder arguments.** `cut.py` adds `-pix_fmt yuv420p` after the encoder line. VAAPI needs a device (`-vaapi_device /dev/dri/renderD12x`) and `format=nv12,hwupload` at the end of the filter chain. So each `ENCODERS` entry needs three parts: arguments before the inputs, a filter tail, and output arguments. With two cards, try each `renderD*`. The test encode must use all three. [memory for the VAAPI form; the ffmpeg wiki page blocked me] [laptop for the `cut.py` line]

**b) Quality options per encoder.**
| Encoder | Start from | Source |
|---|---|---|
| VAAPI | `-rc_mode CQP` with `-qp` or `-global_quality`; not every driver has every mode | [read: https://ffmpeg.org/ffmpeg-codecs.html] (`-qp` itself: memory) |
| QSV | `-global_quality` 1 to 51, lower is better | [read: same page] |
| AMF | `-rc cqp`, or `-rc qvbr -qvbr_quality_level` (higher is better) | [search: https://github.com/GPUOpen-LibrariesAndSDKs/AMF/wiki/Recommended-FFmpeg-Encoder-Settings] |
| VideoToolbox | `-q:v` 1 to 100, higher is better, **Apple Silicon only**. Intel Macs must use a bitrate (`-b:v`) | [read: FFmpeg `videotoolboxenc.c`] |

**c) The words on a Mac: there is now a ready way, but it is experimental.** CTranslate2 4.9.0 (10 Nov 2026) added an Apple Metal backend, shipped in the Apple Silicon wheels. [read: https://raw.githubusercontent.com/OpenNMT/CTranslate2/master/CHANGELOG.md] You must ask for `device="mps"`; "auto" stays on the processor. `int8_float16` runs as `float16`, so it needs more memory. [read: https://raw.githubusercontent.com/OpenNMT/CTranslate2/master/docs/hardware_support.md] The newest is 4.9.5 (24 Dec 2026) [read: PyPI], so new installs may already have it.

**d) The words on AMD: ready wheels exist, but not for this laptop.** AMD (ROCm) support arrived in 4.7.0 (3 Feb 2026). Each release ships `rocm-python-wheels` for Linux (281 MB) and Windows (198 MB) on GitHub, not on PyPI. [read: GitHub releases API] Docs name RDNA 2 and RDNA 3 cards (RX 6000 and 7000). [read: hardware_support.md] This laptop's Vega chip is not one. The user also needs AMD's ROCm libraries. [read: https://opennmt.net/CTranslate2/installation.html]
- Code trap: ROCm uses `device="cuda"`. [read] ClipKaro reads "cuda" as "NVIDIA" (`nvidia-smi`, NVIDIA library installs, messages). `card.NEED_MB` was measured on NVIDIA only. [laptop]

**e) whisper.cpp (Vulkan): not a ready way.** Its official release files have CPU, CUDA and OpenCL-for-Adreno builds, no Vulkan build. [read: GitHub releases API, build b5907, 20 Nov 2026] The Python package `pywhispercpp` has CPU wheels only; Vulkan means building from source. [read: https://pypi.org/project/pywhispercpp/] It also needs the model converted. I found no whisper.cpp build of the Hinglish "Prime" model ClipKaro uses. Community builds exist for its sister model "Apex". [search: https://huggingface.co/gouravg8/gtm-hi2hing-ggml]

**Advice for plan step 5:** do not ship words on other cards in this task. Write in the docs: Apple Silicon and newer AMD cards look possible with the same library; nobody has tested them. Turning either on needs a real machine. MLX was not chosen: `mlx-whisper` on PyPI is still 0.4.3 from August 2025. [read: PyPI]

### tinyasr (dkaraush/tinyasr), checked on request
- Apache-2.0, code and models. Created 9 Nov 2026, last push 29 Dec, 9,720 stars. [read: GitHub API, README]
- **No Python binding and no command-line program** in the README. It is a Rust library with a C interface, built with `cargo`. ClipKaro would have to write the bridge and ship built files for three systems. [read: https://raw.githubusercontent.com/dkaraush/tinyasr/HEAD/README.md]
- **Hinglish: not mentioned at all.** One shared Hindi/Marathi/Urdu model (`hi-mr-ur`). Output script is not stated; scoring suggests Devanagari (my guess). [read]
- Word timestamps, punctuation, language ID: claimed. [read]
- Hindi error rate, author's claim (400 clips per set): [read: https://dkaraush.github.io/tinyasr/benchmark.html]

| Set | tinyasr | Whisper large-v3-turbo |
|---|---|---|
| FLEURS | 10.4 | 30.3 |
| Common Voice 17 | 10.8 | 43.2 |
| Kathbath | 11.4 | 30.8 |
| GramVaani (hard, rural speech) | 31.0 | 60.4 |

- **It cannot be compared with ClipKaro's Hinglish model.** That model's card gives 28.7 on FLEURS, but scored in English letters with its own method. [read: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Apex] None of these sets is game streams.
- **Verdict: not a fair fallback yet.** It may be much faster than turbo on a processor. But Hinglish is unproven, and it needs new build work. It uses no card, so it is outside CK-008. If wanted, make a separate small trial on real stream audio, with the owner's yes.

### Step 0 question
- "Does CTranslate2 now run on AMD, Intel or Apple cards, or does another engine do it as well in Hindi and Hinglish?" **Part answered:** AMD (newer cards) yes, Apple Silicon yes (experimental), Intel cards no. **Open:** speed and quality of the Hinglish model on them.

### Free card memory on other makes
- AMD on Linux: `/sys/class/drm/card*/device/mem_info_vram_total` and `_used` work here. **Careful:** a built-in card shows only its small own slice (512 MB here), though it can also use shared memory. Do not call it "too small" from that number. [laptop]
- AMD or Intel on Windows, Intel on Linux: no simple way found. Skip the check, as planned. [could not check]
- Apple: memory is shared with the system. Free RAM is the sensible stand-in. [memory]

### Falling back
- Keep the rule in the code: any failed card encode is redone with libx264. It works for every make. [laptop]

### Could not check
- Any encoder on real Intel, Apple or Windows AMD machines.
- Whether faster-whisper 1.2.1 passes `device="mps"` through cleanly.
- Whether the ROCm wheel list includes Python 3.14 (the search says 3.10 to 3.14). [search]

## Phase 4: one reading, and the voice cleaners

### Keep as planned
- Measure first for one reading. The two scans read differently: action scan 256x144, Eagle Eye 192x108, both 4 a second; Eagle Eye reads in 10-minute pieces side by side, on the card. [laptop]
- Voice cleaners: ask the owner before installing, and keep only if at least twice as fast. [laptop: processor build is installed]

### Better option found
- For one reading, plain ffmpeg is enough: one read, then `split` into two sizes and two outputs. No new library. Eagle Eye's shrink uses `flags=area`; the action scan uses the default. Keep each as it is, or the answers will change. The blanked webcam box is done in Python, so it stays. [laptop for the scan code; `split` from memory]

### The card build of onnxruntime (the Step 0 question, answered)
- `onnxruntime-gpu` 1.32.0 (13 Nov 2026) has Python 3.14 wheels: Linux 251 MB, Windows 158 MB. [read: PyPI]
- **New cost the spec does not mention:** it wants **CUDA 13** libraries and cuDNN for cu13. [read: PyPI requirements] ClipKaro installs CUDA 12 libraries for the words. So this is a second set, a much bigger download than the wheel. Exact size not checked. CUDA 13 also drops some older NVIDIA cards. [memory]
- CUDA 12 builds of newer versions are published outside PyPI. [search] The builder should look for one that reuses the CUDA 12 libraries. That could make the download much smaller.
- On other makes: `onnxruntime-directml` (Windows) is at 1.24.4 from March 2026, behind the main package. [read: PyPI] Leave other makes on the processor.

### Could not check
- Total CUDA 13 download size.
- Speed of the voice cleaners on the card (no model runs allowed).

## Rules check
Everything above is free. Nothing changes what the task delivers. Every new path keeps the processor fallback, so a machine with no card is not affected. The one owner question already in the spec stays: may the card build of onnxruntime be installed.
