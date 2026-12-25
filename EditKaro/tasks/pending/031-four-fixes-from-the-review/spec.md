# Spec EK-031: Four fixes from the owner's review of EK-022 to EK-028

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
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
