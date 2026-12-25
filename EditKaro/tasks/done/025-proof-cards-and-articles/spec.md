# Spec EK-025: Proof on screen: articles, documents and links as moving B-roll

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- **The page:** EditKaro's graphics engine already brings `puppeteer-core` and a headless Chrome (`~/.cache/editkaro/graphics`), so a page
  can be opened, its text searched and the place of a sentence measured with nothing new to install.
- Guides on page captures warn of the same things: pictures that load only on scrolling (scroll once to the end first), and headers and
  cookie boxes that stay on top (they cover the text in a long capture).
- **PDF:** `pypdfium2` 5.16.0 (BSD-3 / Apache-2.0) draws a page and finds text with its place. A scanned PDF has no text: the text
  reader EditKaro has (`screentext.py`) finds the line.
- **Paywalls:** many news pages say so in their own data (`isAccessibleForFree: false`); others answer 401, 402 or 403.
- **Not looked up yet:** how much of an article may be shown. Step 0 reads about quoting in India and the USA. Until then: one or two
  sentences readable, the source always on screen, and EditKaro warns, never blocks.

### The code today
- `storyboard.py` 868-882: a beat is a picture, its lines and one `textarea`. `boardserver.clean_answers()` (59) accepts only
  `approve`, `general` and `replies` with `n` and `reply`; `Board.save()` (103) writes `storyboard/first-replies.json`.
- The reader's marks (`.claude/agents/editkaro-video-reader.md`, "lines") have no mark for a fact.
- `graphics.py`: 12 kinds, each a web page played picture by picture (`render()`, 277); its pages load nothing from the internet, which
  must stay so. Kinds `quote`, `stat` and `mark` are near to this. See-through pictures on V6; a full page needs none of that.
- project.json `"references"` ({"for", "url"}) feeds the search with his links.

### The evidence
His words of 25 Dec 2026. No video of this kind has been edited yet.

## The plan
**Phase 1: facts and boxes**
1. The reader's new mark `fact`: a claim someone could check (a number, a date, a record, a law, "they said ..."), with the claim in one
   line and what would prove it. An opinion ("the best film of the year") is none. At most about one a minute, the strongest first.
2. The storyboard before B-roll: a proof card (a colour of its own, beside the purple ones) for each fact: the claim, what will be
   shown, and the box. The final storyboard shows the finished picture there.
3. The box on every beat: an `<input>` beside the `textarea`. `clean_answers()` takes `"source"`: a web address (http or https), or
   the path of a file that exists and is a PDF, picture or video. The page only passes the words on; no file is read before
   he has sent his answers. On an ordinary beat the link becomes a `reference` for that place.
4. In chat he can say the same: "Beat 7: <link>".

**Phase 2: the moving page**
5. `capture.py`, `python run.py capture`: an empty browser profile (no logins, none of his cookies); scroll once; hide what floats over
   the text (never a paywall); one tall picture at twice the size; the title, site name and date from the page's own data; the
   place of the quoted words, found as exact text (spaces and quote marks evened out). Kept in the project with the day it was
   captured, and in the library as a source.
6. Blocked, a paywall, or the words not found: said in one line, nothing made up. A card with the source's name is offered instead.
7. PDF and pictures: `pypdfium2` in `requirements.txt` (his yes to the task covers it).
8. A new graphic kind `article` (`assets/graphics/article.html`): the page arrives, scrolls to the line, zooms, a marker sweeps over the
   words, a strip with site and date stays. As long as the line that says it. Full screen on V2, as an ordinary clip. The saved
   picture is what the page shows, so nothing is loaded from the internet.
9. An empty box: one helper searches once for all open facts: the official source first (government, the company, the study), then
   known newspapers; two sources for a number. Link, sentence and date go on the final storyboard.
10. His number against the source's: both on the card. His words are never changed.
11. The critic gets a fact from code: the highlighted words, and the words he says there.

## Tests
- `tests/test_first_storyboard.py`, `tests/test_storyboard.py`: cards for facts, none for opinions; the box's address or path checked; a
  path that doesn't exist; `javascript:` and `file:` addresses refused.
- `tests/test_capture.py`: a small page served by the test itself: the line's place, a floating box hidden, words that aren't there, a
  page that says it is paid, a 403; a PDF made by the test.
