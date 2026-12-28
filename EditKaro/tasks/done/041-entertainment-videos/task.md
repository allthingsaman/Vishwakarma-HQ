# EK-041: Stream videos made for entertainment (many memes, music at the moment, a meme library that stays fresh)

- **Status:** done (28 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (five phases, one window each)
- **Asked:** 27 Dec 2026, after he watched the first five videos made from his streams
- **Approved:** 27 Dec 2026: "yes, I approve EK-041 as written" (the plan in the chat the same day: "your plan seems good to me. And I am approving that")
- **Spec:** [spec.md](spec.md)

## What you want
- "There is lack of soundtrack when the moment come. Depending on the moment, like if it's a funny moment, you should use a funny soundtrack, meme
  soundtrack."
- "Our main purpose is entertainment, not walkthrough. So for entertainment, there should have to be lots of memes, soundtrack, and all, depending on
  the situation." A walkthrough only "when I have to make a walkthrough, I will told you".
- The stream-highlights channel you named is the model, but not copied: "we have taken inspiration from the whole gaming community, and then we will
  apply that whatever is the requirement."
- "There is no rigid rule to follow like one or two memes in a minute. If requirement is, we could use more. If not, we could not use one or two as
  well." No fixed numbers, as with the share of your face.
- Film clips, meme templates and pieces of film songs may be used, a song piece "for only 5 second, under 5 second, only when necessary".
- Music "at moment, depending on what kind of moment is it. I don't want a quiet track."
- Viewers' comments on screen when your answer is funny, "without their names". When the real comment can't be found, it is drawn the way a comment
  looks.
- "Go fully rough if required": gaali stays, "I just want to be real". Moments with gaali or politics are a chance, not a danger: "if anything happen,
  I will handle that."
- The memes and sounds get their own place in the B-roll library, "so next time we shouldn't have to again search all of them", and "if the new meme
  pack or new viral meme template comes, we will upgrade our library with time."

## Why
- In the first four stream videos, 15 of 36 written jokes, freezes and black cards had no sound, and no video had any music (measured on 27 Dec 2026).
- EditKaro holds 115 memes and sounds and no music. The sound India plays most right now is not among them, and two it has are going out of fashion.
- EditKaro allows at most 0.8 memes a minute. The model channel's highlight videos reach 1 to 2 a minute (18 full-screen clips in 9.5 minutes), each
  with a label that says who it stands for.
- The shelf does not remember which video used what: the same two clips are in both videos of one game's chapter.
- No creator has published a pack of their own. So the library is built once by us and kept fresh by us.

## How it will work
1. **Learn the style.** Google's Gemini watches 15 to 20 more highlight videos of the model channel and of others like it, by link, with their sound
   (free on your keys). Out comes a list: this kind of moment, that meme, sound or piece of music.
2. **A place in the library.** A branch "memes, sounds and music" in the B-roll library, sorted by feeling. Each thing knows its words, its source and
   which of your videos used it and when, so two videos in a row don't get the same ones.
3. **Fill it once.** A few hundred meme clips from the catalogue sites (only the ones we need, fetched slowly), the sounds India plays now, and music
   for moments: sad, chase, waiting, sneaking, a win, love, suspense. A film song's piece is cut to under 5 seconds.
4. **New tools for the editor.**
   - a label on a meme ("Chat", the game character's name);
   - music that starts and stops with the moment, never a track all through;
   - the "fake sad" look (black and white, rain, a sad tune), colour on your face, a bent face;
   - a viewer's comment on screen, the name never readable;
   - an ending card with a sound;
   - no ceiling on how many: the moment decides.
5. **Keep it fresh.** Before an edit, when the last look is more than a week old, EditKaro looks at what India plays now and at the catalogues' new
   clips, adds them and tells you in one line. What is going out of fashion becomes a later choice, never deleted.

**What stays as it is:** your teaser (black and white, "COMING UP"), the TV beep, 10 to 15 minutes (never over 15 by itself). Nothing is placed over
your words or before your own reaction. The same meme comes once in a video, unless it is a running joke. Private things stay out.

**How I understood "fully rough":** nothing you or a friend says is cut or beeped for being rough, and memes may swear too. The title and the
thumbnail's text stay clean, because those can cost the video its ads. Still out by EditKaro's own choice: anything sexual, anything against a
religion or a caste, anyone under 18. Say so if you want any of this different.

**A viewer's comment is never invented.** It is the real one from the stream's saved chat, or the words you read out. If neither is there, no comment
is shown.

## Done when
- `python run.py library --memes` shows the branch by feeling, with at least 300 clips, 150 sounds and 40 pieces of music, each with its source.
- One of the five finished stream videos is made again with it, and beside the old one it has: music on at least the sad, chase and waiting moments,
  labels on its memes, an ending card, and no meme that the video before it used.
- In that video nothing covers a word you say, and every freeze, black card and written joke has a sound.
- `python run.py fun --fresh` adds what is new, says it in one line, and changes nothing when run again the same day.
- A video you call a walkthrough is edited as before this task.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## The way back
- project.json `"gaming_kind": "walkthrough"` (or the word "walkthrough" when you give the stream): the limits of before.
- settings.json `"gaming_entertainment": false`: every stream video as before this task.
- `"fun_fresh": false`: the library is never changed by itself. The old shelf is kept as a copy.

## What I need from you
Nothing. Memes you love: put them in a folder and give the path, they come first.

## Warnings (once; you decide)
- A film clip or a song's piece can bring a claim, also under 5 seconds: the length does not protect. A claim usually takes that one video's ad
  money, not the channel. Two owners are known to be strict; their things get a mark in the library, and are used when the moment needs them.
- One catalogue site's rules forbid fetching many clips at once. We take only what we need, slowly.
- "Packs" behind link shorteners and password files often carry a virus. None is used.

## Not in this task
- A full style for walkthrough series (recap, plain gameplay, music at the start and end): only the switch is here. A task of its own when he makes one.
- Friends as drawn pictures when they are only heard, and video made by AI.
- The five finished videos and the seven waiting streams: they are edited after this task, at his night command.

## Result
Built on 27 December 2026, on `develop`, all five phases in one day.

1. **Learned:** 24 highlight videos of ten channels, watched with their sound: 1,074 added things, 36 kinds of moment with three choices each (EditKaro's `docs/knowledge/gaming.md`, "Entertainment videos").
2. **The library:** `python run.py library --memes` shows 335 clips and stickers, 219 sounds and 59 pieces of music by feeling, each with its source and the videos that used it. `--open` is a page to
   look and listen.
3. **The new tools:** a label on a meme, music from a moment to its end, five looks (grey with rain, a colour, old film, a funny mirror, a shake), a viewer's comment without the name, an ending card.
   No ceilings any more. Tried on a copy of one of his stream videos: 13 new things, from the plan to the finished preview and the Resolve files.
4. **Fresh:** every seven days, beside a stream's edit; `python run.py fun --fresh` by hand. The first real look brought 13 sounds in ten minutes; the second one the same day changed nothing.
5. **A walkthrough is edited as before:** the same plan and video through the old and the new code gave the same instructions and the same checks.

**Decided for him** (he asked for that; say it, and it changes):
- Music is loud enough to be heard: 11 to 15 dB under his voice on average, up in his pauses.
- Every written joke, frozen picture and black card needs a sound, unless the silence is the joke.
- Every video from a stream is entertainment, until he says "walkthrough".
- His face alone is never bent; the whole picture swings instead.
- Politicians' well-known lines are allowed and marked. ~~Out: anything sexual, against a religion or a caste, anyone under 18, gore, another site's mark over the picture.~~ Changed by him the
  same day: "you don't have to left out these things ... you could just tell me on the storyboard too. Before uploading, I will once watch the video myself." Now they are kept and named under
  "Look at this before you upload". Calls with friends stay too, when they are funny or about the game; only private data goes out (a phone
  number, an address, a password, an account). What EditKaro itself never adds: sexual pictures or sounds, a real child who is hurt, bullied or laughed at, a real person's death, hate against people for their
  religion or caste.
- A comment is shown only when it was really written or he read it out. His old streams have (nearly) no saved chat: live chat replay has to be on.
- The credit lines of the music go under the video's description by themselves.
- Memes and sounds of his last three videos are offered later; what nobody plays for 120 days goes to the end; nothing is deleted.
- The two strict owners' names and all web addresses stay on his computer.

**The proof** (night of 27 to 28 Dec 2026): not one but all five finished stream videos were made again, and three new ones beside them. Counted in the five, old version against new:

| | Before | Now |
|---|---|---|
| Funny things in all (memes, jokes, music, looks, titles) | 123 | 447 |
| Meme clips | 33, no label | 104, 85 of them with a label |
| Music at a moment | none | 112 pieces |
| Written jokes, freezes and black cards with a sound | 29 of 49 | 162 of 163 (one is silent on purpose) |
| An ending card | none | every video |

Of the 104 memes one was also in the old version of its video. A stranger's view (a helper who watches like somebody on YouTube) gave the five between 6.8 and 7.9 of 10, some of them before the last repairs.

**Honest limits:** the music shelf is small (59 pieces), so some pieces come back in more than one video. The sound was measured, nobody listened to it: he does that before he uploads.
