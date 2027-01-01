# Spec GR-002: thumbnails at a designer's level: the real face with the right feeling, checked before he sees it; then covers for vertical videos and a page to finish by hand

- **Written:** 2026-12-31
- **Research last checked:** 2026-12-31
- **Code:** Gravity (its local branch `main`, which goes to GitHub as `develop`; 0.3.0, b575f02)

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.
This repo is public: the friend's tool, the channels and the tools that are only candidates are named in `private/sources.md` (on the owner's computer).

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

**Leave out:** a glowing outline around every figure and a flat red or purple ground (rules 13 and 14, the owner's no of 15 Dec; changed for Shorts covers on 1 Jan 2027, see phase 6); its cut-out model (weaker than Gravity's); ideas and backgrounds from an internet service.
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

The order was turned around on 31 Dec 2026 at the owner's word ("there is no meaning of just generating random thumbnail ... let's first research on that and make a solid foolproof plan"): first a trial by numbers, then the
build of what won. The report he read: `D:/EditKaro/research/thumbnail-maker/REPORT-2026-12-31-what-gravity-lacks.md`; the tool research with every source: `local-models-2026-12-31.md` beside it (both on his computer).

### What the trials of 31 Dec 2026 showed (so nobody tries them again)
About 40 pictures for one gaming video, the picture model of 0.3.0 (4 and 8 steps, one or two guide pictures, seven wordings):
- **A place, an event, a body in a new pose:** good and realistic in 45 s. A guide picture of the place keeps the place.
- **A known face: no.** The game's drawn key art as guide gave a cartoon stranger (he: "anime art style or cartoon ... thumbnail should express the game itself"); in-game pictures gave a soft lookalike.
  "Change only his expression" on an official picture gave another man. Describing the face in words made it worse ("stubble" became a beard): say what changes, never what he looks like.
