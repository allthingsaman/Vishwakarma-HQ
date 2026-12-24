# Spec EK-018: The library gives its best: better quality first, and the right person

- **Written:** 23 Dec 2026
- **Research last checked:** 24 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
Nothing to choose online: this is EditKaro's own library. Step 0: check how the big video sites name official
uploads today (the "official" mark the search already uses) and whether a simple measure of "filmed off a screen"
exists (moire, a tilted frame, an audience in the picture) that needs no new model.

### The code today
- `library.py:73,97`: a source keeps its height; the quality measured at search time (sharp or soft, a watermark's
  corner) is kept for the judge but not used by the library-first step.
- `libraryfirst.py`: a place is "covered" by a good library moment; `names_moment` accepts a single shared name.
- His own links (`broll/his-links/`) enter the library like any source, with no note on how they were filmed.

### The evidence
Local only: the film review edited on 22-23 Dec 2026 (EditKaro's `output/`, that project's `later.md`, `decisions.md` and `studio/corrections.jsonl`).

## The plan
1. A quality grade per source in the library (`good`, `ok`, `low`) from what is measured already: height under 480,
   soft, a watermark, plus a hand mark `library --low <source> --why "filmed in a cinema"` and `--not-low`. His links
   get the measure too. One command marks the cinema-filmed sources of the last edit (by their local ids).
2. `libraryfirst.py`: a `low` moment never covers. The place is searched as usual, official uploads first, with the
   low clip's own description as extra search words ("the same scene, better copy"). The judge gets the low clip last,
   marked "low quality, from your library: only if nothing better".
3. When a better clip is chosen, the library links the two ("replaced by"), so the low one is not offered there again.
4. The right person: `names_moment` needs the full name, or the character together with the film; a single shared
   name counts only when the plan's film matches the source's film. Before any internet search, library titles that
   name the place's film or person are listed for the judge.
5. The critic's facts: a placed clip graded `low` is named in its input ("a low-quality clip at ...").

## Tests
- Unit tests: `tests/test_libraryfirst.py` grows: made-up Ramayan sources (a soft cinema copy and an official one of
  the same scene; two people sharing a name). The tests never open the real library.
- The check on real files: `--research --dry` on a copy of the last project: the wrong covers of that edit are gone.

## Docs to update
`docs/phase-3-broll.md`, `docs/usage.md` (`library --low`, the setting), the broll skill, the judge's and critic's
helper files, `CHANGELOG.md`.

## Cost and risk
One window. No heavy job. Risk: more internet searches for places the library used to cover (wanted: quality first).

## Changes while building
(24 Dec 2026)
- **"Filmed off a screen" has no simple measure.** The geometry can be measured without a model, but about one clean clip in
  three is called filmed too (https://farid.berkeley.edu/downloads/publications/ih08.pdf,
  https://link.springer.com/10.1186/s13640-015-0096-z). So: the words of the title, a mark by hand, and the judge, who sees
  the pictures and may write `"low": "filmed in a cinema hall"` in its notes. A mark by hand always wins.
- **A watermark makes only an unofficial upload low.** The measure also fires on official uploads (their own logos).
- **GIFs and pictures are not graded:** they are small by nature and never cover a place.
- **Official uploads** are still known by the channel list and the site's own mark
  (https://support.google.com/youtube/answer/3046484): nothing to change.
- **The wrong covers had three causes, not one:** a shared first name, another role of the same actor, and the right character
  in the wrong film. All three are fixed: a place is covered only by the full name, or by the character with the film; and
  by that film when the plan names it.
- **The library's titles join the search, not only a list for the judge:** the videos they name (at most 6 for one subject)
  are searched by picture too, without using any Gemini minutes.
- **"Replaced by" is a table of its own** (`better_copies`: which moment, which better clip, where). The library's old
  `replaced_by` means that a source is gone, and a low-quality one is not. For an exact scene the low moment is not
  offered in later videos either; for a mood only that place is closed to it.
- **The critic's fact is a "could"** and costs no points: a better copy can't always be found, and the fixing would go round
  in circles.
- **The tests are in `tests/test_lowquality.py`:** `test_libraryfirst.py` never existed.
- The stricter name check took 20 s for a plan of 142 places at first; with every answer remembered it takes 9 s.
