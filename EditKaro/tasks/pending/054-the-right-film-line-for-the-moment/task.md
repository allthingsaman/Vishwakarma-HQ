# EK-054: the right film line for the moment: a shelf for every kind of moment

- **Status:** approved; phase 1 done (the owner keeps the video as it is, 2 Jan 2027); phase 2 to come
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (two phases, one window each)
- **Asked:** 1 Jan 2027, in the chat: your review of the video made again for EK-053, and your answers to the trial of the same day
- **Approved:** 1 Jan 2027, in the chat ("with all of these changes, if you are thinking of any logic which we can build, then I think we can go ahead"), with one more point: see "One scene, more than one joke"
- **Spec:** [spec.md](spec.md)

Written new on 1 Jan 2027 after the trial. The first plan (a helper invents lines for every moment, then searches) was not approved and is gone.

## What you want
- "The jokes were better than previous one, but ... still we can do better." You named two moments and the film clip you would have put at each. "Similarly, there are lots of funny clips which I can think of."
- "It's like searching a pin in the desert ... So we have to find a way to handle these kind of thing." In a film review the words narrow the search by themselves; "there we have a proper approach, but here we don't have."
- "We need a foolproof logical plan for that", or else "it's better to use whatever we have already."
- After the trial: more than one line can be good for a kind of moment ("the first three option is good. We can use all three for that kind of scenario"), "but this specific scenario, the first one which I picked will suit better."
  "So you have to intelligently choose that yourself as well from future on, or if you want me to help you more, you could just ask me."
- The gaming library gets the same care as the B-roll library: looked after every week, better copies replace worse ones.
- **One scene, more than one joke (your words at the approval):** one line belongs "with 3 of our faces" when you stare, another "when Mandy walks before us and we see her". "This is just one example of how intelligently we have
  to use clips." And: "we couldn't perfect it in one day, but we will eventually perfect this logic and art ... in stream we are not following a script, so there could be anything."
- "I want to present this video as 18 plus, so there should be 18 plus jokes." The video about 10 minutes: five felt too fast.

## Why: what the trial showed (1 Jan 2027, one hour, ten scenes of one video)
- **Two questions, not one.** Which lines suit this *kind* of moment (a shelf), and which of them suits *this scene* (the choice). The trial's page asked both with one button; your message took them apart.
- **Shelves can be filled.** Searched by the words of the line, 54 of 63 lines came back as a clip with these words in it. Searched by the kind of moment: mostly junk. 16 of the 54 were thrown out after a look (wrong clip, a
  remake, a child in it), so hearing alone is not enough.
- **You found a clip you would use for 8 of the 10 scenes.** You ticked 13 of 38 clips: fewer than the half I had set as the mark for going on. A "No" meant "not for this scene", though, and for two kinds you said so
  yourself.
- **Lines from meme pages were better than my own ideas:** 7 of the 13 you answered were ticked, of mine 4 of 20.
- **With shelves the choice works.** Fresh helpers that knew nothing of your answers chose for the same scenes. From a shelf, their first choice was one of yours in 6 and 7 of 8 scenes (by chance it would be 3 to 4), first or
  second in all 8. From one pile of all 38 clips: first choice 4 and 3 of 8.
- **Two things they can't do yet.** Where you said No to everything, they still took something (2 of 2). And your favourite for the first scene was named by none of the four: they joked about her, you joked about the three
  of you staring. They had only read the scene, not seen your faces.
- It is one video and ten scenes: enough to build on, not enough to promise a number.

## Done when
**Phase 1: the shelves, the choice, and your help**
- **About 30 kinds of moments** in plain words (staring, can't wait, hopes crushed, thrown out ...), each with its shelf of film lines. The trial's clips are the first ones on it. `python run.py fun --shelf "can't wait"` lists
  one.
- **Shelves are filled in the background, never while a video is edited:** from pages that publish such clips, found by the line's words, checked by ear, then looked at. Nothing with a child in it.
- **For each funny moment the kind is named first, then the line is chosen for the scene:** by somebody who sees the pictures and your faces, and says who the line is about, at which second it stands and what is on
  screen there (your faces, or what you look at). A scene may get two lines at two seconds when they are about different people. "None" is a full answer. A clip that was in one of
  your last videos steps back.
- **When the choice is not clear, you are asked:** a small page with the scene and its two to four lines, one click each, and a box for a line of your own. Nothing waits for you: without an answer the first choice stays.
- **Your answers are remembered the right way:** your pick comes first for scenes like it; "not here" never throws a line off its shelf; "never" does.
- **A line you name is fetched and placed,** and stays on its shelf as yours.
- **"This video is 18+"** makes every flirty moment look for an adult line first. Your three limits stay.
- **The proof: the same video made again as 18+,** about 8 to 10 minutes, with the build-up and your reactions kept. Done when you would keep most of its film lines. The fun mark is measured and told, not promised.

**Phase 2: the care (after your look at that video)**
- **Every week, by itself:** the thinnest shelves get new lines, a clear copy replaces a poor one, lines used too often step back.
- **Learning from other Indian gaming videos:** which line stands at which kind of moment. First tried on three videos; built only if that gives lines you would use.
- EditKaro's tests pass, with new tests for each point (made-up examples).

## The way back
- `"film_shelves": false` = the editor chooses from the library as today. `"ask_film_lines": false` = never asked. `"adult_humour": true` = as today.
- Clips stay in the library; `library --memes --remove` takes them out. Only videos begun after the build follow it.

## Not in this task
- Film reviews and other kinds of video, songs and music, thumbnails: unchanged.
- Searching the internet for one single moment while a video is edited (only for a line you name).

## Result

**Phase 1 is done** (built 1 Jan 2027, on `develop`, not released). Your look on 2 Jan 2027: "It's look good and better than the all previous edits of that topic. So I will upload it and finalize that." All nine film lines stay, so phase 2 may be
built. And: "editing this is a subjective thing ... maybe I want some other things there which is funny for me. So if that's the case, then I will just say you."

- 38 kinds of moments, each with its shelf; 564 clips stand on them, sorted once by helpers and looked at by pictures (297 from 25 shelves were on offer for this video). `fun --shelf` lists them.
- Two fresh helpers see every funny scene with your faces beside it and choose: at 26 of 36 scenes both said the same, 10 were open. In all 8 scenes you had answered in the trial, they took a line you had ticked (not a
  blind test: the shelf says what you picked before). About 2 minutes for both.
- The open ones become a small question on the watch page. Nothing waits for it.
- The same video was made again as 18+, and three test viewers watched it twice. What they teach:
  - **A line that answers or accuses makes people laugh. A line that only says the same again gets nothing**, however famous the clip is.
  - **A written joke that fits exactly beats a well-known clip.** The one all three laughed at most was a message from a neighbour.
  - **After the story's last question is answered, they leave.** The first version went on for a minute after it, and all three were gone; now it ends there and all three stay.
  - Their real faces beside a clip helped one time and not the next: no rule yet.
- It is 7:49 long now (5 minutes before), with 9 film lines. The fun mark was measured on the version before the last repairs: 7.0 of 10 (6.5 before). Lowest: waiting, and only one of the three would send it to a friend.
- Where test viewers and you disagree, your pick stays.

**For phase 2, found on the way**
- A line that is in the library already must not be fetched again under another name (45 doubles were put aside by hand).
- A clip is checked for what its picture shows and for end cards, not only for its words (one famous line had only an ear in the picture).
- The choosers hardly ever say "none" (1 of 36), although "none" is a full answer.
