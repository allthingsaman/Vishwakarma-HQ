# EK-049: The gaming library comes with your first gaming video, not before

- **Status:** done (29 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 28 Dec 2026, in the chat
- **Approved:** 28 Dec 2026: "I am approving the EK049 and 048 both"
- **Spec:** [spec.md](spec.md)

## What you want
- "Suppose a user doesn't install EditKaro for gaming video, but if that will download it on their system, then it just waste of their storage. So I want this to be flexible. Only the person edits
  the video on the same category, gaming and all, download those for their b-roll library."
- After that, "the same procedure as I am following": the gaming part of the library is filled, used and kept fresh.
- Added 29 December 2026: "as soon they try to edit their first stream ... these are one of the popular meme packs, so these along with that time popular memes as well should be downloaded at
  their system. We are putting that in a b-roll library". So the first filling has two parts: the famous ones, and what is popular on that day.

## What is true today
- **Nothing is wasted:** installing EditKaro downloads no memes and no music, only 33 small free sound effects.
- **But the other half is missing:** somebody else who edits a gaming video gets **no** memes and no music at all. The files are only on your computer, and so is the list of places where to look. The
  message he gets even names a command that doesn't exist. Your videos have 585 memes and sounds behind them, a new user's have only the 33 effects and the drawn jokes.
- The README now says so honestly, until this is built.

## How it will work
1. **Only with the first gaming video.** EditKaro says in one line that it now collects a first set, how large it is, and goes on with the edit meanwhile.
2. **A first set of about 150 things:** the memes, sounds and pieces of music that fitted best in your eight videos, at most about 300 MB. More comes by itself with the weekly look, as on your computer.
3. **What is popular on that day comes with it:** about 25 memes and sounds. EditKaro's Claude looks up what people in India use now, takes only names it saw in two places, and finds the clips the
   same way. So somebody who starts in six months gets the famous ones and the new ones.
4. **Somebody who never edits a gaming video never gets it.** Somebody who stops can say "remove the gaming library": the space is free, what was learned stays.
5. **The same idea for every other kind:** what only one kind of video needs comes with the first video of that kind.

## The one decision
EditKaro must not carry the memes themselves (they belong to others), and until now it carries no web addresses of such sites either. **My suggestion:** it carries only a list of names and words to
search for, and each user's EditKaro finds the clips by itself, with a check of each one. No files and no site names on GitHub. The other way, a ready list of addresses, would be faster but breaks
as soon as one site changes.

## Done when
- A fresh copy on an empty folder: a film review downloads nothing for gaming; the first gaming video brings the first set, and at least 100 of the 150 things are found and right.
- The first filling also holds at least 10 things that were popular in the last 60 days, each with the two places where it was seen.
- "Remove the gaming library" frees the space, and the next gaming video brings it back.
- Your own library stays exactly as it is.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
settings.json `"fun_starter": false`: nothing is collected by itself; your own folder of memes still works.

## Not in this task
- What is trending now: EK-045. New users get it too, once both are built.

## Result
Built on 29 December 2026, on `develop` (8ae2988 and the commits after it, all "EK-049: ...").
1. **The list** (`data/fun_starter.json`): 150 names (90 memes, 40 sounds, 20 pieces of music), the words said in each and what to search for. No file, no address, nobody's site. Every kind of moment is covered at least twice.
2. **Finding them** (`editkaro/funstart.py`, free of EditKaro, so ClipKaro can carry a copy; `editkaro/funfill.py` is EditKaro's side): search, the best result first, listen, and a meme stays only when its words are really said in it. Only the seconds with the line are kept.
3. **When:** the first gaming video (`gamecam.first_set`, `stream.start`), beside the edit, in a process of its own at low priority. Never for another kind of video, never with the setup. By hand: `fun --fill`.
4. **What is popular now:** the helper `editkaro-meme-scout`; code checks that each was seen in two places with a date of the last 60 days, and each found clip gets one look before it is offered.
5. **The weekly look** works on every computer now, also without a private list of places.
6. **Away again:** `library --memes --remove` shows the size; `--yes` deletes only what EditKaro fetched itself; the next gaming video brings the same files back.
7. **A wrong one:** "that meme is wrong" = `fun --fill --wrong <its id>`: never offered again, another one is looked for.
8. **Sizes** of everything only some videos need: a table in `docs/requirements.md`. All of it waited for its first use already; the installer needed no change.

"Done when", one by one (measured on 29 December 2026 with an empty library of its own, never the owner's):
- **A talking video fetched nothing** (no gaming folder was even made). **A gaming one started the first set by itself.** First go: 53 minutes, 140 of 150 there, 131 of them right when looked at in pictures. After the checks were made stricter, two more goes (22 minutes): **144 of 150 there, 143 right**, 105 MB. 14 needed one look. Of the last four that waited, all four were something else, and the look threw them out.
- **Popular now:** 16 names passed the check of two places, **10 were found as the right clip**.
- **Remove:** 104.8 MB freed, two files put there as "his own" stayed, all rows stayed. The next gaming video started the return by itself: all 156 came back, 152 the same to the byte and 4 the same length, in about 40 minutes with a rest of 15 minutes that the music archive asked for.
- **His own library:** the same before and after: 644 things, 722 uses, 701 files, 768,581,386 bytes, with the same checksums.
- **Tests:** `run.py test --full`'s whole suite: 2,431 tests, none failed (1 skipped); 42 of them are new (`tests/test_funstart.py`). 68 docs, no dead link.

**Decided for him while he was away** (say it, and it changes):
- **The first set also comes for a walkthrough or a gaming video that is not cut to entertain.** Not wanted: settings `"fun_starter": false`, or "no memes in this one" (`"gaming_fun": false`) before it starts.
- **Popular memes and unclear ones are looked at by the free AI with the user's own key** (only public meme clips are sent, never a recording). Without a key: Claude looks once.
- **A politician's three famous memes are in the list,** and four of the popular ones are a politician too; each is marked "politician" in the library. Take one out: "never use this meme again".
- **A meme with a site's sign over it** is taken only when no clean one was found, and is marked.
- **What isn't found** is looked for again up to three times, with the weekly look, then left.
- **An edit that isn't finished keeps its memes** when the library is removed.
- **His own library was not filled up with the 21 it doesn't have.** He can: `python run.py fun --fill --again`.
- **Step 7:** nothing was moved out of the setup. The two big things that come with it (the moving graphics; the large speech model on an NVIDIA card) are needed by nearly every video.

**Checked again by the main window** (29 Dec 2026): the full tests once more (2,431, none failed), his library against the backup (identical), and the helper for popular memes started for real: 18 names, each with two dated places; 15 new, 3 recognised as there already. It read more pages than it needs; EK-045 gives it a limit.

**Not done:** no go from zero with the final checks; 6 of the 150 were not found right; nobody listened to the sounds; not tried on a Mac or on Linux.