- **The measure** (the face-match model of OpenCV's zoo, cosine): official pictures of one hero among themselves 0.78 to 0.81 (0.62 to 0.67 for a small tilted one); another character 0.36 to 0.38; the cartoon tries 0.22 to
  0.36; the lookalikes 0.60 to 0.79; the real head set on a drawn body 0.92 to 0.95. A soft repaint over the finished picture: at strength 0.10 nothing changes, at 0.16 the face falls to 0.72, at 0.25 to 0.60. So no
  repaint goes over a face.
- **What worked:** the scene drawn without people; the same scene again with a stand-in whose head faces as the official picture does (hands on the head are fine); the official head set on (`headset`), with four changes
  tried in a copy of the code: the shirt taken out of the head's cut-out by colour; a softer and higher fade at the jaw and at the sides; where the drawn body's fingers lie on the hair they stay in front of it; less
  colour change for a small head in coloured light (it turned blue). Then 4 times bigger, words by code.
- **A strict blind critic** gave the three 5, 5.5 and 4 of 10: the face sits like a mask (a line at the jaw, flat light), the mouth is shut where the pose shouts, the place was not the game's place, a bill without its
  number, a head too small for a phone, a sign whose joke is its smallest line. It was "about 95 %" sure of the face. The owner: "All three are bad."

### Phase 1: the trial night (numbers decide; nothing is built into Gravity yet)
One window, opened in the Gravity folder. Everything in a trial folder on D; a tool is downloaded only after the owner's yes to its size and licence; one heavy job at a time.
1. **`alike`** first (it is the ruler for everything after): `python run.py alike <official pictures> <picture>`: the biggest face of each picture against the official set; the pass mark comes from the official pictures
   against each other, the "not him" side from other characters of the same game. A sheet side by side. Tests on made-up faces.
2. **The test set, the same for every trial:** two game characters (five official in-game pictures each) and, when his posed photos are there, the owner (five photos). For each: "mouth open in shock", "brows up, eyes wide",
   "a smirk", "head turned a little to the side".
3. **Trial A, the face mover** (named in `private/sources.md`; free licence for code and weights once its face finder is one with a free licence too: check that first, it decides whether the trial may run).
   Does it run on 4 GB, or on the processor in bearable time? For each face and feeling: the likeness number, the time, the picture. Pass: 95 of 100 by the gate and it looks alive, not bent.
   Also tried: a game face (not a photo), a small face, a face with a hand near it.
4. **Trial B, the quality lift,** two ways: a restoring model that the picture program already in use can run (free licence), and "fine detail only": the enhanced copy's fine texture laid over the original's shapes.
   Pass: the likeness stays within the official pictures' own spread, and the skin looks better at full size.
5. **Trial C, only if A fails:** the newer small picture model with guide pictures (several GB; ask first), the same test set.
6. **The result:** `trial-report.md` in the trial folder: one table (way, likeness, seconds, picture, "use it" / "no"), what failed and why, and the way recommended for phase 2. Nothing passes: say so in the first line, and
   name what is left (many real faces instead of a moved one; a picture service as his own step, with its price).

### Phase 2: the real face with the right feeling (what won becomes Gravity)
1. **The gate** (`alike` + a blind helper who gets only the two faces, no name, and answers "the same person? how sure, 0 to 100"). Both must pass; under 95 the try is dropped. Every known character in the picture gets
   its sheet (`likeness-<who>.jpg`); the critic gets them.
2. **`faces --game "<game>" "<character>"`:** official in-game pictures from the game maker's pages and the game's own picture pages, kept by game on D, each with its feeling (code: mouth open, brows, where it looks) and
   its size. The look while playing decides; drawn key art is marked and never a face guide. `--place "<place>"`: the real place the same way. Never a frame of his stream.
3. **The feeling for the idea:** the scene writer asks for a feeling; `faces` gives the real picture that has it; none: the mover makes it from the nearest one, behind the gate; never redrawn.
4. **`headset` with the four changes above as its normal way,** and the head lit like the body: the side toward the scene's light brighter and in its colour, the same grain and sharpness as the drawn body. The stand-in
   is drawn with its head as in the chosen picture, and the same size.
5. **The scene writer** (the skill's step 2): one sentence of the idea; who, the pose, the feeling on each face; the one thing that tells the story and what must be readable on it (a number); what is behind (with the
   place's guide picture); where the words go. `knowledge/scene-words.md` holds what worked and what failed.
6. **The quality step** that won, behind the gate.
7. **The critic** gets what the video is about (the title and two sentences) and answers one more question first: does this thumbnail suit this video, and is its promise kept? Its mark for "a professional channel would
   upload it" is 9; `"min_score": 9.5` in settings: under it Gravity fixes what the critic named and builds again (`"max_fix_rounds": 3`); still under: one plain message with the best number reached and what is
   missing, and nothing is shown unless he asks. The critic never gets the maker's reasons.
8. **Real actors:** a film's real people are real stills, laid in with the guards of phase 3.
9. **Three versions,** three ideas: with his face, without it, an experiment. No face photos yet: three without. After each video the YouTube test's result is asked for once and written into `knowledge/lessons.md`.
10. **Proof:** the thumbnail of 28 Dec again, beside his handmade one; three for the newest gaming video that pass the mark.

### Phase 3: no broken faces (for everything that is laid in: a real head, a film's real stills, anything he asks to be used as it is)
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

### Phase 4: vertical covers
1. `"shape": "vertical"` in a recipe: 1080x1920 in the recipe's parts, saved at 2160x3840 as a JPG.
2. Every place that thinks in 16:9 asks the shape: sizes by the shorter side, a line of words that would leave the frame gets smaller, the check's sheet (grid of a channel page at 3:4, search at 9:16, 1:1), the safe part
   (y 420 to 1500), no corner rule.
3. Two recipes (A and B above) and "the best frame": the sharpest frame with the strongest feeling from a clip.
4. The skill: "a cover for this Short / Reel"; input is a finished clip (ClipKaro's folder) or an edit; it says how to put it into PostKaro (Upload image) and that Instagram takes only a frame.
5. `knowledge/vertical.md`: the table above, the habits, how little is proven.
6. Two real covers from his own clips.

### Phase 5: new layouts, fonts, the page
1. The four stagings as recipes with two new layer kinds at most: `grey` (all but one layer) and `strips`.
2. `*word*` colour, `fit`, the fonts with their licences; `"font"` in settings still wins.
3. The page (`python run.py page <recipe>`): a small local page, a fixed key in the address as on EditKaro's watch page. Drag, size, mirror, words, brightness; the phone-size picture beside it; "Save" writes the recipe
   and builds. The page shows quick low-size builds of the real builder, so that what he sees is what he gets. Keyboard as in an editor, icons, few buttons.

## Tests
- `tests/test_gravity.py`, a new `tests/test_alike.py` (made-up faces: the same face twice, a second face, a face repainted) and `tests/test_guards.py` (a drawn head with a bite, a blurred square, a photo that ends early),
  words that would run out of a vertical frame, every crop's safe part.
- Old recipes build byte for byte the same with every new switch off.
- Real pictures: only on his computer, on copies. The tests never fetch from the internet.

## Docs to update
README (what it does, honestly: what it cannot do yet), `docs/usage.md`, `docs/recipes.md`, `docs/installation.md` (what a trial added), `docs/research.md` (the trials' numbers), `knowledge/lessons.md` (his verdicts of
31 Dec, in his words), `knowledge/designer-rules.md` (rule 15 and 16 say "never drawn": now also "never repainted"; a rule only with his yes), the skill, the critic (the 9.5 mark, the fit to the video), CHANGELOG.

## Cost and risk
- **The risk of phase 1 is that nothing passes.** Then phase 2 is built on real faces alone (many official pictures, his posed photos with every feeling), and the report says so. It is still better than today.
- A face mover bends a face; with a strong setting it looks rubbery. The gate measures "the same person", not "alive": the look at full size decides the second.
- Licences: only tools whose code AND weights may be used by a channel that earns money. Checked before a download, written into `docs/research.md`.
- One window a phase. Heavy jobs (the picture model, a trial tool: the graphics card; the cut-out: the processor) never beside a stream edit.
- The head guard can be wrong with caps, helmets and long hair: then it asks the critic instead of stopping.
- Without his posed photos his own face cannot be tried. Phases 1 and 2 can still be built and proven on game characters.

## Changes while building

**Phase 1 (31 Dec 2026, [trial-report.md](trial-report.md)):**
- The face mover got its feelings from a neutral stranger drawn by Gravity's own picture model (the difference between calm and the feeling), not from sliders or somebody's photos: stronger, and free of rights.
- The gate has two numbers: to the picture a face was made from, and to the other real pictures. A strong feeling lowers the second one in real people too, so it says "look twice" instead of stopping.
- The quality lift that won is used as "fine detail only": its fine texture over the original's shapes.
- Trial C was not needed.

**Phase 2 (31 Dec 2026):**
- **A moved face is never its own witness.** The gate first measured a finished thumbnail against the moved head and said 0.90. Measured to the real picture it was made from it is 0.79. Now every made picture remembers its first real
  picture, and the gate always goes back to it.
- **Where the likeness goes:** moved and turned 0.86, enlarged 0.85, set into the scene 0.79 (0.82 without the light), finished 0.79. The light costs about 0.02. So: turn a head only as far as needed.
- **"Looks like rubber" is measured against the same head calmly turned,** not against the start picture: a turned head was called rubber by mistake.
- **The quality lift** drops a head only when it falls by more than 0.05; from 0.02 it says "look". At 0.03 good heads were dropped.
- **The light on the head** uses the soft light only (nine soft shapes on an egg). It follows side, strength and colour. It cannot make a hard shadow: that is written into the words for the scene ("evening, haze").
- **Hands on the hair needed more than a switch.** The first real scene showed skin spots in the hair, hair beyond the hands, a covered sleeve and a cheek cut out as "shirt". A hand must now come from outside the head, its sleeve comes
  along, and the hair ends behind it.
- **The drawn head and the real one often look different ways.** The program says by how many degrees and names the command.
- **A film's actor is refused by the head-setter too,** not only by the mover.
- **The soft redraw over the whole picture stays, with a warning.** It is no longer in the recommended way: it changes a known face.
- **Rounds of the critic are counted by the thumbnail's file name.** Keep the name while fixing.

**Phase 3 (1 Jan 2027):**
- **Blur is measured in four directions, and the softest counts.** The usual measures did not find a hand that waved: it is sharp along its way and soft across it.
- **The finished picture decides, not the photo alone.** A still that is soft in the photo but clear in the result is a question, not a stop.
- **"Enlarged already" cannot be measured for sure.** Three things say it: the written-down origin, a smaller file beside it, or no fine detail at all.
- **The usual way to cut is "auto"** (one look, a closer look only when the head guard finds a dent), instead of one winner.
- **A whole head can still look broken** (the critic's first round): the hero's own short hair ended in a square corner, seen only because a dark still stood before something bright. New question, never a stop. Measured on 39 cut-outs: 32
  of 35 good heads lie between 29 and 56 degrees, three get a needless question, none is stopped; really cut heads 91. What mended the picture was not another cut but the light: the dark side of the head goes into a dark part of the ground.
- Not in the plan: the memory of the cut-out, one big model at a time on the whole computer, the true skin after enlarging, and `guard <photo>` before a photo is used.

**Phase 4 (1 Jan 2027):**
- **The frames come from the clip's copy without captions.** Else half a sentence stands on the cover.
- **A clip is too narrow for a cut-out:** the shoulders ended at the clip's edges, and the guard stopped the first film cover. New: the same moment uncut from the recording (`--wide`).
- **The face is measured by the width** (30 % or more), not by the height. No length sits on a cover, so no corner rule.
- **One cover for a clip, not three:** no platform tests covers against each other, so a cover is not asked about later as thumbnails are.
- The critic has a part "A cover", with one more must: a word or a piece of the main face cut off at 3:4, 4:5 or as a square.
- A channel's page of short videos gives its covers, so the check has real neighbours.

**What had to be done first after the four marks (all five built the same night, see below):**
1. **One light for the whole picture.** A real head or person keeps its shape but must get the light of the place: a warm edge only on the side that faces the sun, the other side darker. The soft light of phase 2 does not do this, and it is
   used for heads only, not for a whole person.
2. **One grain and one colour finish over everything,** as the last step of every build, and coloured speckles taken out of dark stills first.
3. **One ground.** Two backgrounds are never faded into each other: the thing above keeps its own ground, continued downwards.
4. **Air between words, heads and things** as a measured line in the check (40 dots at full size), as well as the shadow of words that must fade out before its layer ends.
5. **Which frame of the owner:** eyes to the viewer or to the thing the picture is about, a clear feeling, no screen mirrored in the glasses. The sheet of best frames should say this beside each frame.

**It looks like one photo (1 Jan 2027, 0.7.0):**
- **The light of the place is left out more often than planned.** Lamps above a person have no side: then nothing is done, and the designer may name weak numbers himself (the gaming cover does).
- **A real actor from a real still gets only the darker side,** no edge of light. An unknown face counts as an actor.
- **Grain is only added, never smoothed away.** A very grainy still stays the grainiest part; the coloured dots, which gave it away, are gone.
- **The ground is the picture itself, turned over, softer and darker the further down.** What a crop left away below is used first.
- **Faces for the air lines are looked for in the source pictures,** not in the finished one: there a cloud was taken for a face and a masked face was missed. One false alarm is known (a mask's chin).
- **"Calm eyes" is measured without the brows:** a nod moves them as much as a feeling does.
- Not in the plan: a light layer can take a small lamp spot away.
- **Still open:** the sheet of best frames does not know which hands are blurred (only `guard` and `build` say it, after the picture was chosen); a look upward past the camera is not always seen.
- **The mark:** 9.5 was never held against real thumbnails before. Test and numbers: the task page. Until he decides, 9.5 stays.

**Phase 5 (1 Jan 2027, 0.8.0):**
- **No drawing in the browser.** A browser's own preview would show another shadow and another edge of light than the saved picture. The builder itself became quick instead: it remembers the picture up to every layer and builds only from
  the one that changed.
- **Two sizes:** a quick one after each step (640 wide), a sharper one when the hand rests (1280). The grain is left out in both: it is finer than their dots.
- **Lights go with their piece.** The recipes lay small pools of light on a face; when the face moves, they move too. They cannot be chosen by themselves.
- **Two things have a control although "no button for what a key does" holds:** lighter or darker (no key says how much) and a new line of words.
- **`fit` got a box** (a width, or a width and a height) besides yes and no. Words never get larger by it.
- **A blurred hand is told in two steps** on the sheet, "hand blurred" and "hand soft": near the mark the eye was not sure either. Fingertips at the frame's edge are not seen.
- **Fonts:** three free ones with Hindi and English letters were found (Open Font License, 0.3 to 2.2 MB). A font alone is not enough: Hindi letters join and change places, which needs one more small free library. One yes for both.

## Phase 6: real covers as the model, and the glow (1 Jan 2027, built the same day)

**What was wrong.** The sheets of 31 Dec were read as "what channels put out". 63 of the 70 vertical covers are frames the platform took by itself. Two things rest on them: the neighbours in `check` and on the page, and the
finding "the best frame is an honest third answer". The no to the glow came from his word about his own cut-out in a realistic thumbnail (15 Dec) and was wrongly stretched over every kind of picture.

**What the friend's tool does** (looked at again): 5 of its 6 example covers have the glow. Always one figure, a ground of one colour with rays or haze, the glow in that colour (two soft shadows of the cut-out: a narrow strong one and
a wide weak one). On the seven designed covers of a big gaming channel: a narrow coloured light on the edges, stronger on the side of the light, no even line.

**Build**
- `covers/` of a channel gets a `designed.json`: which pictures are designed (words that are not captions, a cut-out, a built ground). A helper looks at the sheet once; only those are neighbours and examples. No designed ones = the check
  says so and shows none, never a snapshot.
- A layer's `"glow"`: colour (`"ground"` = taken from the picture under it), width, strength; drawn from the cut-out's own alpha, under the figure. Off when it isn't named, so every recipe builds dot for dot as before.
- A ground for it: one colour with depth (rays, haze), two covers in `recipes/`.
- Where it may stand: one figure, a simple ground, a cover. In a scene built as one photo (`"one"`) the build refuses both together in one sentence.
- The critic's page: a glow that belongs to a graphic cover is no fault; a white edge, or a glow in a realistic scene, stays one.
- Rule 14 and "Never" in `designer-rules.md` get the exception (his yes to this phase is his yes to that sentence).
- The page: one slider for it.

**Way back:** leave `"glow"` out; `"designed_only": false` shows every collected cover again.

**Changes while building (phase 6):**
- **Code does not decide what is designed.** A frame can carry a caption, a designed cover can be one photo with a word. Somebody looks at the numbered sheets and names the numbers (`channel <folder> --designed 2 5 6`).
- **The large channels were the wrong place to look:** about 100 of them make nearly no covers. Most designed ones came from smaller channels, found through search pages. At most 10 covers of one channel.
- **The ground is a backdrop with a `"colour"`,** no new kind of layer, so everything that works on a background works on it.
- **The glow is two lights,** a narrow strong one and a wide weak one: one alone looks like a hard line or like fog.
- **Refused:** white and grey, and a glow together with the light or the finish of "one picture" (a place's light comes from one side, a glow from all).
- **The check has one line more** when a glow is used on a thumbnail or around more than one figure: it looks cheap there.
- **The page hides its yellow frame while a slider is held:** it lay exactly on the edge where the glow is.
- **The film cover has no glow.** Films hardly do it; their habit is two stills with a band of words.
