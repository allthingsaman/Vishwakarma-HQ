# EK-018: The library gives its best: better quality first, and the right person

- **Status:** done
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 23 Dec 2026, in the session after his full edit of a film review
- **Approved:** 23 Dec 2026: "I am approving this, your task and all"
- **Spec:** [spec.md](spec.md)

## What you want
In your words: "I have given you some clips which is directly from cinema hall, and that's why their quality is very
less. So you saved that content also in your b-roll library. So next time when you edit the video, just don't use those
less quality b-roll because you found that in your library ... your first priority should be find the same b-roll with
better quality on YouTube and other internet ... Maybe the movie clips were uploaded by official channel ... And if not,
then you could use that from b-roll library."

- A library clip of low quality (filmed in a cinema, small, soft, with a watermark) never "covers" a place: the
  internet is searched first for the same moment in better quality, official uploads first.
- Only when nothing better is found does the low-quality clip go to the judge, marked as such.
- The library offers a clip only when it really shows that person or film.

## Why
The library-first step lets a library moment replace the internet search. In the last edit it held your cinema-hall
clips, and it also covered 8 of 10 places with the wrong person, because one shared first or last name was enough. The
exact scenes for four other places were in the library under their titles and were missed.

## Done when
- `python run.py library --low` lists the sources marked low quality, with why.
- `python run.py broll <project> --research --dry` on a made-up plan: a place whose only library moment is low quality
  says "better quality searched first"; a place whose library moment names another person says "not covered".
- After a better clip is found, the library says which low-quality source it replaced.
- EditKaro's own tests pass (`python run.py test --full`), with a new test for what changed.

## The way back
`"library_low_last": false` (as before). The name rule has no switch: it is a fix.

## Not in this task
Deleting low-quality files (they stay: only their rank changes). Search speed (EK-017).

## Result
- **Built 24 Dec 2026** on `develop` (EditKaro commits dd8b2f2, c74fd25 and the docs after them). All five points of the
  spec are in. EditKaro's full tests pass, with a new test file, `tests/test_lowquality.py`.
- **"Done when", checked:**
  - `library --low` lists the low-quality sources with why. On the real library: 60 videos (watermarks most of all).
  - The dry run on made-up plans says "better quality searched first" and "not covered: ... is another person".
  - After a better clip is chosen, `--place` and `library --low` say which low-quality source it replaced.
- **On a copy of the library as it was before the last edit:** the old rules covered 10 of 142 places, 8 of them wrong. The
  new ones cover 2, both right.
- **The library's own titles:** 19 clips of that edit came from videos the library already had and had never looked
  through. Their titles now bring 16 of them to the judge.
- **The cinema-hall clips:** they had never entered the library (they were fetched by hand, for that edit only). Their two
  links are marked all the same, so they count as low the day they come in. One more video of that edit is marked,
  because its judge wrote that it looks filmed off a screen. A copy of the library was kept first.
- Different from the spec: spec.md, "Changes while building".
- Open: [ ] the owner's next edit with B-roll (`docs/test.md` in EditKaro, "EK-018"): only the choice of clips was checked on
  real files, not a real search.
