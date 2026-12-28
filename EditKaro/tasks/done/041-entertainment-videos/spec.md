# Spec EK-041: Stream videos made for entertainment

- **Written:** 27 Dec 2026
- **Research last checked:** 27 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: the catalogue sites, the sound list, the licences, Gemini's free limits, the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (27 Dec 2026)
The names of channels and sites, the full notes and Gemini's lists are on the laptop only: `private/names.md` in this folder (git ignores it) and
`D:\EditKaro\night-work\research-gaming\`.

- **How the channels edit.** Gemini watched 12 videos of four channels by link, with their sound, and listed every added sound, piece of music and meme
  with its time. One video's list was checked against 18 pictures: all 18 matched.
  - Channel-1 and channel-2 (walkthrough series, 16 minutes to 2 hours): a polished opening of 30 to 40 seconds, then nearly plain gameplay; music
    only at the start and the end; no memes.
  - Channel-3 (stream cuts): in a talk video quiet funny music under about 90 %; black screen and all sound off, then a boom; word-by-word captions;
    a black "thanks for watching" with a meme song. In a horror game no music, 12 seconds of loud music for one montage.
  - Channel-4, the model (stream highlights, 8 to 13 minutes): added music in 1 to 12 % of the video. Full-screen meme clips: 18 in 9.5 minutes, 14 in
    8, 11 in 10, 4 in 13. So the number follows the material. Each clip carries a label for who it stands for. Viewers' comments on screen. Black and
    white with rain and a sad tune for fake sadness. Colour tints and a bent picture on his face. An opening "later in video" with an old-film look and
    a bass hit. A black ending card with a meme sound. The editor writes jokes as himself.
- **Sounds.** A big sound-button site has a list for India (read 27 Dec 2026): a one-second distorted shout is first, then the deep boom, then
  Hindi lines from a TV crime show, viral clips and films. Two things on EditKaro's shelf are named as fading by this list and by a 2026 meme review.
  One source only: treat "current" as a hint.
- **Music.** Guides for commentary videos (none by these channels' editors): music 18 to 24 dB under the voice; stop it before a punchline; change it
  with the mood, on a cut. Free with a credit line: a well-known composer's comedy tracks (CC BY 4.0). Free without: YouTube's Audio Library, CC0
  collections. Which tracks Indian editors use: not found, and Gemini could not name one.
- **Packs.** No official pack from any of the channels. Catalogues exist: one with about 1,100 Hindi clips as plain files (its rules forbid bulk
  fetching), two smaller ones. Free emoji sets (one with 3,988 moving ones, credit needed). One GIF service forbids keeping copies: its files are
  never put in the library. A security firm (Oct 2025) found malware behind thousands of "pack" links on YouTube.
- **Copyright.** A claim is not a strike: the owner blocks, takes the ads or only tracks; the piece can be cut, muted or replaced on YouTube. Length
  does not protect. In India one music label (strikes in 2024 and 2025) and one TV comedy's makers (a court order in Aug 2024) are strict.
- **Ads.** Since July 2025 strong words in the first seconds no longer cost the ads by themselves; a high number of them can; in titles and thumbnails
  a third-party guide says they do (not confirmed on YouTube's own page). Check at step 0.
- **A stream's chat.** yt-dlp writes the saved chat of a finished stream (`--write-subs --sub-langs live_chat`), when YouTube still has it. Check.

### The code today
- `editkaro/fun.py`: `PER_MIN` (meme 0.8, sound 1.5 ...), `ALL_PER_MIN = 3.0`, `APART_S = 4.0`, `RUNNING = 4`, `KINDS` (no music, no label, no comment),
  `check()` refuses a plan over the numbers; `shelf.json` and `files/` in `~/.cache/editkaro/fun` (79 files, 115 things with the drawn ones), no
  memory of use; `fetch(link)`, `add(...)`, `find(words)`, `credits()`.
- `editkaro/polish.py`: a music bed by section from the music folder (ducked); nothing that starts and stops with a moment.
- `editkaro/librarytree.py` (`TYPES`: movies, anime, games), `library.db` (assets, searches, findings, history): no memes.
- `editkaro/gemini.py`: `ask(video, prompt, schema)`; the free day allows 7.5 hours of YouTube a key; on 27 Dec the two default models were busy for
  an hour and another model answered: the watcher must try several.
- `stream.py`, `streamscan.py`, the `editkaro-stream-reader` helper: choose scenes; nothing reads the chat.
- `editkaro-viewer`: judges the fun; told the old ceilings.

### The evidence
- `D:\EditKaro\night-work\research-gaming\watch\*.json` (12 videos), `REPORT.md` there.
- `output/stream-*-10-15min/polish/fun-credits.md`: what the five videos used (two clips in both videos of one chapter).

## The plan
One phase per window, a commit after every step.

### Phase 1: learn (nothing changes in edits)
1. `funwatch.py`, a builder's tool from `watch/ask.py`: a link in, Gemini's list out (several models in turn, the day's free hours counted as
   `gemini.py` does). Never his own recordings.
2. 15 to 20 more videos: the model channel's highlights of different games, and four or five channels like it found by search (stream highlights in
   Hindi, 8 to 20 minutes). Two videos checked against pictures, as on 27 Dec.
3. `docs/knowledge/gaming.md`, a new part "Entertainment videos": per kind of moment (fail, death, betrayal, being poor, fake sadness, a win, a chase,
   waiting, flirting, chat is angry, a wrong theory, a time skip ...) what editors put there: the meme by its words, the sound, the music's mood, the
   look, how long, what the label says. No channel's name. The table of EK-040 stays, marked "walkthroughs and calm videos".
4. A shopping list `output/library-fun/wanted.json`: every meme, sound and tune seen at least twice, with the words to search it by.

**Done when:** 20 videos, 300 listed things, the moment table has at least 25 rows with three choices each.

### Phase 2: the place in the library
5. `library.db`: tables `fun_things` (id, kind: clip / sticker / sound / music / look, feeling, moments, words, who says it, length, loudness, source,
   licence, `strict_owner`, added, last seen popular, `fading`) and `fun_uses` (thing, project, time in the video, kept or taken out by him).
   `funlib.py` reads and writes; `fun.py`'s `shelf()` reads from it. The files move to the cache on D under `fun/<kind>/<feeling>/`.
6. Moving the shelf: a copy first (`library-backups`), every row carried over, `fun --undo-move`. The tests never open the real database.
7. `python run.py library --memes [feeling]`, `--memes --find "<words>"`, `--memes --used <project>`; `library --tree` shows the branch;
   `library --clean` never counts these as unused B-roll.
8. Choosing: a thing used in his last 3 videos is a later choice (a running joke of one video aside); `fading` ones come last; his own folder first.

### Phase 3: fill it
9. `funfetch.py`: from `wanted.json` and the India list. Catalogue clips one at a time at the pace of `downloads.py`, never a whole site, at most
   400 in this phase; sounds from the button site's India list (the first 150); music by mood from the free libraries (8 moods, 5 each), each with
   its credit line for the description. Nothing from the GIF service that forbids copies. Nothing behind a shortener, a password or an installer.
10. The helper that reads a new clip (as `fun --fill` does): the words said, who it fits, the feeling, a clean cut, no watermark. Out by EditKaro's
    choice: sexual, against a religion or a caste, anyone under 18, gore. Rough words are fine.
11. A film song's piece: cut to under 5 seconds on its best line, `strict_owner` set from `data/strict_owners.txt` (two names to start with): a mark
    the storyboard shows, never a block.

### Phase 4: the editor's new tools
12. `fun.py` kinds: `"who"` on a meme (the label), `music` (a piece that starts at a moment, with `until`: a time, "his next word" or "the scene's
    end"; 18 to 24 dB under his voice while he talks, full in a montage; stops 0.3 s before a punchline's hit), `look` (`sad`: grey, rain or snow, a
    tune; `tint`; `bend`), `comment` (drawn like a comment, the name a grey bar, the words from the saved chat or from what he read out; without
    either, refused), `endcard`.
13. No ceilings: with `"gaming_kind": "entertainment"` (the default for a video from a stream) `PER_MIN`, `ALL_PER_MIN` and `APART_S` are not
    checked. Still checked: nothing over his words or the game's story lines, nothing before his own reaction, two things at once only as one
    combination (clip + label + sound), the same thing once unless `running`. `"walkthrough"`: as today.
14. `chat.py`: the saved chat by yt-dlp, lined up with the recording's time; the stream reader's packet gets the comments near what he answers, and a
    scene's mark `answers_chat`. No chat: his own words decide, and no comment card.
15. The editor's brief and the `editkaro-viewer` helper: the moment table of phase 1, "the moment decides, no number", gaali and politics are
    moments to keep, a boring stretch needs something or a cut. The stream reader: such moments score high.
16. Resolve: music pieces on their own track, labels and comment cards as pictures over the clip; the saved video the same.

### Phase 5: keep it fresh
17. `fun --fresh` (by itself at the start of a stream edit when the last look is over `"fun_fresh_days": 7` old; `"fun_fresh": false`): the India
    list (new names in, `last seen popular` set for the rest), the catalogues' newest pages, once a month Gemini on the model channel's three newest
    videos. New things go through step 10. Not seen popular for 120 days and not used by him: `fading`. One line to him: "12 new memes, 5 sounds".
18. `final` says when the library got nothing new for 30 days.

### The proof
19. One finished stream video made again (its old files kept), both sheets side by side for him, and the viewer helper on both.

## Tests
- Unit tests with made-up things (Ramayan-serial style lines, invented names): the tables and the move with its undo, "used in the last 3 videos",
  the checks that stay and the ceilings that go, `until` of a music piece against made-up words, a comment card refused without words, the name bar,
  the fresh run twice on one day, a strict owner's mark.
- The check on real files: the proof video; `library --memes` counts; a walkthrough project gives the same plan as before this task.

## Docs to update
`docs/usage.md` (settings: `gaming_kind`, `gaming_entertainment`, `fun_fresh`, `fun_fresh_days`), `docs/knowledge/gaming.md`, the playbook's gaming
part, the `polish`, `full-edit` and `broll` skills, `CLAUDE.md`, `CHANGELOG.md`, `docs/test.md`. No channel's or site's name in them.

## Cost and risk
- Five windows. Phase 1 costs no Claude usage for watching (Gemini, free), some for the table. Phase 3 is the long one: 400 clips at a slow pace and
  a helper's look at each, 2 to 3 hours, 2 to 4 GB on D.
- A catalogue site may change or block: the fetcher stops and says so; the shelf of today keeps working.
- Gemini names a clip wrongly now and then: a thing enters the library only after the helper has seen its pictures and heard its words.
- More memes can also mean worse videos: the viewer helper stays the judge, and his "take it out" on the storyboard is remembered in `fun_uses`.
- Claims on videos: his decision (task.md, "Warnings"); `fun-credits.md` lists every source per video, as today.

## Changes while building
- **One day instead of five windows:** he asked for all of it at once, on 27 Dec 2026, with every open choice made for him (listed under "Result" in task.md).
- **Learning (phase 1):** the tool is called `funlearn.py` (`funwatch.py` measures a video that is on the computer). 24 videos of ten channels, 4.3 hours, 1,074 added things, 36 kinds of
  moment. The picture check covered three videos: 35 of 39 things were as written. Good for kinds of moments, not for a single detail.
- **The numbers were lower than thought:** 0.5 to 8.3 added things a minute, half of the videos between 3 and 7. Music plays 0 to 37 % of a video. Only one in five written jokes had a sound that was
  noted; that every one gets a sound here is his wish, not a habit of others.
- **The files of the old shelf stay where they are:** finished videos and their Resolve projects point at them. Only new files go into folders by feeling.
- **No list of strict owners in the repo:** names of owners don't belong there; they are in a private file on his computer (`fun/sources.json`), with the web addresses.
- **Music:** one composer's open catalogue instead of the free video libraries (those forbid automatic downloads or want an account). 59 pieces in 9 moods; the credit line goes under the video by itself.
- **Music's level:** not 18 to 24 dB under his voice. The first try (its loudest part 12 dB under) was measured in a finished video: 16 dB under on average, the quiet track he doesn't want.
  Now 9 dB under his words and 3 dB in his pauses, both for the tune's loudest part.
- **A bent face became a bent picture:** the whole picture swings like a funny mirror. His face alone is never changed: that would look like a real change of him.
- **Marked instead of left out (his wish, 27 Dec 2026):** nothing he or a friend said goes out because it is delicate. `lookfirst.py` makes one list from three sources (the stream reader's `check` for a
  scene, the marks of the memes used, the editor's `look_first`), with the time in the finished video; it stands on top of the storyboard, in the list of scenes, and `final` says it again. 47 memes that
  had been left out are on the shelf with their marks; those with another site's sign are offered last.
- **The saved chat is nearly empty for his streams** (the site kept none or one message). So a comment card mostly comes from what he read out.
- **The model that looks at clips has 20 questions a day per key.** It did 330 files; for the rest Claude helpers got pictures, the title and the words EditKaro's own speech model heard
  (`funfetch --sheets`, `--read`). Sounds without words are named after their title: the model called a metal pipe a boxing bell.
- **The weekly look runs beside the edit,** in its own process, so a stream never waits for it. The clips' catalogue had nothing newer than June 2026; what is fresh comes from the list of what is
  played now and from the monthly look at new videos.
- **Found on the way:** a small preview (480 lines) of a video with an opening stopped with an error, and showed only the corner of every picture over it. Fixed, with a test.
