# EK-031: Four fixes from the owner's review of EK-022 to EK-028

- **Status:** done (26 Dec 2026)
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
Built on 25 and 26 December 2026 (EditKaro commits f2810e1, 76eb708, a4b2d6d and 3f13577, on the branch `ek-031`).

1. **A blocked proof page gives way to the next one.** Up to 3 spare pages a fact. When none works, the message, the to-do list and the final storyboard name every page
   tried and why it failed. Paste one of them and its box says "I already tried this page", with a button to open it once more.
2. **A proof page in a vertical video is narrow, as on a phone.** Its marked words are at least as large as the captions and stand above the apps' buttons.
3. **Your watch stays sharp with your hand.** In 10 seconds of an older recording, in front of a black bag, the watch went into the blur in 6 places: all 6 are whole
   now, and nothing else changed in those 420 pictures. No ring of sharp room. In your last review nothing changed: the watch was right already. The blur takes 2 to 3 % longer.
4. **"Sort my library".** Tried on a copy: 1,091 clips on no shelf before, 402 after, and only 1 of those has a moment that can be used. Nothing was lost, and the way back
   brought everything back. 1 fan dub and 4 reactions come last now. `final` says when 30 or more new clips wait.

EditKaro's full tests pass (1,637, 1 skipped, none failed), with new tests for all four pieces.

**Not perfect:** a black strap in front of something just as black can still go soft for a moment. A PDF in a vertical video can't be laid out again, so its words can stay small
(you are told). 27 clips wait for an answer from TMDB or Wikidata.

**To check:** [ ] the pictures and clips in `D:/EditKaro/review-26-dec/2-four-fixes/`; [ ] the list in `D:/EditKaro/review-26-dec/2-library-sorted/`; [ ] the real library: the
answers are ready, they are put in when this is joined; [ ] your watch in your next blurred video (a whole video was not blurred with the new step).
