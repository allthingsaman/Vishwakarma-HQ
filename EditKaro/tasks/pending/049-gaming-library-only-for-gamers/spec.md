# Spec EK-049: The gaming library comes with your first gaming video, not before

- **Written:** 28 Dec 2026
- **Research last checked:** 28 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for free collections of memes, sounds and music that may be passed on or have an official way to fetch them (an API, a licence that says so).
2. Check that the facts below still hold.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### The code today (checked 28 Dec 2026)
- `install.py` fetches only the 33 starter sounds (`editkaro/sounds.py`, `STARTER`, one address pattern in the code).
- `editkaro/fun.py`, `shelf()`: the user's folder (`"fun_folder"`), the library's tables `fun_things`, the sounds folder. A fresh copy: the tables are empty.
- `editkaro/funfetch.py`, `sources()`: `~/.cache/editkaro/fun/sources.json`, private, on the owner's computer only. `funfresh.due()` is false without it, so the weekly look never runs for anybody else.
- `fun.py:1174` and `fun.py:1232` tell the user to run `fun --fill`; `main()` has no such option.
- Fetching, looking (Gemini with the user's free keys, else sheets for Claude), taking and undoing exist: `funfetch.get()`, `look()`, `sheets()`, `take()`.
- How the owner's library was filled (looked up on 29 December 2026): by one-time scripts on 27 December, in `night-work/fun-fill` of EditKaro's folder on his Windows PC, and by hand. Nothing of
  that is in EditKaro, so a new user gets nothing. The scripts read two fixed websites: good for finding out which things people know, no way for GitHub.
- A checked copy of the library is on his laptop too, with `things.json` (every row, 487 of them with how well known they are): the source for step 1.
- The owner's library: 740 MB in all; 312 things used in his videos: 138 full-screen memes, 95 sounds, 59 pieces of music, 12 stickers, 8 clips, 537 MB together (the music is the heaviest: 306 MB for 59 pieces, not compressed enough).

## The plan
A commit after every step.

1. `data/fun_starter.json`: about 90 memes, 40 sounds, 20 pieces of music, chosen from what the eight finished videos used, every kind of moment covered at least twice. For each: kind, feeling, moments, the words said in it, search
   words, about how long. No file, no address, no channel's or site's name. Music only when its licence allows it, with the licence's name and the credit line.
2. `funstart.py`: finds each thing with the searches EditKaro has (video search through yt-dlp, the GIF services with the user's own keys, the free sound collection already in `sounds.py`), slowly as in `downloads.py`; checks it: the words are
   really said in it (the speech model), the length fits, no mark of another site; an unclear one goes on a sheet that Claude looks at once. Not found is no error.
   - **What is popular that day** (his wish, 29 December 2026): a helper with web search writes at most 25 names with the words said in them: only what it saw in two independent places, not older than 60
     days. They go through the same finding and the same checks as the list. It runs beside the fetching of the famous ones and holds nothing up. No web search: only the famous ones come, and the
     weekly look brings the rest later. When EK-045 is built, its trend scout does this part.
   - Everything goes into the B-roll library (`fun_things` in `library.db`, the files in `fun/`), like the owner's.
3. **When:** the first project of the kind `gaming` (a webcam game, a stream), beside its first steps like `funfresh.beside()`. One line with the size before it starts. What is not there yet when the jokes are planned is simply not offered. Never at the installation,
   never for another kind. `python run.py fun --fill` does the same by hand (the option the messages already name).
4. Music as small files (the owner's originals stay as they are); the set at most 300 MB, measured.
5. `funfresh.due()` also works without `sources.json`: then the weekly look asks the same helper and the same searches for new things (and EK-045's list, once built).
   ClipKaro's decorated clips (CK-010) read this library. Somebody who has only ClipKaro needs the same first filling: keep `funstart.py` free of the rest of EditKaro, so ClipKaro can carry a copy.
6. `python run.py library --memes --remove`: shows the size, asks, takes away the files of the gaming part, keeps the rows (as `library --clean`), and the next gaming video fetches again. Never the user's own folder.
7. A look at the other kinds: what `install.py` and the first run fetch that only one kind needs (the moving graphics' packages, the maps, the outline model), with sizes. What can wait for its first use waits; what can't is written in `docs/requirements.md`.
8. The README's honest sentence about the empty library goes.

## Tests
- `tests/test_funstart.py`, with made-up things and a made-up search: a film review fetches nothing; the first gaming project does, once; `false` never; a thing whose words don't match is not taken; removing and coming back; the user's folder is never touched; an existing library is
  never changed.
- `tests/test_docs.py` or its like: a command named in a message exists.
- On a real one: another cache folder (`EDITKARO_CACHE` or its like), a short gaming piece, and count what was found and right.

## Docs to update
`docs/usage.md`, `docs/library.md`, `docs/requirements.md`, README, BE-SMART-USER.md, CLAUDE.md, CHANGELOG.md, the polish skill.

## Cost and risk
- Searching by name finds a wrong clip now and then: that is why the words are checked. The aim is 100 of 150, not all.
- A film clip or a song can bring a claim, as in EK-041; the list leaves out the two owners known to be strict.
- One window, and about half an hour of fetching for the test.

## Changes while building
