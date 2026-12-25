# Spec EK-031: Four fixes from the owner's review of EK-022 to EK-028

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026 (again on the day it was built)
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- Big news sites now block web archives too ([Nieman Lab, January
  2026](https://www.niemanlab.org/2026/01/news-publishers-limit-internet-archive-access-due-to-ai-scraping-concerns/)), so an archive is no way out, and it would
  go around the wall. Another open page that says the same is.
- The hand finder EditKaro has gives 21 points a hand, point 0 is the wrist. The forearm goes on from the middle finger's base through the wrist.

### The code today
- `proofpages.py`: `capture_one()` (259) takes one page for a fact, `told()` (323) says why it failed; the fact-finder helper returns one page and, for a number, a
  second. Nothing remembers what was tried.
- `capture.py`: `web()` (199) opens the page as wide as a computer's screen, also for a vertical video; `scales()` (193) enlarges it.
- `bgblur.py` and `matanyone.py`: the outline model leaves out a black watch strap, so it is blurred with the room. `gestures.hand()` finds the hand.
- `librarytree.py`: code puts a clip on a shelf only when its title names a film for sure. "Obi-Wan vs Darth Vader, episode 6" names none, so it waits as "not sorted
  yet". It is still looked at for every place.

## The plan
One commit per piece.
1. **Pages:** the fact-finder gives up to 3 more pages a fact (`"more"`), best first. `capture_one` goes through them until one opens and has the sentence.
   `proof/tried.json` keeps every failed page: address, why, when. When none is left: the message, the final storyboard and todo.md list them ("I tried these 3: ... asks
   for a login"). A pasted link from the list is told at once, on the page and in the chat, and tried again only when he says so. His saved PDF of the same page is welcome.
2. **Narrow:** for a video taller than wide, the page is opened about 430 wide with a phone's layout, sharp enough for 1080; the marked line in the clear area of the
   apps' buttons. A PDF is cropped to the column with the sentence.
3. **Wrist:** where a hand is found, a soft oval from the wrist down the forearm (about 0.9 palm wide, 0.8 palm long) joins the outline, but only the part that differs
   from the empty room there. It must hold over neighbouring pictures, or it flickers. Trial on his review video: before and after at 6 moments with the watch, looked at
   large. A ring of sharp room: left out.
4. **Library:** `library --sort-titles` writes the titles, channels and what is known of the moments in packets of about 150 (8 packets);
   a helper answers type, franchise, title, who, what kind (official, fan edit, scene pack, fan dub, reaction, photo, GIF) and "sure" or "not sure". Code checks each
   title against TMDB and Wikidata, puts only sure ones on shelves (`--put`'s way), backup first. Fan dubs and reactions: the last choice, like cinema copies. After each video its
   new unsorted clips go through the same reading, once each.

## Tests
- `tests/test_proof.py`: first page blocked, second used; all blocked, all listed; a tried link pasted; a PDF accepted.
- `tests/test_capture.py`: a page in a vertical video, the marked line's height, a wide table.
- `tests/test_outline.py`: a hand with a strap, a hand at the edge, no hand; the room never joins.
- `tests/test_librarytree.py`: sure and unsure answers, a title nobody knows, undo, a second run changes nothing.

## Docs to update
`docs/usage.md`, `docs/user-guide.md`, `docs/library.md`, `BE-SMART-USER.md`, the fact-finder helper, the full-edit, broll and storyboard skills, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
Claude: 8 small readings for the library, once. Risk: a wrong shelf hides a clip from its place; so "not sure" stays unsorted, and unsorted clips are still looked at.

## Changes while building
**Step 0, 25 Dec 2026:** the facts above still hold. No way was found to show a blocked page that does not go around its wall. For a watch, other projects also take
the forearm only where the picture itself shows something, and leave it out where that is weak.

**1. Pages**
- A page that was blocked counts as tried for every fact; a page that opened without the sentence only for the same fact.
- `proof --make` never opens a page again that said no, unless asked (`--fresh`, `--again`).
- His saved PDF of a page needs no sentence from him: the one the search found is marked.

**2. Narrow**
- The page goes narrower than 430 (down to 300) until its marked words are as large as the captions. The phone's page hides the words? Then the computer's page.
- A PDF isn't cropped: the camera shows its column, and a note says when the words stay small.
- Found on the way: a word far right in a wide table was cut off, in wide videos too. It is in the picture now.
- Proof clips made before stay as they are.

**3. Wrist** (26 Dec 2026)
- The proof comes first, the hand second. Something beside the outline that is not in the learned empty room is looked for in every picture (5 to 10 ms); only then the
  hand finder is asked whether it is at a wrist. Not found again in the next picture: it is followed for up to 0.4 seconds, so nothing flickers.
- A circle around the wrist, not a narrow oval: the hand finder's direction of the forearm is off by up to 40 degrees when the hand is bent.
- Four things seen in the trial had to be ruled out, or they would have come in sharp: the arm's shadow, a thin line of wall along the arm, a hanging thing that had moved
  a little, and black before something as black (nobody can tell them apart, so the model's outline stays).
- **In his review video there was nothing to repair:** the better model has the watch whole in all 20 pieces looked at (one picture excepted, 1/30 of a second, left as
  it is: a looser rule let the room in). The fault was found in an older recording, in front of a black bag, and is repaired there.
- A copy blurred before this step stays valid, so no long job starts by itself.

**4. Library**
- 6 packets, not 8: 897 of the 1,089 clips had words to read. 156 are pictures from TMDB, which carry the film's number: they are sorted by that number, because
  their words can be wrong (three posters belonged to another film of a like name).
- What a helper read has its own mark, so it can be taken off alone, and what he put by hand always wins.
- A clip that got only a franchise (no film) never hides from a place; only a clip of another film does.
- "Of no film" is an answer too (a song, an interview, a photo of an actor), so such a clip is not read again.
- The helper names the kind only for fan edits, scene packs, fan dubs and reactions; code knows a GIF, a photo and an official channel by itself. An official Hindi version is no
  fan dub.
- TMDB or Wikidata doesn't answer: the clip waits, the answer is kept, and the next run asks again.
- After a video, `final` reminds when 30 or more new clips wait. Never during an edit.
- A title brought in this way never moves other clips by a short name.
