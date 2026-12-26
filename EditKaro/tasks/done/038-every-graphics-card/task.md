# EK-038: Every make of graphics card

- **Status:** approved, building
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (four phases, one window each)
- **Asked:** 25 Dec 2026 (the ideas list), again 26 Dec 2026
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
EditKaro finds the graphics card in the computer by itself and uses it wherever it can, whoever made it: NVIDIA, AMD or Intel. Today an NVIDIA card
does nearly all of the work; with only an AMD or Intel card, writing down your words and most video work fall back to the processor, which takes
several times as long.

## Why
Many people who will install EditKaro don't have an NVIDIA card. Your own computer is fine as it is, so the first rule of this task is: **nothing
changes for NVIDIA.**

## Done when
- `python run.py gpu` names every graphics chip in the computer, says which one EditKaro uses, and what runs on it.
- With an AMD card only (tried on your laptop with its NVIDIA card hidden from EditKaro): videos are read and saved on it, each small model moves
  there **only when it is really faster there with the same answers**, and your words are written down on it if that is faster and just as good.
- Each of these tries itself once on the computer and falls back to the processor by itself. A card is never used because it is there, only because it helps.
- With your NVIDIA card every command gets exactly the same instructions as before. A test compares them, letter by letter.
- The guide says honestly what was tested and what was not.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
`"card": "off"` (everything on the processor) or `"card": "nvidia"` (as today) in the settings. The switches there are today stay.

## What needs you
- Your yes before phase 3 downloads a speech model in another format (0.55 to 1.6 GB, once, on D).
- **Real computers with other cards.** Your laptop has two chips: the NVIDIA card and a small AMD one inside the processor. The small one can test
  that everything *works* on AMD. It can't show how *fast* a real AMD card is, and nothing here can test Intel or Linux. If a friend has such a
  computer: one command (`gpu --report`) and the text it prints.

## Not in this task
Macs. Phones. The small AI chips ("NPU") in new laptops: later, when somebody has one. Using two cards at the same time. Any speed-up for NVIDIA.

## Result
Built in four phases on branch `ek-038`. EditKaro knows every graphics chip in the computer, uses the NVIDIA one as before, and on AMD or Intel lets every step try itself once.

Tried on the owner's laptop with `"card": "amd"` (the small AMD chip inside the Ryzen 5 5600H, 0.5 GB of its own; the computer was busy all the time, so the times are "about"):
- `render`, `export`, `blur` and `final` ran through on a 5-second 4K clip with the chip's encoder; `render`, `export` and `blur` on a 9-second 1080p clip (there the processor writes).
- `gpu --try` gave a verdict and a reason for every model: 6 on the chip (pictures 542 ms against 1,198; words on them 560 against 1,180; the outline 284 against 966; whose
  voice 158 against 864; laughs and claps 991 against 1,494; expression 208 against 297), "where your hands are" on the edge (once yes, once no), the hand's shape and the voice
  cleaner on the processor. The better outline model works there but needs 0.88 s a picture and 39 s to open: too slow.
- The same results as on the processor: `gestures` (the same moment, points at most 0.0001 apart), the words on 16 pictures (letter by letter), the picture model's answers (0.1 % apart
  from the same model on the processor). The B-roll search uses the full picture model on a chip and the small one on the processor, as it does on NVIDIA, so its order of pictures is not the same.
- **The words: no.** ffmpeg's `whisper` filter (whisper.cpp, Vulkan) runs on the AMD chip. Three minutes of real Hinglish, the same model (large-v3-turbo): 233 of 607 words heard, 78.6 % wrong,
  word starts 0.16 s off in the middle case and up to 7.6 s, 7 min 04 s. The processor as today: 595 heard, 18.5 % wrong, 0.02 s, 6 min 21 s. The first minute the same way without the
  chip: 59 % wrong, so it is the filter's way of hearing. Speech stays on the processor; nothing was built for it and nothing is downloaded. (The 10-minute recording was not run after that.)
- The NVIDIA photograph (`tests/data/card-nvidia.json`) is unchanged since the first commit, also with a second chip in the computer, in either order.
- Tests: `tests/test_card_photo.py`, `tests/test_every_card.py`, a new class in `tests/test_windows.py`. The whole suite: 85 files, 1,913 tests, 4 failures, all four the known "First run setup"
  ones of a folder without `.venv` (test_end_to_end two, test_gaming_cut one, test_timing one). **They must run once after the join.**
- Not tried by anyone: Intel, Linux with AMD or Intel, an AMD graphics card of its own. The guide says so.

**Decided for him while he was away** (say it, and it changes):
- DirectML stays (no second way beside it).
- "auto" is NVIDIA, then AMD, then Intel. On a computer where no chip can be listed: as before EK-038 (NVIDIA's way, which tries itself).
- On another make, `"encoder": "nvenc"` means the processor; `"card"` means that make's encoder, also where it isn't faster.
- Speech stays on the processor on other makes (the exam failed). The way that could work (building whisper.cpp ourselves) is a task of its own, and only worth it for a real AMD card.
- VAAPI writing on Linux left out (above).
- `gpu --report` hides names, folders and the computer's name.