- By eye: a real article, a government PDF and a phone picture of a form, each as a finished clip.

## Docs to update
`README.md` (a section and a GIF), `docs/usage.md`, `docs/user-guide.md`, `BE-SMART-USER.md`, `docs/assets-and-copyright.md`, the playbook
(when proof helps), the full-edit, broll, storyboard and polish skills, the reader's, planner's and critic's helper files,
`requirements.txt`, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
With a link: hardly any Claude usage. Without: one search for all open facts. Drawing: about a minute for 4 seconds in 4K (a note in
`graphics.py`); in 1080p less. Risks: a page that changes later (the day of the capture is on it); a site that refuses a
headless browser (then he saves the page as a PDF and pastes its path); too many facts marked (the limit).

## Changes while building

### Step 0 (25 Dec 2026)
- `pypdfium2` 5.16.0 is still the current version (21 Dec 2026, no other packages needed, 4.3 MB).
- **How much of an article may be shown:** neither country has a number. India (section 52, fair dealing for criticism, review and
  reporting current events): "no fixed numerical limits exist", and naming the source shows good faith (a law firm's article, June
  2025). USA (copyright.gov, fair use): four questions, no fixed number of words. So: one or two sentences to read, the source always
  on screen, and a warning for more; never a block.
- `screentext.py` is not a text reader (it is about the language of the words on screen); the reader is `vision.ocr_engine`.
- `isAccessibleForFree` is Google's own documented way for a site to say "this is paid".

### Phase 1
- **A proof card is a place of plan.json** (type `proof`, ids `PR1`, `PR2`), not a thing of its own beside it: the sketch, the
  storyboard, `--place` and the change table then work with it as with every picture. Code writes them again at every
  `broll --check`, so the planners can't lose or change them. What belongs to a fact (its link, who gave it) is in
  `proof/proof.json`.
- **A new command:** `python run.py proof <project>` lists the facts; `--link "Beat 7" "..."` does in the chat what the box does.
- **The box is checked at "Send"**: a wrong address or path is said at that beat, the page stays open and nothing typed is lost.
- **A PDF at an ordinary beat** is shown as a moving page there too. A picture or a video goes to `mine/` by itself.
- **"No proof cards"** works for one video as well (project.json `"proof_cards": false`), like the other "no ..." wishes.
- Tests: the whole suite, 1,348, with 13 new ones in `tests/test_proof.py`.

### Phase 2
- **Drawn by EditKaro's own code (OpenCV), not as a new graphic kind `article`.** The graphics engine draws a web page picture by picture,
  about a minute for 4 seconds in 4K. Moving over a finished picture takes 4 to 5 seconds in 1080p and about 25 in 4K at 60 pictures.
- **One picture per screen instead of one tall picture.** Pages change while they scroll (bars that stay on top, pictures that load late),
  and a very tall picture breaks. The words are measured again at every screen, and code compares the marked place with the
  browser's own highlight before anything is shown.
- **The browser says honestly what it is.** Several news sites and an encyclopedia refuse it (401 or 403). It does not pretend to be
  somebody else: the owner is told, and a PDF saved by him works.
- **His face stays where no page can be shown,** instead of a card with the source's name (point 6). The plain card is there when he asks
  (`proof <project> --card PR4`).
- **A cookie question that covers the page counts as a wall:** nobody presses a button for him.
- **A number found by the helper needs an official page, or two pages that agree** (point 9). The second page is opened by code too.
- **Numbers are compared with their unit:** lakh and crore, million, money, percent, kilometres and miles. Within 1 % is the same; "more
  than" allows up to 15 % above.
- **A page clip lasts 4.5 to 9 seconds** (longer for a longer quote), also when the line is shorter: less can't be read.
- **Nothing goes over a page clip:** no zoom, pop-up, graphic or caption.
- **The library remembers the page** (its address, the line, the day) for the next video's search; it is never offered as B-roll.
- A scanned PDF without text: the words are read from the picture, as planned; pictures and phone photos the same way.
- Tests: the whole suite, 1,375, with 27 new ones in phase 2 (`tests/test_capture.py`, `tests/test_proofpages.py`).
