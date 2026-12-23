# EK-017: A B-roll search that is faster and keeps going when YouTube refuses

- **Status:** approved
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
