# Spec CK-004: Voice cleaning and noise removal (two optional sound cleaners)

- **Written:** 21 Dec 2026
- **Research last checked:** 21 Dec 2026
- **Code:** ClipKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Done on 20-21 Dec 2026, in the window that wrote this spec.

- **DPDFNet** (Ceva, Dec 2025, Apache-2.0): a small model that removes noise as it streams, an extension of
  DeepFilterNet2. Paper: [arXiv 2512.16420](https://arxiv.org/abs/2512.16420); code and models:
  [github.com/ceva-ip/DPDFNet](https://github.com/ceva-ip/DPDFNet). The 48 kHz "DPDFNet-8" ONNX file is 15 MB.
  EditKaro has used it since 0.10.0 (`EditKaro/editkaro/voice.py`); the owner chose it by ear on 25 Nov 2026 over
  DeepFilterNet3 and MossFormer2 (EditKaro `docs/research.md`, section 14). It doesn't care about language.
- **Sidon** (Nakata et al., 2025, MIT): it rebuilds speech as clean 48 kHz studio-like speech. It is built from a
  w2v-BERT 2.0 feature predictor, whose base learned 143+ languages, and a DAC decoder; its makers tested it on 100
  languages. Paper: [arXiv 2509.17052](https://arxiv.org/abs/2509.17052); code:
  [github.com/sarulab-speech/Sidon](https://github.com/sarulab-speech/Sidon); weights:
  [sarulab-speech/sidon-v0.1](https://huggingface.co/sarulab-speech/sidon-v0.1). An ONNX export (MIT, 246M
  parameters, fp16 493 MB) is at [soniqo/Sidon-ONNX](https://huggingface.co/soniqo/Sidon-ONNX). Its input is the
  w2v-BERT filterbank. The official steps are in the Sidon repo's
  `scripts/dialoguesidon2/data/common/sidon_restore.py`:
  1. peak to 0.9, a 50 Hz high-pass, 16 kHz, and 24,000 samples of silence after;
  2. chunks of up to 96 s; per chunk, 80-bin Kaldi filterbank features (25 ms windows, 10 ms hop, Povey window,
     pre-emphasis 0.97), normalised per bin, the chunk padded with 160 samples on each side, and frames stacked in pairs;
  3. the previous chunk's last feature frame goes in front of the next one, and the decoder's last 960 samples are dropped.
- **UniPASE** ([arXiv 2604.14606](https://arxiv.org/abs/2604.14606), MIT, first in the objective scores of the URGENT
  2026 challenge) was not tried. It needs PyTorch (about 5 GB with its models), and its WavLM base learned English only.
  The URGENT 2025 overview found that models which rebuild speech lose sounds in languages they weren't trained on
  ([arXiv 2505.23212](https://arxiv.org/abs/2505.23212)).
- **Cleaning before writing down the words** made recognition worse in two recent studies
  ([arXiv 2603.04710](https://arxiv.org/abs/2603.04710), [arXiv 2512.17562](https://arxiv.org/abs/2512.17562)).
  So only the clips' sound is cleaned; the transcript stays as it is.

### Measured on the owner's laptop (20-21 Dec 2026, 12 cores, 14 GB)
| | DPDFNet-8 | Sidon (fp16 ONNX, 4 threads) |
|---|---|---|
| Memory at most | 0.4 GB | 1.5 GB (6 s pieces), 1.8 GB (12 s), 2.3 GB (20 s), 3.3 GB (30 s), 5.9 GB (45 s), over 10.6 GB (75 s: killed) |
| Time for 75 s of sound | 34 s on 1 core | 49 s (6 s pieces), 55 s (12 s), 70 s (20 s), 78 s (30 s), 93 s (45 s) |
| Game sound between his words, before 9.5 dB below the voice | 29.9 dB below | 16.2 (6 s), 17.7 (12 s), 18.6 (20 s), 17.9 (30 s), 17.1 (45 s) |

- **Pieces longer than 20 s are slower and use more memory, and they clean no better.**
  So Sidon's piece is the longest of 20, 16, 12, 9 or 6 seconds that fits the free memory.
- **The speech model still heard his Hindi words after cleaning.**
  - DPDFNet: on every stretch.
  - Sidon: on three of four. On one stretch it lost most of a phone call, and on another it bent one word.
  - The owner listened to all of it and chose Sidon anyway: the captions, written from the original sound, settle any doubt.
- **The test kit is in `~/.cache/clipkaro/voice-test/`:** the scripts, a throw-away environment and the Sidon files.

### The code today
- `clipper/edit.py` `mix_audio` builds a clip's sound from the clip file's own sound (`[0:a]`), the sound effects and the music.
  `encode_audio` calls it, and `edit_one` calls `encode_audio` for each clip.
  Clips render in up to 2 worker processes (`workers`), so a cleaner must not run inside the workers.
- `clipper/edit.py` `workers` already reads the free memory (`/proc/meminfo`, else psutil).
- `clipper/speakers.py` `model_file` downloads a model to `~/.cache/clipkaro/models/` on first use (`CLIPKARO_CACHE`).
- `clipper/brandkit.py` keeps each video's and clip's choices in `kit.json` (`CHOICES`), so the Studio's re-edit of
  one clip keeps its brand.
- `run.py` sets `CLIPKARO_LIVE=1` and a low priority for heavy steps while a live session runs.

## The plan
1. **`clipper/soundclean.py`** (new): both cleaners, the downloads and the memory rule.
   - Downloads happen on first use only, to `~/.cache/clipkaro/models/`.
     The versions are pinned, the sha256 is checked, and the free disk is checked first.
     - DPDFNet: `Ceva-IP/DPDFNet` revision `dd6818d00f50c836fed43a6243ebe49116de5964`.
     - Sidon: `soniqo/Sidon-ONNX` revision `a6dce244cbcd0361ef79c030e246e6f9671770c1`, the `fp16/` files.
   - DPDFNet runs with EditKaro's steps: adeclip, -6 dB, the model frame by frame, onnxruntime and numpy.
   - Sidon runs with the official steps above. The filterbank is written in numpy, so nothing new is installed.
   - The piece length comes from the free memory, checked before each clip: the longest of 20, 16, 12, 9 or 6 s whose
     measured need × 1.25 fits, with 1 GB left free (the owner's rule).
     If even 6 s doesn't fit, the clip gets noise removal instead, and `edit` says so.
   - Sidon uses min(4, cores - 1) threads, and 2 in a live session.
   - The cleaned voice is set back to the loudness the voice had (the clip's words show where it speaks).
     It is saved as `.work/sound/<clip>.<cleaner>.wav`, kept until the clip file changes.
2. **`clipper/edit.py`**: the voice in the mix.
   - New options: `--voice-cleaning`, `--noise-removal`, `--no-sound-cleanup`, and `--keep-db N|off`.
   - New settings: `"sound_cleanup": "off"` (or `"voice_cleaning"` / `"noise_removal"`) and `"sound_cleanup_keep_db": 12`.
   - Every clip that needs it is cleaned before the renders start, one at a time, with the model loaded once.
   - `mix_audio` takes the cleaned voice, with the original sound mixed in 12 dB quieter (the "keep-game" mix he liked).
   - `brandkit.CHOICES` gains `sound` and `sound_keep_db`, so a re-edit keeps them.
3. **Live clipping**: `live start <name> --voice-cleaning | --noise-removal` saves the choice in the session.
   `live next` prints the `edit` option, and the live helper passes it on.
4. **The skill and CLAUDE.md**: "voice cleaning" / "clean my voice" -> `--voice-cleaning`; "noise removal" /
   "remove noise" / "background remover" (about sound) -> `--noise-removal`; "voice only" / "no game sound" ->
   `--keep-db off`. Both go on the "only when named" list.
5. **Docs**:
   - usage, installation (where the models are kept, and removing them), troubleshooting and architecture;
   - since-v1.1 (an upgrade, off by default), the CHANGELOG, the testing guide, and requirements (memory).

## Tests
- Unit tests in `tests/test_clipkaro.py`, with no model and no download:
  - the piece-length rule for different free memories, and the fall-back;
  - the filterbank's shape and normalisation;
  - Sidon's chunk joining, with a stand-in model;
  - `mix_audio`'s filter with a cleaned voice, with the original kept and without it;
  - the options and settings, and the choice remembered in `kit.json`;
  - no download unless a cleaner is asked for.
- The check on real files: the numpy filterbank against the `transformers` one in the test kit; then the owner's
  laptop-microphone stream clipped with voice cleaning (the clipping that follows this task).

## Docs to update
`docs/usage.md`, `docs/installation.md`, `docs/troubleshooting.md`, `docs/architecture.md`, `docs/since-v1.1.md`,
`CHANGELOG.md`, `docs/test-list.md`, `docs/requirements.md`, `.claude/skills/clip-video/SKILL.md`,
`.claude/skills/clip-video/references/live.md`, `CLAUDE.md`.

## Cost and risk
- About 2 hours for one window, with no Claude usage at clip time.
- Voice cleaning adds about 45-55 s per minute of clip sound on 4 cores, and noise removal about 27 s on one core.
- Risk: Sidon sometimes turns sound into the wrong words (one stretch of four in the test). The original sound stays
  underneath, 12 dB quieter, and the captions come from the original sound.
- Risk: memory. The piece rule keeps Sidon at 2.3 GB at most, and the fall-back keeps it from crashing.

## Changes while building
<Empty until building.>
