# EK-032: Documentaries (your voice, and the pictures tell the story)

- **Status:** done (26 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (four phases, one window each, and a trial of 3 to 5 minutes)
- **Asked:** 26 Dec 2026
- **Approved:** 26 Dec 2026: "Start the night: build all the tasks, then my stream videos"
- **Spec:** [spec.md](spec.md)

## What you want
- A documentary: "like suppose rising of Ottoman Empire or some history. So that's good if our software is able to do that. I didn't think that in my
  vision."
- Claude's proposal for it: you record only your voice, and EditKaro fills the whole screen from start to end: old paintings and photos, old films,
  maps that move, dates and places.

## Why
EditKaro knows the word "documentary" and can move a photo slowly, but no documentary was ever made with it. Today it refuses a file without a
picture, it counts on your face for every second that has no clip, and it has no map and no line of years.

## How it will work
1. "Make a documentary from this: (your voice recording)". The mistakes are cut as always.
2. **You get the storyboard first**, every second of it planned. Each picture says where it comes from.
3. After your yes, EditKaro searches the old and free sources first (museums, Wikimedia, the Internet Archive), then the usual ones.
4. The edit goes to DaVinci Resolve as always, your voice under it.

| You say | You see |
|---|---|
| "In 1453 Constantinople fell" | a card: the date and the place, then a painting of the siege |
| "From a small state to three continents" | a map: the empire grows, year by year |
| "First this war, ten years later that one" | a line of years that moves along |
| "The palace still stands today" | the palace today, moving slowly |

**A map shows only what a source says.** Every border, road and place on it has its source on the storyboard. Without a source it is not drawn. Old
borders are written as "about 1450", because nobody knows them to the kilometre.

## Done when
- One voice recording and one message give a finished edit without a second of black and without a place that waits for a face.
- Old pictures and films from museums and archives are looked for first, and the names that must be credited are in the text for YouTube.
- A date and place card, a line of years and a moving map exist, each with its source.
- A map with today's India always shows India's own official outline.
- A trial documentary of 3 to 5 minutes is made from start to end, looked at by the critic, and saved for you to watch.
- Your other videos (gaming, film reviews, tutorials, podcasts) are edited exactly as before.
- EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed.

## What I need from you
- Nothing for the voice: on 26 Dec 2026 you said to use your copied voice (as in the demo video) with a story from the Mahabharata. Claude writes the text, 3 to 5
  minutes. The copied voice stays on your computer.
- One look at the map of India before the first video with a map goes online: does it match the official one?
- One look at the trial.

## The way back
A video with your picture stays as it is today. Each new part has a switch: `"voice_only"`, `"history_first"`, `"maps"`. "No maps in this one" is
enough.

## Not in this task
Writing the script, checking everything you say (proof cards do a part of that), a computer voice, and pictures made by AI. A map you can turn and
zoom in 3D. Fights and marches drawn as arrows without a source.

## Result
Built on 26 December 2026 (branch `ek-032`).
1. **A voice recording alone becomes a full edit:** the clean cut, the storyboard before B-roll, the pictures, maps, date cards, the critic, Resolve.
2. **Old pictures first,** with their year, their licence and the credit lines for YouTube. Live on ten places about old Indian stories: a fitting picture for all ten.
3. **A date and place card, a line of years, a moving map,** each only with a source or your own words.
4. **India's outline:** a map of today is only drawn while seven places in the north are inside India.
5. **Checked:** a made-up voice of 60 seconds from start to end, twice (every second had a picture, the quality check found nothing to fix); a normal video before
   and after the change: the same edit, every picture the same; 41 new tests for the maps alone. Whole suite: see "Tests" below.
6. **Where:** `editkaro/voiceonly.py`, `stillmove.py`, `oldsources.py`, `whenwhere.py`, `maps.py`, `mapdata.py`, `mapdraw.py`; the full-edit skill, step 0c; `docs/user-guide.md`,
   `docs/usage.md` ("map"), `docs/assets-and-copyright.md` 3.3b, `docs/test.md` ("Documentaries").
7. **For you:** one look at the map of India, one look at the trial.

**Decided for him while he was away** (say it, and it changes):
1. His voice stays as it is (not squeezed); pauses up to 1.2 s stay in a documentary.
2. A plan with things for a face (small pictures, "keep my face", a GIF place) is tidied, never an error. Mixed files (voice and video) are only warned about.
3. A picture may come up to 2 s before its words. A planned picture not found: "should fix" when another stands in, "must fix" when there is a hole.
4. Pictures under GFDL alone, NC or ND, and pictures made by an AI are left out. CC BY-SA is used, with its credit line.
5. Small pictures only when fewer than 3 large ones were found. An old picture always goes to the judge (never placed on its title alone).
6. The list of whom not to picture: the Prophet, the Sikh Gurus, the caliphs, Imam Hussain (`data/faith_words.txt`). His own picture is always used. One question a video.
7. `when` and `years` only in a documentary or a voice alone. A date or place he didn't say is refused, unless the line that means it is named.
8. A map with a problem is left out and told; it never stops the whole plan. A page that doesn't open is a note, not a stop. Where a map and a picture overlap, the map
   goes first (until the second trial it was the other way round, and a finished map stayed out).
9. An old border shows the year of its shape with "about" (up to 25 years away; further: no border). A place more than 50 km from where its page puts it is a mistake.
10. The map files are fetched at the first map, not at the install. The guide says 88 MB; his yes to the plan is the yes to it.

**The real trial (27 Dec 2026):** a 4 minute story of an old war, told by a voice alone: 52 old pictures and 3 maps, a picture for every second, saved as a video (-14.1 LUFS, both checks 0 to fix). It showed: (1) Wikimedia refuses many askings at once, so it is asked one thing a second now and again after a refusal; (2) half of the exact scenes were found only by looking by hand under other spellings and in the museums' own series, not by the first search (worth a small task of its own one day); (3) the critic's first look had 3 musts and 6 shoulds, all mended: a line of days that comes back no longer shows its old words, the maps are closer, pictures of another person were replaced; (4) the picture sharpener redraws faces in small old paintings, so it is not used on them.
