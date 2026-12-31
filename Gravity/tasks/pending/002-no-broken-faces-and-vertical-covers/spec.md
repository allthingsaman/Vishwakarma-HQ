# Spec GR-002: Gravity makes its own picture: no pasted photos, covers for vertical videos, and a page to finish by hand

- **Written:** 2026-12-31
- **Research last checked:** 2026-12-31
- **Code:** Gravity (its local branch `main`, which goes to GitHub as `develop`; 0.3.0, b575f02)

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.
This repo is public: the friend's tool and the channels are named only in `private/sources.md` (on the owner's computer).

## Step 0: research again (always, before any code)
1. Search online for anything newer since "Research last checked": the platforms' cover rules, cut-out models.
2. Check that the facts below still hold, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know

### Research: vertical covers (31 Dec 2026)
| | YouTube Shorts | Instagram Reels | Facebook Reels |
|---|---|---|---|
| Own picture | yes: in Studio, on the phone, and by `thumbnails.set` since 3 Nov 2026, after the video is processed ([history](https://developers.google.com/youtube/v3/revision_history), [help](https://support.google.com/youtube/answer/72431)) | the API wants a public link, `cover_url`; else a frame of the video, `thumb_offset` ([docs](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media)) | yes, `/{video}/thumbnails` ([docs](https://developers.facebook.com/docs/graph-api/reference/video/thumbnails/)) |
| Size | 9:16, 2160x3840 advised, JPG or PNG | 9:16, JPEG, 8 MB | 10 MB |
| Seen | home, search, channel page; not in the swipe feed | profile grid (3:4), feed (1:1 or 4:5: sources disagree) | sources disagree |
| Test of versions | no | no | no |

- **The part that no crop cuts** (centred crops of 1080x1920): 3:4 keeps y 240 to 1680, 4:5 keeps 285 to 1635, 1:1 keeps 420 to 1500. So the faces and the words sit in **y 420 to 1500**. Official numbers for covers do not
  exist (the published safe areas are for adverts while they play).
- **Honest about the use:** no measured proof was found that a cover changes a Short's or Reel's views; most views come from the feed, where no cover is shown. A cover helps on the channel page, in search and in the grid. Say
  that to the owner; never promise views.
- PostKaro (`postkaro/covers.py`) already sends an uploaded picture to YouTube and Facebook. Nothing to build there.

### Research: what popular Hindi channels do on vertical videos (31 Dec 2026)
The 14 first vertical videos of each of five channels, looked at as pictures (sheets: "The evidence"). View numbers were not in the list, so this shows habits, not what wins.
- **Gaming, talking to the camera:** about half have a designed cover, all in one form: the game's picture or the thing in the upper half, 2 to 4 words in thick white and yellow capitals in the middle, the host from the chest up in
  the lower half with a clear reaction, often holding the thing. The rest are plain frames.
- **Gaming, cut from a live stream:** no designed cover; a frame with the webcam above and the game below.
- **Gaming, plays only:** 12 of 14 have a title of 1 to 6 words on black above the picture, one word yellow.
- **Film, channel one:** 14 of 14 a sharp frame of the host with a lively face and one coloured light behind; no words.
- **Film, channel two:** frames; the best ones show the film's still behind and the host in front.
- So: two recipes (A: thing above, words in the middle, host below; B: the film's still behind, the host in front, no words), and "take the best frame" is an honest third answer.

### Research: the friend's tool (read on 31 Dec 2026, code and pictures; MIT)
**Take over (the idea, written new in Gravity's own code):**
- four stagings: giant against tiny; a head that fills half the frame; everything grey except one thing; strips side by side for "1 against N";
- `*word*` inside a line takes the second colour; a text shrinks until it fits its box; the outline is part of the measured width;
- free fonts in the repo (Open Font License; keep each licence text). Gravity uses a Windows font by path and falls back to a plain one elsewhere;
- a vertical version is its own layout, never a crop;
- "close see-through holes" in a cut-out (robes, a cape);
- a page with layers and a live look at phone size;
- the kinds of hook with "the number or quote must be in the video" (Gravity's titles check does that already: use it for the words too).

**Leave out:** a glowing outline around every figure and a flat red or purple ground (rules 13 and 14, the owner's no of 15 Dec); its cut-out model (weaker than Gravity's); ideas and backgrounds from an internet service.
Copying a piece of its code instead of the idea: keep its MIT notice at the top of the file.

### The code today
- `cutout.py` cuts any picture it is given; the skill says "sharpen before using it large" and nothing about the order. On 28 Dec the character was sharpened first and cut afterwards: the hair was lost. Cut from the original
  frame, most of it stays; cut from a brightened copy, no better (trial sheet: "The evidence").
- `compose.py`, `person()`: `BORDER_REPLICATE` stretches the photo's last row down to the frame's edge; line 211 (`calm`) smooths everything under the mouth, hands too. Measured on the hands: sharpness 377 with it, 493
  without; in the photo itself they were already soft.
- `check.py`: `facts_of` has no fact about cut-outs, blur or streaks; the sheet's size is fixed (960x540, 320x180), the corner rule is YouTube's 16:9 one.
- `words.py`: sizes go by the frame's height and nothing keeps a line inside the frame.
- `model.py` draws at 1280x720 unless told otherwise.

### The evidence
On the owner's computer only: `D:/EditKaro/research/thumbnail-maker/pictures/vertical-2026-12-31/` (the sheets of the channels, `hair-trial.jpg`, `gravity-today-vertical.jpg`), and the thumbnail of 28 Dec:
`D:/EditKaro/upload-28-dec/girlfriend-thumbnail/`.

## The plan

### Phase 1: Gravity makes its own picture (the owner's wish of 31 Dec 2026; it comes first)
What changes: until now a thumbnail was real pictures cut out and laid over each other (`compose.py`), and the picture model drew only places. Now the sources are the model's guide and the whole scene is drawn as one picture.
The trial of 31 Dec: `scene --ref <a frame of the hero> --ref <a frame of the house>` with the words of a new scene gave a usable picture in 43 s (FLUX.2 klein 4B, 4 steps, 1280x720, the card's 4 GB): one light, a pose and a feeling
that were in no frame. The hero's face was near, not exact: fine for a game's drawn artwork, not good enough for a real person.
1. **The scene writer.** The skill's step 2 ends in a written scene for each of the three ideas: who, the pose, the feeling on each face, the one thing that tells the joke, what is behind, where the light comes from, where the
   words will go (kept empty). `knowledge/scene-words.md`: how to word a scene for this model (what worked, what failed), filled from the trials.
2. **`remake`** (new command, `model.py`): the written scene and up to the model's limit of guide pictures -> several tries with different seeds, at a size the card holds; a sheet of the tries; Claude chooses by looking.
   Then `sharpen` to full size. The guide pictures are cropped first so that nothing unwanted is in them (a webcam circle, subtitles, the game's map).
3. **The owner's face, three ways side by side on three scenes** (ask before a download; one heavy job at a time):
   a. the model with his posed photo as a guide picture and the words of the new feeling and clothes;
   b. the head-swap add-on for the same model (research of 30 Dec: MIT, his own face only);
   c. today's `headset` + `blend`: his real head set over the drawn body, his true eyes, nose and mouth put back.
   Measured: is it still him (the face-match model of OpenCV's zoo; the threshold from his own photos against each other), and looked at at full size. The best way becomes the usual one; the others stay as switches.
   None good enough: say so, and research what is (a bigger model with the processor's help, a newer small one, a picture service he starts himself with a prompt Gravity writes: his handmade thumbnail of 28 Dec was made that way).
   Never promise more than the trial showed.
4. **Real actors:** rule 15 stays: a film's real people are real stills, laid in as today (with the guards of phase 2). Game and cartoon characters may be drawn new from their frames.
4a. **The likeness check** (his words of 31 Dec 2026; a gate, not a hint). For every known character in a thumbnail (a game's hero, later his own face):
   - **the guide pictures:** official in-game pictures from the game's maker (character pictures, official screenshots), found online and kept by game in the research folder on D; never frames of his stream. The drawn key art
     of a loading screen is not how the game looks: the look while playing decides (realistic, anime, pixel: whatever the game is);
   - **a number from code:** the face in the thumbnail against the official pictures (the face-match model of OpenCV's zoo; the threshold from the official pictures against each other, and against other characters of
     the same game as the "not him" side). Under the threshold: the try is dropped;
   - **a blind look:** a fresh helper gets only the thumbnail's face beside the official picture (no name, no hint which is which) and answers "the same person? how sure, 0 to 100", and names the game's look it sees.
     Under 95: the try is dropped. Both must pass; the sheet `likeness.jpg` and the numbers stay in the thumbnail's folder, and the critic gets them;
   - **nothing passes:** Gravity says so in one line and takes the next way (another official picture whose feeling fits, the character's real in-game picture laid in and blended, or a stronger model: asked first).
   The trials of 31 Dec 2026 (FLUX.2 klein 4B, 4 and 8 steps, one or two guide pictures, seven wordings): the clothes, the hair and the game's look are kept, the face is not: a new feeling on the face gave a stranger every
   time (drawn artwork as guide: a cartoon man; in-game pictures as guide: a soft lookalike, about 60 of 100). Describing the face in words made it worse ("stubble" became a beard): say what changes, never what he looks like.
   So on this card a character's face must come from a real official picture until a stronger way is found; the scene around him is drawn new.
5. **The three versions:** with his face, without it, and an experiment Gravity chooses (a format, a trend, a joke drawn as a real thing). `"versions"` in settings: `["without-face", "with-face", "experiment"]`; "trend" stays a
   kind of experiment. No face photos yet: three without his face.
6. **Its own rating:** every thumbnail gets a number out of 10 and what is weak, from the blind critic, never from the maker; the critic gets the owner's handmade thumbnail of 28 Dec as the mark for a 9.
7. **Proof:** the thumbnail of 28 Dec again, beside his handmade one; three for the newest gaming video. The words by code, as today.

### Phase 2: no broken faces (for what is still laid in: a film's real stills, and anything he asks to be used as it is)
1. **Cut first, enlarge after.** `cut` warns when a picture looks enlarged; `sharpen` takes a cut-out and enlarges picture and shape together. The skill says the order.
2. **Two ways to cut, compared:** the general weights and the portrait or matting weights of the same model (MIT; research of 30 Dec). Ask before the download. Three photos of him and two game frames; keep what wins.
3. **Guards** (`guards.py`, setting `"guards": true`), before the build and on the result:
   - blur: sharpness of the face and of each hand against the rest of the photo; too soft = another photo;
   - the head: does the shape stay closed and round over the forehead line? A bite out of it, or a picture whose hair is as dark as its ground, is named;
   - the photo ends before the frame does: never stretch; move, enlarge, or let the frame's edge cut the body;
   - a face darker than the ground behind it.
   Measured on the thumbnail of 28 Dec (must be caught) and on the film thumbnails of 24 Dec (must pass).
4. **The smoothing leaves hands alone** and is off for a photo that is soft already.
5. **The critic:** a cut head and a blurred face are a "must", and it gets a large crop of every face beside the sheet.
6. **One real thumbnail with a film's stills** (the film review's, made again). Look at it at full size and at phone size.

### Phase 3: vertical covers
1. `"shape": "vertical"` in a recipe: 1080x1920 in the recipe's parts, saved at 2160x3840 as a JPG.
2. Every place that thinks in 16:9 asks the shape: sizes by the shorter side, a line of words that would leave the frame gets smaller, the check's sheet (grid of a channel page at 3:4, search at 9:16, 1:1), the safe part
   (y 420 to 1500), no corner rule.
3. Two recipes (A and B above) and "the best frame": the sharpest frame with the strongest feeling from a clip.
4. The skill: "a cover for this Short / Reel"; input is a finished clip (ClipKaro's folder) or an edit; it says how to put it into PostKaro (Upload image) and that Instagram takes only a frame.
5. `knowledge/vertical.md`: the table above, the habits, how little is proven.
6. Two real covers from his own clips.

### Phase 4: new layouts, fonts, the page
1. The four stagings as recipes with two new layer kinds at most: `grey` (all but one layer) and `strips`.
2. `*word*` colour, `fit`, the fonts with their licences; `"font"` in settings still wins.
3. The page (`python run.py page <recipe>`): a small local page, a fixed key in the address as on EditKaro's watch page. Drag, size, mirror, words, brightness; the phone-size picture beside it; "Save" writes the recipe
   and builds. The page shows quick low-size builds of the real builder, so that what he sees is what he gets. Keyboard as in an editor, icons, few buttons.

## Tests
- `tests/test_gravity.py` and a new `tests/test_guards.py`: made-up pictures (a drawn head with a bite, a blurred square, a photo that ends early), words that would run out of a vertical frame, every crop's safe part.
- Old recipes build byte for byte the same with `"guards": false` and no shape.
- Real pictures: only on his computer, on copies.

## Docs to update
README (what it does), `docs/usage.md`, `docs/recipes.md`, `docs/installation.md` (fonts, second weights), `knowledge/lessons.md` (28 Dec: his verdict, in his words), `knowledge/designer-rules.md` (a rule only with his yes), the skill, the critic, CHANGELOG.

## Cost and risk
- **Risk of phase 1:** the small model changes faces. A drawn game hero may look a little different from the game; for the owner himself only the trial of step 3 can say.
- One window a phase. Heavy jobs: the cut-out (about a minute, processor) and the picture model (graphics card): never beside a stream edit.
- The head guard can be wrong with caps, helmets and long hair: then it asks the critic instead of stopping.
- Without the face bank his face stays a talking face. The phase can still be built and tested.

## Changes while building
