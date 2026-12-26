# EK-024: Newer footage, and a clearer copy as soon as there is one

- **Status:** done (25 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 25 Dec 2026, in the session that planned EK-022 to EK-029
- **Approved:** 25 Dec 2026: "yes, I approve all eight tasks as written"
- **Spec:** [spec.md](spec.md)

## What you want
- When the library already has a good clip, EditKaro still notices **newer official footage** of that film or character. The new
  one and the old one go to the judge together. The old one is never deleted.
- How often it looks: **every 7 days** for new and upcoming titles, **every 30 days** for old ones. Only for titles in the video
  you are making. "Fresh footage" makes it look now.
- A clip that looks bad (filmed in a cinema hall) is **never waited for**: "we try to replace as soon as possible". Each video that
  names that character searches again: first anything clearer, then clearer still, "until we get the clearest thing uploaded
  by official sources".

## Why
A place the library covers skips the internet search, so newer footage is never seen. And for one character of your last video
the only clips were filmed in a cinema. They are marked as low quality, but the library never noted who is in them, so it
can't connect them to that character next time.

## Done when
- A made-up title whose official channel has a new video: the next plan with that title offers it beside the library's clip
  (a test).
- `python run.py library --fresh <title>` says when a title was last checked and what is new.
- Your own links are kept with the name you gave them for. A character whose best clip is below "official" is searched again in
  every video that names them, and `python run.py library --low` says how far each one got.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
Settings `"library_fresh": false` (no check for newer footage) and `"library_climb": false` (a low clip searched as EK-018 does).

## Not in this task
Checking in the background while no video is being made. Taking clips from cinema recordings by itself.

## Result
**25 Dec 2026 (EditKaro branch `ek-024`, commits 3acf6c1 to aed8eb1, for 2.3.0):**
- **New official videos are found by themselves** at the B-roll search: a new title is checked every 7 days, an older one every 30. What fits
  a place goes to the judge beside the library's clip, marked "NEW, out 17 Dec 2026". "Fresh footage" checks everything now.
  `library --fresh "<title>"` says when a title was checked and what is new.
- **A character without an official clip is searched again in every video** that names it. `library --low` says how far each one got.
- **The very same shot in an official video comes first:** `library --clearer` compares the pictures. The old clip stays, and `--undo` or
  `--not-same` brings it back.
- **His links keep the name he gave them for.** `library --who` names an old one.
- **On copies of the real library and the last plan:** 37 titles, 32 could be asked, 10 to 15 seconds. 203 moments of 16 unofficial videos
  are in an official video too; the weakest match of each pair was looked at by eye, all the same shot.
- **A small real trial** (3 small downloads): for one character with only other channels' copies the studio's own video was found, and it
  stood on the judge's sheet beside the library's three.
- EditKaro's full tests pass (1455, 42 of them new).
- **Not perfect:** many new "official videos" of a big film are adverts, so often nothing fits. 5 of 37 titles have no channel EditKaro
  knows. "The same shot" needs three pictures, so very short moments are never matched. No judge has looked at a real sheet yet.
- To check: [ ] the two commands on the real library; [ ] the next edit with B-roll.
