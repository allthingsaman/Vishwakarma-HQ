# EK-031: Four fixes from the owner's review of EK-022 to EK-028

- **Status:** building
- **Project:** EditKaro
- **Kind:** fix
- **Size:** one window (four small pieces)
- **Asked:** 25 Dec 2026, in his review: "I am approving all of this, your solution with my suggestion"
- **Approved:** 25 Dec 2026: "yes, I approve all three tasks, build everything in one run"
- **Spec:** [spec.md](spec.md)

## What you want
1. **A blocked proof page:** EditKaro takes the next good page that says the same. When none works you get the PDF or find a page yourself, "but you have to
   tell that I already tried these and these are not working, so I don't end up sending the same one".
2. **Proof in a vertical video:** the page is laid out narrow, like on a phone, so its words are big enough to read.
3. **The blur:** the area at your wrist stays sharp, so a black watch is not lost.
4. **The B-roll library:** the 1,089 clips without a shelf get one. A helper reads their titles once and sorts them,
   by what a person would know: a duel named with "episode 6" and no film belongs to its franchise and its show.

## Why
These are the flaws found in the examples you looked at on 25 Dec 2026.

## Done when
- A made-up fact whose first page is blocked shows the second one. With all pages blocked, the message lists each page tried and why it failed, and a link from
  that list is recognised when you paste it.
- A proof page in a 1080 x 1920 video has its marked line at least as large as the captions.
- In your review video the watch is sharp and no sharp ring of the room is seen around the hand. If the trial shows a ring, this piece is left out and you
  are told.
- `python run.py library --tree` shows far fewer clips not sorted. Nothing is deleted, a backup is made first, and `--undo` brings everything back. Fan dubs and
  reaction videos are marked and come last.
- New clips are sorted the same way after each video.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
`"library_tree"` and `library --undo` as today; `"blur_keep_wrist": false`; the rest: the previous commit.

## Not in this task
Copies of blocked pages from web archives: that goes around the wall. A black thing behind black hair: a tip for recording, already in the guide.

## Result
