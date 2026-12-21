# CK-004: Voice cleaning and noise removal (two optional sound cleaners)

- **Status:** approved (21 Dec 2026)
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
<Filled when done.>
