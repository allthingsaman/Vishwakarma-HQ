# Spec EK-024: Newer footage, and a clearer copy as soon as there is one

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

Build it after EK-023: the check goes by title and franchise.

## What we know
### Research
- **TMDB lists a film's videos** (`/movie/{id}/videos`, `/tv/{id}/videos`): the YouTube id, the type, an "official" mark, the size and
  `published_at`. In a trial a new film had 152, the newest one day old; three questions took 2 seconds. Volunteers keep it, so
  "official" is checked against EditKaro's own list. The free key is for non-commercial use, with credit.
- **YouTube's channel feed** (`https://www.youtube.com/feeds/videos.xml?channel_id=...`): the newest videos with dates, no key, 0.2 s.
  Two of two tries with a channel id worked; the form with a user name gave an error 503. So: channel ids, one more try,
  and never a stop when it fails.
- `yt-dlp --flat-playlist` lists a channel's newest 15 in 2.3 s, but without dates: the second way.
- Games are not in TMDB: the channel feed only.

### The code today
- `libraryfirst.cover()` (968): a covered place gets no internet search. `write_cover()` (1065).
- `lowquality.py` (EK-018): a low clip never covers a place, a better copy is searched first, `better_found()` (161) links the two.
  It stops at the first clip that is not low; nothing remembers "not official yet".
- `sources.discovered` and `queries.date` exist; nothing says when a title was last checked.
- `data/official_channels.txt` has names, no ids. yt-dlp's answer for a downloaded video has `channel_id`.
- The owner's links from social sites are stored without a title and without who is in them.

### The evidence
Local only: `library.db`: two of his links marked "filmed in a cinema" (by him, 24 Dec 2026), no title, no person, no moment.

## The plan
1. A table `checks` (title, last check, the newest date seen, what was found, when to look again). When: released less than 18 months
   ago or not out yet: 7 days; else 30 (settings `"fresh_days_new": 7`, `"fresh_days_old": 30`).
2. `fresh.py`: for the titles of this plan that are due: TMDB's videos, then the feeds of the official channels of that franchise.
   Keep what is newer than the last check, official by our own list, and not in the library.
3. A new video is fetched (at EK-017's steady pace) only when its title fits a place of this plan or names its character, at most 2
   for a title. It is mapped as every source is, and goes to the judge **beside** the library's moments; the place stays covered.
4. The rest is one line for him: "3 newer official videos of <title>, not needed here".
5. "Fresh footage" in his request: every title of the plan now, whatever its date.
6. **Climbing:** every source gets a step: 0 filmed in a cinema or off a screen, 1 low, 2 clear but not official, 3 official. A character
   whose best clip is under 3 is searched in every video that names them, one step up each time it finds something. At step 2 the
   place counts as covered; a short official-only search runs beside it. A still picture may stand in for a step 0 clip.
7. His links: the name he gave them for (`references` "for", the place in the storyboard) is kept as who is in it; the two old ones
   from that project's plan.
8. `library --fresh <title>`; `library --low` shows the step.

## Tests
- `tests/test_fresh.py`: due and not due; a new official video offered beside the old one; a video that says "official" on a channel not
  on our list is left out; a feed that fails; at most 2; "fresh footage".
- `tests/test_lowquality.py`: from step 0 to 1 to 3 over three made-up videos; the old clip stays; his link gets its name.
- On a copy of the last project: how many titles are due, how long the check takes, what it would fetch (a dry run first).

## Docs to update
`docs/usage.md` (library), `docs/user-guide.md` ("fresh footage"), `BE-SMART-USER.md`, `docs/assets-and-copyright.md`, the broll and
full-edit skills, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
The check is code: seconds, no Claude usage. Only a new video costs a download and the judge's look. Risks: a trailer that shows the same
scene again (the judge sees both, and may keep the old one); YouTube refusing (EK-017's rules hold).

## Changes while building
