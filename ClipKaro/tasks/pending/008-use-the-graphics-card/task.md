# CK-008: Use the graphics card wherever it saves time, and never crash when it is busy

- **Status:** building (phases 1, 2 and 3 of 4 done, 31 December 2026; phase 4 needs your yes for an install)
- **Project:** ClipKaro
- **Kind:** feature
- **Size:** big (in four phases, one window each)
- **Asked:** 23 December 2026, in a chat about the whole family. EditKaro has its own task for the same rule.
- **Approved:** 23 December 2026: "you should go with your recommended approach, and you can make the task"
- **Spec:** [spec.md](spec.md)

## What you want
- "If a person have a graphic card, our software should use the graphic card wherever it can be used, because that
  will significantly save time."
- "When the process start, we have to see how much graphic card memory is currently free, and we have to work on that
  ... our software shouldn't crash the whole thing, and it should keep watching graphic card memory while processing
  that task, and use what is remaining."
- If the card is busy at the start, wait for it (10 to 15 minutes) before falling back to the processor: an hour on
  the card beats four hours on the processor.
- The software finds the card by itself, of any make, not only NVIDIA: "It should on its own find if the system have
  a graphic card or not, and if it have a graphic card, it should switch its processing to that."
- Where the card would save only a few seconds, it does not matter. Claude decides those.

## Why
An audit on 23 December 2026 (no code changed) found:
- **Cut** always uses the processor: 25 s for a 30-second clip. With the card's encoder and a cheaper way to make the
  blurred background behind the webcam, the same clip took 10.5 s, with the same picture quality. On a stream with
  44 clips that is about 11 minutes.
- **Compilations** always use the processor.
- **The video is read twice** on a long stream: once for the "big action" scan and once for Eagle Eye.
- **Only live clipping looks at the card's free memory first.** Writing down the words starts again from zero when the
  card fills up, careful listening stops, and the edit stops if the card's encoder fails in the middle.
- **Only NVIDIA cards are used.** A laptop with an AMD or Intel card, or a Mac, does everything on the processor.

Already on the card: writing down the words, careful listening, the edit's final video and Eagle Eye's scan.

## Done when
- With the card free, `python run.py cut` makes a webcam clip at least twice as fast as today, and the picture is as
  good as today's (measured against a perfect copy; the numbers are in the spec).
- With the card made busy on purpose by another program:
  - a short step carries on, on the processor or with what is left of the card;
  - writing down the words waits (it says so on screen), then runs with what fits;
  - nothing stops with an error, and work already done is kept.
- A card that fills up in the middle of a job loses at most the piece being worked on, never the whole job.
- `python run.py gpu` says which card was found and what will run on it.
- On this laptop the second card (the AMD one built into the processor) makes a clip when the NVIDIA one is switched
  off in the settings. That proves a non-NVIDIA card works.
- `python run.py test --full` passes, with new tests for the card manager that need no card.

## The way back
- `"encoder": "x264"` in `settings.json`: every video is made on the processor, as before.
- `"device": "cpu"`: nothing uses the card.
- `"webcam_blur": "full"`: the old, slower background blur.
- `"card_wait_min": 0`: never wait for a busy card.

## Not in this task
- EditKaro: it has its own task, made by the owner on his other laptop. The card manager is written so EditKaro can
  copy it.
- The small AI models (laughs, voices, faces, on-screen text): they take seconds, and the card version of their
  library is a download of hundreds of MB for every user.
- The zoom-and-captions loop of the edit: it is not the slow part.
- Writing down the words on AMD, Intel or Mac cards, unless phase 3 finds a ready way: the library ClipKaro uses for
  that works on NVIDIA only. Making the video does work on all of them.
- PostKaro's and DesignKaro's rare encodes: small fixes later, with no task.

## Result
**Phase 1, the card manager: done 23 December 2026** (ClipKaro `5c82b47` on `develop`, not released yet).
- Tested with the real models and a small program that takes the card's memory: at the start (it waited, then used the
  card), in the middle (only the stretch being heard was done again), and with no waiting allowed (it began on the
  processor and went back to the card by itself). An edit whose card encoder was killed halfway came out whole.
- With a free card the words are exactly the same as before.
- Found on the way: Hinglish needed 3.4 GB of card memory at its hardest moments, so any 4 GB card with less free
  could fail. It now has a lighter way that needs 2.4 GB.
- To watch: when the card stays busy for longer than the wait, Hinglish on the processor takes about 4 times the length
  of the sound until the card is free again.

**Phase 2, cut and compilations: done 30 December 2026** (ClipKaro `2b3f896` to `626dce1` on `develop`, not released yet).
- **Cut is 2.2 times as fast.** Ten webcam clips of your own stream: 251 and 231 seconds before, 113 and 104 now, everything
  included. Making the clips alone went from about 20 seconds each to about 8.
- **The picture is at least as good.** Compared with a perfect copy, none of the ten clips is worse than before. The files are
  about 1.3 times as big.
- **Two clips at once** when the card makes the video and enough memory is free. `edit` now does it on Windows too; it never
  did there, because it could not read the free memory (4 clips: 50 seconds instead of 63).
- **Older NVIDIA cards** that refuse some of the newest options get a simpler way by themselves. A card that fails twice in a
  row is left alone for five minutes, so a broken one does not cost time on every clip.
- 375 tests pass, and the start-to-end test too.
- Not tried: a real older NVIDIA card, a card that fills up in the middle of a cut with two clips at once, and a whole real
  compilation (single pieces were measured).
- Found on the way, older: `edit` stopped when the project lies on another drive than ClipKaro (Windows). Repaired on
  31 December after the owner's yes (ClipKaro `625f0db`), with the wide version and the review Studio, which stopped too.

**Phase 3, cards of other makes: done 31 December 2026** (ClipKaro `32fd550` and `5a6e483` on `develop`, not released yet).
- **The second card in this laptop makes clips.** The small AMD chip inside the processor made ten webcam clips in 111 and 105
  seconds; the processor alone needs 185 and 175. An edit takes half the time. That is about as fast as the NVIDIA card.
- **The picture is as good** as the processor's in every clip measured. The files are bigger: 1.5 times for cut, 1.8 for
  compilations, 1.4 for the edit.
- **ClipKaro finds the card by itself.** NVIDIA comes first and works exactly as before. Then AMD, Intel, a Mac's own chip, and
  AMD or Intel on Linux. Each one is tested for a moment first. When none works, the processor makes the clips, as always.
- `python run.py gpu` names every chip and says which one makes the videos. The install says it too.
- **Not tried on a real computer: Intel, Macs, and AMD or Intel on Linux.** Nobody here has one ready. The docs say so in a
  table and ask people with such a card to send what `run.py gpu` prints.
- Writing down the words still needs an NVIDIA card (see the spec).
- 389 tests pass, and the start-to-end test too. A real cut with "no room on the card" and one with a broken encoder both
  finished on the processor, and every clip plays.
