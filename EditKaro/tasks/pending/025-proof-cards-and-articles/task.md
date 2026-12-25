# EK-025: Proof on screen: articles, documents and links as moving B-roll

- **Status:** building: phase 1 done (25 Dec 2026), phase 2 open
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
