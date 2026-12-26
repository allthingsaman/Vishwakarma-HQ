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
