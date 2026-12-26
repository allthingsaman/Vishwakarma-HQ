# EK-025: Proof on screen: articles, documents and links as moving B-roll

- **Status:** done (25 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (two phases, one window each)
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- When you state a fact ("some movies cross this much in that days"), EditKaro **notices it by itself**.
- The first storyboard shows a **proof card** for it, with a box: "paste the link, or the path of a file on this computer" (an
  article, a government page, a PDF, a form, a picture).
- Every other beat of the storyboard gets the same box, for a clip or picture you found.
- From the link EditKaro makes **moving B-roll**: the real page scrolls, zooms in, the quoted line is highlighted, and the source and
  date are on screen. The same for a page of a PDF.
- No link pasted: it searches once by itself, official sources first.
- Only what the real page says is shown. Blocked, or behind a paywall: you are told.

## Why
Factual and documentary videos need the source on screen: articles, government pages, forms. Today EditKaro can show a quote or a
number as a graphic, but not the page that proves it, and a link can only be typed among your other words.

## Done when
- A made-up review with two facts: the first storyboard has two proof cards with a box, and a pasted link comes back with your
  answers.
- `python run.py capture "<link>" --quote "<words>"` makes a moving clip of the page with that line highlighted, the source and the date.
  With words that are not on the page it highlights nothing and says so.
- The same for a PDF on this computer.
- A number that differs between you and the source is shown to you before anything is made.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Settings `"proof_cards": false` (no cards, no search for sources). The boxes can stay empty.

## Not in this task
Going around a paywall or a login. Judging who is right: you see both numbers and decide.

## Result
**Phase 1, facts and boxes (25 Dec 2026, EditKaro commit 2534223, on the branch `ek-025`):**
- A made-up review with facts gets a green proof card for each on the storyboard before B-roll, about one a minute, never for an opinion.
- Every beat has a box for a link or a file. A wrong one is said at that beat, and nothing typed is lost.
- EditKaro's full tests passed (1,348, 13 of them new).

**Phase 2, the moving page (25 Dec 2026, EditKaro commits c1394a6, 4a5508e, acc6087 and 5b99abe, on the branch `ek-025`):**
- `python run.py capture "<link or file>" --quote "<words>"` makes the clip: the page glides to the line, the words are marked, the site and
  the date stay on screen. A web page, a PDF, a picture; wide and vertical.
- Words that are not on the page: nothing is marked, and the nearest sentences are shown.
- **The made-up review with four facts, from the storyboard to the clips:** two real pages placed; one number that differed (3.5 lakh km
  against the page's 384,400 kilometers), told before anything was made; one site that refused, told, nothing shown. Four pages: 27 seconds.
  The part of the search helper was played by the building session, with a real web search.
- Making a 6.6 second clip took 4.0 to 4.9 seconds in 1080p, on the graphics card (5.2 to 5.6 without it).
- EditKaro's full tests pass (1,375, 27 of them new in this phase; 429 s).
- **Not perfect:** many news sites refuse EditKaro (save the page as a PDF); the glide over a long page is a blur; in a vertical video the text
  beside the marked words can run out of the picture.
- To check: [ ] the samples in `D:/EditKaro/review-25-dec/4-proof-cards/`; [ ] green cards at the right facts in a real video; [ ] a pasted link and
  a PDF's path; [ ] the page clips in DaVinci Resolve.

**After the owner's review (25 Dec 2026):** beside the link's box he did not see the feedback box any more. Both have their name now ("Your feedback", and the one for a
link or a file), and "No proof here" is one click on a proof card (EditKaro commit 9e57a48). Suggested to him, waiting for his yes: when a page is blocked, try the next good
source by itself, then open the page in his own browser and take the PDF he saves; in a vertical video, lay the page out narrower so the text beside the marked words
is not cut off.
