# EK-047: An advert for your website, app or product, in your own voice

- **Status:** approved
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (two phases, one window each)
- **Asked:** 28 Dec 2026, in the chat: "I want that to be a feature as well"
- **Approved:** 28 Dec 2026: "I am approving all the tasks from 45 to 48, and also a share 004 as well"
- **Spec:** [spec.md](spec.md)

## What you want
- What we did for EditKaro's demo video, for every user: "I want to make an advertisement of my website", a link or a few words, and a good advert comes out.
- **The user's own voice:** a document with lines to read "in his voice with the expression and with the emotion", and it says clearly where to put the recording. From it EditKaro
  also learns "how the user talks".
- **No recording? A ready voice:** the female voice "Jahnavi". First you wanted a male one too; then: "keep only the female voice, not the male one. So user have access
  like voice of Janvi and their own."
- **Content:** ask the user for it, "guide user how to record that kind of video", and "if not ... make them with whatever you have, but you will guide user for the best possible output".

## Is it there already?
No. Your demo video was made once, by hand: its lines, pictures and voice are written into one program for that video. The voice tool lies on your D drive and is not part of EditKaro.

Your own copied voice is yours: it does not go to other users.

## How it will work
**1. Your voice, once** ("make my voice")
- `docs/your-voice.md` holds 11 short lines, each with its feeling: normal, excited, joking, serious, annoyed, proud ... and how to say it. Then three questions to answer freely for about two minutes: only there one hears how you really talk.
- Record it with your phone in one take, mistakes and all. EditKaro finds the lines and the best try of each.
- Put the file into `output/my-voice/`, or just give Claude its path.
- You hear a short sample first. It is used only after your yes, and it never leaves your computer. "Forget my voice" deletes it.
- The first line is your permission, said by you. A voice without it is not copied: so nobody can copy somebody else.

**2. Jahnavi,** when the user doesn't want to record.

**3. The advert** ("make an advert for my website: <link>")
- EditKaro reads the website and asks only what it can't find there: who is it for, what should people do at the end, where will it be shown, which voice.
- **The content list:** for each part, what would look best, how to record it (screen or phone, how long, wide or tall), where to put it, and what happens without it.
- Then the script and the storyboard for your yes, then the edit, and the finished video on the watch page.
- **What is missing is made from what is there:** moving pictures of the real website, moving graphics, free stock clips, music.

**The best result, told to every user:** read the finished script yourself (five minutes). The copied voice is second, the ready voice third.

## Done when
- A person who never used it can follow `docs/your-voice.md` alone, and gets a sample of their own voice from one recording.
- `make an advert for my website: <link>` gives a finished video of 30 to 90 seconds with nothing but the link and a ready voice.
- The first real one: an advert for your Vishwakarma website, in your voice, that you would post.
- Everything the advert claims stands on the website or was said by the user.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
It is only used when asked for; no other edit changes. Nothing is downloaded without a yes (the voice model is about 5 GB).

## Warnings (once; you decide)
- The makers of the voice model ask that listeners are told when a voice is made by a computer. EditKaro puts one line for it into the description; you can take it out.
- The model needs an NVIDIA card. Without one: read the script yourself.

## Not in this task
- A ready male voice (your word, 28 Dec 2026).
- A person on screen who is made by a computer, or moving lips.
- Films and stories from only an idea: that is Tulika. This stays with adverts for something real.
- Fixing a word you said wrong in a normal video with your copied voice: possible afterwards, a task of its own.

## Result
