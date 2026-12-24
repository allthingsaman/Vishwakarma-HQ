# CK-004: Voice cleaning and noise removal (two optional sound cleaners)

- **Status:** done (21 Dec 2026)
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 20 Dec 2026, in a ClipKaro window, after a live stream recorded with the laptop's microphone
- **Approved:** 21 Dec 2026: "So let's make the task, implement that, and then we will do clipping with that."
- **Spec:** [spec.md](spec.md)

## What you want
In the owner's words: "I am thinking of a feature in our ClipKaro, like we don't have to always use it. If user want
this feature, they can explicitly say that." After testing two models on his stream: "I am thinking of keeping both
model. With ClipKaro, both will be optional for any mode. User if want explicitly say in chat to use that."

- **Voice cleaning** (his name for it) uses **Sidon**. It rebuilds the voice as clean studio-like speech, which also
  fixes the far, "robotic" sound of a laptop microphone.
- **Noise removal** (the name for the second one) uses **DPDFNet-8**, the model EditKaro already uses. It takes the
  noise and the game sound down and keeps the voice as it was recorded. It is light and fast.
- Both are off unless the user asks for one in the chat ("voice cleaning", "noise removal"), in quick, standard or deep
  mode, and in live clipping.
- Sidon's piece length is not fixed: "I want you to be variable depending on how much memory has been free."
- Neither model downloads at install: "it will only download when user asks for this feature ... and then keep
  forever until user uninstalls."

## Why
His stream of 20 Dec 2026 was recorded with the laptop's microphone, because his own microphone
was off. His voice sounds far and robotic, and the game is almost as loud as he is. Four 75-second stretches were
tested; the files are in ClipKaro's `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/voice-test/`.
He liked both cleaners and chose Sidon as his favourite.

## Done when
- "voice cleaning" in the chat: `edit` prints that the clips' voice was cleaned with Sidon, and the clips sound like
  the test files (the cleaned voice, with the game kept 12 dB quieter underneath).
- "noise removal": the same with DPDFNet.
- Neither model is downloaded until a user asks for it. After that it stays, and it is never downloaded again.
- With little free memory, Sidon works in shorter pieces. If even the shortest piece doesn't fit, that clip gets noise
  removal instead, and `edit` says so. Nothing crashes the computer.
- A clip edited again (in PostKaro's Studio) keeps the cleaner it was made with.
- `python run.py test` passes, with new tests.

## The way back
Both are off by default, so nothing changes for anyone who doesn't ask. Once asked, `edit --no-sound-cleanup` edits
without one again. `"sound_cleanup"` in settings.json turns one on for every video. `--keep-db off` gives only the
cleaned voice, without the original underneath.

## Not in this task
- Using the cleaned sound to write down the words. The speech model keeps hearing the original sound, because
  cleaning first made speech recognition worse in 2025-26 studies.
- The language check that heard his laptop-microphone stream as English (it was Hinglish): a separate fix.

## Result
21 Dec 2026. ClipKaro commit `f560e0f` on `develop`, released as v3.3 in `bac450e` the same day (main and the tag
are his).

- `edit --voice-cleaning` (Sidon) and `edit --noise-removal` (DPDFNet) work as asked. Both are off by default.
  The clip's own sound stays 12 dB under the cleaned voice. The choice is saved with the video, so the Studio's
  re-edits keep it. `live start --voice-cleaning` passes it to every piece of a stream.
- Neither model downloads at install. Each one downloads the first time it is asked for, is checked (size and
  sha256), and is kept in `~/.cache/clipkaro/models`. The installation guide says where it is and how to remove it.
  The copies already on the laptop from the tests were moved there, so nothing was downloaded again.
- Sidon's piece length comes from the free memory before each clip: 20, 16, 12, 9 or 6 seconds, always leaving 1 GB
  free. When even 6 seconds doesn't fit, that clip gets noise removal, and `edit` says so. The free memory is read on
  Linux, Windows and Mac.
- Checked on example D of his stream:
  - Noise removal gives exactly EditKaro's sound, sample for sample.
  - Voice cleaning gives the same speech, at the same moments, as the Sidon file he liked: the loudness curves match
    at 0.975. The waveform differs a little, because the pieces are now 20 s.
  - For 75 seconds of sound: noise removal took 36 s and 0.4 GB, voice cleaning about 70 s and 2.6 GB.
- Also fixed: `fetch --retranscribe` now makes the voices and the raised-voice hints again for the new transcript.
- Tests: 260 pass (`run.py test --full`), 17 new.
- The first real use, the same day: 16 clips of his laptop-mic stream (standard mode with deep clips, his gaming
  brand), made with voice cleaning. Every clip was cleaned in 20 s pieces (7 GB was free), in 10 to 36 s per clip,
  5.5 minutes in all for 6.5 minutes of clips: about the clip's own length, faster than the "about a minute per
  clip" first written, so the docs now say that. Memory peaked at 2.7 GB, the whole edit took 10.5 minutes, and the
  quality check found nothing to fix.
