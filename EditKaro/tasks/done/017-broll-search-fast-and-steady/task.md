# EK-017: A B-roll search that is faster and keeps going when YouTube refuses

- **Status:** done (24 Dec 2026, both phases; two checks wait for the owner's next video)
- **Project:** EditKaro
- **Kind:** feature (speed)
- **Size:** big (two phases, one window each)
- **Asked:** 23 Dec 2026, in the session after his full edit of a film review
- **Approved:** 23 Dec 2026: "I am approving this, your task and all"
- **Spec:** [spec.md](spec.md)

## What you want
In your words: "we need to find some alternate. Because if this keep happening, then it takes a lot of time in this
step", and: "when YouTube start refusing, you can that show me some warning disclaimer ... so I can give you the new
set of cookies".

- The search downloads at a steady pace, so YouTube refuses less.
- When it refuses anyway: one clear warning with the steps for a new login file, and the search goes on with
  everything else (other places, other sites, GIFs, the library) and comes back to the refused videos at the end.
- Fewer downloads: a place with a clear match stops looking; a known scene is fetched by its link.
- An honest time estimate at the start, corrected while it runs.

## Why
The last search took 4 h 15 min for 131 places: 391 videos, 39 s a video with the refusals, 25 s without. YouTube
ended the login after about 110 downloads; every later try failed again and good links were marked "gone". The first
estimate was far too low because it counted only the pictures. 23 places picked by hand from scene links took 15 min;
the search needs about 1.7 min a place plus a judge.

## Done when
- A search of 30 made-up places with the network faked: no burst above the pace, a refusal moves that video to the end
  and prints one warning, no link is marked gone because of a refusal.
- `python run.py broll <project> --steps` prints the estimate; after a real search the Result says how far off it was.
- A real search of about 100 places takes under 2 hours on the same laptop.
- EditKaro's own tests pass (`python run.py test --full`), with a new test for what changed.

## The way back
`"download_pace_s": 0` (bursts as before), `"stop_at_clear_match": false`, `"scene_links": false`.

## Not in this task
The models' speed (EK-016). Better quality before the library (EK-018). Paid download services.

## Result
- **Phase 1, steady and honest (24 Dec 2026, EditKaro commits 078ab3a, 67e2c3c, 931d1d4 and the one after them, on `develop`):**
  - **The pace:** one YouTube video starts every 6 seconds, whatever the number of downloads side by side.
  - **The line:** a refused video goes to the end; only YouTube rests (1, 2, then 5 minutes). Other places, other sites, GIFs and
    the library go on. The line is tried again at the end of the search, when a new login file comes, and by the next search.
  - **The login file:** looked at before the search, given to the download tool as a copy, sent only for a video that asks for it.
    One warning with the steps when it is dead. `python run.py login "<file>"` puts a new one in its place.
  - **A refusal is never an answer:** the video is not marked gone and not skipped by the next search.
  - **The time:** said by `broll <project> --steps` and at the start, corrected every 10 places, and at the end how far off it was.
  - Checked with 30 made-up places and a pretend YouTube that starts refusing: no two videos closer than the pace, one
    warning, every refused video tried again at the end, none marked gone.
  - Checked with a real search: 12 places on the internet, 154 videos in 65 minutes, no login: never two within
    6 seconds, no refusal, no warning needed. (The search of 22 Dec was refused from its 5th place on.)
  - How far off the estimate was: it said 20 minutes. A video took 24.6 seconds, 25.1 were expected. The total was off only
    because this check ran with an empty copy of the library and fetched 122 videos again that the real one has; 32 were
    really new, 36 expected.
  - Different from the spec: spec.md, "Changes while building". EditKaro's full tests pass (1211 tests).
  - Open: [ ] a real search of about 100 places in under 2 hours (the owner's next video; phase 2 makes it shorter still).
  - Open: [ ] a new login file from the owner: YouTube ended the login in the old one.
- **Phase 2, fewer downloads (24 Dec 2026, EditKaro commits 7e2e566 and 068e7c8, on `develop`):**
  - **A place stops at its first clear match:** its videos come one at a time, the best title first.
  - **A scene known by its title** is fetched alone; the judge gets every shot of it when no moment is clear by itself.
  - **The next videos are fetched while the graphics card looks at this one.**
  - **`broll --place --draft`:** the search's small copies stand in, so polish and the critic start at once; `--sharp` puts the
    sharp clips in their places. `export`, `render` and `resolve` refuse while one small copy is left.
  - Checked by playing the new rules over the last edit's real search (131 places): about 283 videos instead of 413. Of the
    13 clips the judge chose from a place's own videos, 9 are still fetched; most of the other 4 are there from another upload.
  - Different from the spec: spec.md, "Changes while building". EditKaro's full tests pass (1231, and 1234 in one run).
  - Not checked for real: a search of 20 places was started and YouTube refused its very first video (it wants a login now).
    So the time saved by the downloads beside the pictures is not measured, and the box above stays open.
