# EK-023: The B-roll library sorted by type, franchise, title and character

- **Status:** done (25 Dec 2026; the real library is sorted after the merge, and the next edit is the real test)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
You make movie reviews, anime reviews and gaming videos, and you don't want "one cluttered pile that gets slower as it
grows". So the library is sorted like a tree:

**type** (movies, anime, games) → **franchise** → **title** → **character or person**

- The matching branch is searched first, then wider when it has nothing good.
- A crossover sits in both franchises ("should crossover sit in both franchise? Yes").
- Everything already in the library moves over safely, with a backup.

Added on 25 Dec 2026, when you asked "is there any improvement or suggestion from your side" (Claude's suggestions, taken while you
were away; say so if you don't want them):
- **Versions of a character.** The same character in a film, an anime and a game, or played by two actors, is one character with
  separate versions, so a video about the film never gets the game's clip by mistake.
- **Thin branches.** `library --tree` also says where the library is weak: a character with only low-quality clips, no official one, or
  only clips already used in your last videos.

## Why
The library can already store a franchise, but not one was ever saved. Of its 2,208 sources only 164 say who or what they are
about, so it often can't tell which film a clip belongs to.

**What to expect, honestly:** mostly better matches, not speed. Matching 142 places takes about 25 seconds today, and 66 in
a library made 10 times bigger for the test. The tree keeps that near 25, which is little in an edit that takes hours.

## Done when
- `python run.py library --tree` shows the tree with how many clips each branch holds, and what has no branch yet.
- `python run.py library --tree --dry` shows what would be sorted where, and writes nothing.
- After sorting: the same number of sources, moments, uses and searches as before, and a backup next to the library.
- A place is searched in its own branch first; a test shows it goes wider when the branch has nothing good.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Settings `"library_tree": false` searches everything at once, as before. The sorting only adds labels; the backup is there too.

## Not in this task
Moving files into folders: one trailer belongs to many characters, so labels do this better. Looking for newer footage (EK-024).

## Result
**25 Dec 2026 (EditKaro commits f627449, b697dcc and 5857404, for 2.3.0):**
- `python run.py library --tree` sorts the library and shows it: type, franchise, title, who is in it, what is not sorted yet, and the thin
  branches. `--dry` writes nothing. `--undo` takes it off again. `--put` puts a clip or a title right by hand, for good.
- **On a copy of the real library:** 1,117 of 2,208 sources sorted, in about 2 minutes. The same number of sources, moments, uses, searches
  and files as before. A second run changes nothing, and after `--undo` every table was as before.
- **A place's own title comes first,** then its franchise, then everything. A crossover is in both its franchises.
- **A film never gets the game's clip,** or the same character played by somebody else. A place that names no title may use all versions.
- **142 places of a real plan:** the same 50 covered, none lost. The clip used in the end was among the 3 offered 45 times of 110 (44
  before), the very seconds 27 times (25 before). So: slightly better matches, as expected.
- **Time for those places:** 12 seconds instead of 20. In a library made 10 times bigger for the test (words alone): 17 instead of 47.
- About 300 labels were looked at by eye. Two were wrong, and the rules behind both were mended.
- EditKaro's full tests pass (1,375, 40 of them new).
- **Not perfect:** half of the library stays "not sorted yet", because a clip's title often names no film. A label says which film a clip is
  about: an interview or a fan dub is under the film too. Anime and games were tested with made-up clips only: the library has none yet.
- To check: [ ] the tree of the real library; [ ] the next edit with B-roll.
