# EK-049: The gaming library comes with your first gaming video, not before

- **Status:** approved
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
