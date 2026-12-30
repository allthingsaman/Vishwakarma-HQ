# Spec GR-001: A thumbnail, titles and a description that earn the click

- **Written:** 2026-12-23 (rewritten the same night: the picture is made on his computer, the thumbnail comes first)
- **Research last checked:** 2026-12-30 (all phases: the report [GR-001-step0](../../../../research-2026-12-30/GR-001-step0.md);
  phase 4: YouTube's help pages and the two newest studies read a second time)
- **Code:** Gravity's own repo since 24 Dec 2026 (planned at first as a part of EditKaro: read "Changes while
  building" at the end before the plan)

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

Five phases (phase 2 may need two windows), one fresh window each, opened inside the EditKaro folder ("Build EK-015, phase N"). This repo is public:
other creators', designers' and tool makers' names are not in this spec. Channels are channel-1 to channel-7 and
studies are study A to D; their names and links are in `private/sources.md` in this folder (on the owner's computer
only), and the reference channels' links go to EditKaro's `styles/<niche>/sources.json` (local only), as for the
style card.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   picture models and what the owner's plan gives, YouTube's test and its dynamic thumbnails, the studies.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know

### Research (all read on 23 Dec 2026)

**1. What the admired thumbnails do (looked at directly, not read about).** The 24 most-watched of the last 80
uploads of channel-1 (Hindi movie explainers, 0.2-3 M views each) and 12 from three big Hindi gaming channels
(5-44 M views each), on contact sheets.

| | Movies / entertainment (channel-1) | Gaming (channels 2-4) |
|---|---|---|
| The idea | One "scene that never happened", understood in a second: the host's hands around a globe; the host crying behind the film's poster; a villain's metal hand on an actor's throat | The host placed inside the game's world at a story moment: beside a supercar chased by police; in a hospital bed with a countdown and the game's box |
| The host | In 7 of 24. When there, he acts in the scene (hands over a planet, holding the poster), the face 40-70 % of the height, with a strong posed feeling (crying, shock) | In every one: the right third, smiling or shocked; or made into a character of the game |
| Other faces | Film characters or actors very big, often changed (tears, blood, green light) | Game characters, full body, in action |
| Colour | Dark, cinematic; one colour rules (red, green or blue), a light edge on faces | Bright daylight, saturated, many colours |
| Words | 0-3. Heavy yellow letters on black bars, a little tilted ("LEAK", "DONE", a two-word question); never the title again | Either none, or a top band of 3-4 words in three colours with the episode number big at the bottom left |
| Repeats | A small channel mark bottom left; one fixed design for reviews (the host holding a "MOVIE REVIEW" poster) | The game's logo top left; the same face position every time |
| Titles | Median 40 characters; the film first, then the angle; English or Hinglish in Latin letters; some very short (two words and a question mark) | "I + what happened \| GAME GAMEPLAY #n" in capitals; or a sentence with one or two capital words |

None is a photo with the title written on it. Each needs an idea first, then a picture made for that idea: that is
why the cut-out-and-glow thumbnail of 15 Dec looked amateur. The two designers' pictures could not be opened by a
program (Instagram gives only the words; see "Still unknown"). The words say: one calls himself an "AI thumbnail
designer" and describes his way as a sketch, then AI, then finishing by hand ("around 10 % of the work"), with face
consistency his weak point; the other mostly remakes gaming thumbnails with AI. So the road here (an idea, a sketch,
a picture model, words and checks by code) is the road they take.

**What the designers' own posts show** (their 6 and 8 newest posts, pictures included, read on 23 Dec through
Instagram's own interface for programs with the Instagram login the owner's PostKaro already holds; see "The
designers' posts" below):
- **Designer 1 posts his sketch above the finished thumbnail.** The sketch is a few outlines in one colour per
  figure, a cross on each face for where it looks, and short notes: the prop ("gold crown, throne"), the light
  ("golden glow", "glow on the subject's edges", "eye glow"), movement ("motion blur" on a hand), the feeling
  ("expression: scared"), the background ("boring stadium": simple on purpose), and what he fixes by hand afterwards.
- **Three layers of depth, nearly every time:** something very near the camera (an open hand reaching out, a fist, a
  weapon), then the face, then a soft simple background.
- **His words sit in a rounded bar** (yellow with black letters, or black with bright green), at a slight tilt.
- **Designer 2 builds the scene first with empty faces:** every figure has a smooth blank head with a cross, in its
  clothes, pose, light and props; only then the real faces go on, with their expressions. He also turns a comic-style
  drawing of the scene into a realistic one. His hosts stand in the middle between the game's characters, hands
  toward the camera, as through a wide lens.

**The bigger look (the same night, with his yes): the newest 40 posts of each designer and channel-7.**
- **Designer 1, 40 of 40 posts are a sketch above the finished thumbnail.** Beside every part of the sketch he
  writes who makes it: "AI" (the scene, bodies, clothes, hands, the background), "face RT" (the real face, retouched
  by hand), "title", "motion blur hand". What repeats:
  - one scene where two things touch each other (a hand around a neck, a tiny figure held in a giant palm, a puppet
    on strings, a face under a boot), never separate pictures side by side;
  - one or two people; for a topic with many people, a row of five heads, the middle one biggest, one gesture for all;
  - a prop that tells the story (popcorn on fire in a burning cinema, a torn wedding card, a toy car in a giant hand);
  - 0 to 3 words in a box, top right or bottom, giving the feeling ("It's over...", "No mercy"), never the title;
  - one background colour, the opposite of the subject's colour;
  - his most liked posts (over 10,000 likes each): one face, one prop, 2-3 words.
  - a masked or suited character fills a third to half of the picture; a mask is not a real person's face.
- **Designer 2 shows the picture model's output beside the finished thumbnail:** the whole scene with a blank head
  (smooth skin, a thin cross; hair and beard already right), then the real face set in. Faces fill 50-70 % of the
  height; a coloured light on the edge of the face; one badge or logo as the only extra.
- **Channel-7** (a big Hindi gaming and live-stream channel; the 24 most-watched of its newest 60): his face on the
  right, as tall as the picture, always a strong expression; ONE other thing on the left (a person in a white rounded
  frame, or the game's scene); 2-4 words bottom left, white plus one colour; one emoji; the game's logo. About a
  third are an invented scene with his real face in it: the designers' recipe.
- **His own first number:** a film-review thumbnail put together from nine separate pieces with seven groups of
  words got 2.6 % of 235 impressions in its first hours. Too few to judge, and exactly what the above says not to do.

What this gives the plan: every idea is written as one scene in three layers (step 11); the picture is made in
two steps, the scene with a stand-in face and then the real face on it (step 6), which is the designers' own answer
to "the face changes".

**The tech and gaming channels he named** (channel-5 and channel-6, one creator; 12 most-watched thumbnails each,
looked at directly): the host is in every one.
- Tech: he holds the product toward the camera with both hands, so it is as big as his face; a posed face (shock,
  one eyebrow up, hands on his head); a clean studio background in one soft colour; 1-2 huge words with a question
  mark in a heavy white slanted font with one coloured word ("BETTER?", "FREE AI?"), sometimes behind his head;
  price tags and small labels with thin arrows.
- Gaming: his face at one side, 40-50 % of the height, over the game's own art with its official logo; labels made
  like chat comments (a red name tag over a white box with a short Hinglish line); an episode number in a corner;
  some with no words but the logo.

So his "my face only when the idea needs it" meets niches where the face nearly always wins: the idea step says for
each idea whether he is in it and why, and the card's numbers are shown beside it.

**The layouts seen** (a second look at 6 recent thumbnails each of 14 more Indian and anime channels); the analyst's
fixed list in phase 2 starts from these:
1. a "what if" story moment (1-2 character faces in an invented scene, one colour, no words);
2. one giant word on a strip over a scene (news, a death, a leak);
3. the host holds the poster (reviews: a banner, his verdict face);
4. the host as an actor in the scene (his hands on a thing from the film);
5. a scene with the host's reaction in a corner and a two-line Hinglish box (daily film news);
6. a torn-paper collage of 3-5 stills with a tilted banner (gossip about several films);
7. two faces against each other, or a split (comparisons);
8. a grid of 4 raw screenshots (leaks);
9. a film-like frame with a made-up subtitle line;
10. a series design (a top strip with the game's logo and a title, the episode number bottom left, the host in a
    corner, a bright scene);
11. the host inside the game's world, no words (story games, horror);
12. a reaction face with a circle or an arrow and a 1-2 word label;
13. a made-up screen (a store page, a chat) with a face;
14. one character with 1-3 giant words (anime reactions);
15. the host with outlined characters, name tags and a two-line title below (Hindi anime chapters).

**2. What the numbers say** (all correlations from tool makers; each says so itself).
- Short titles: 30 characters or fewer got about 60 % more views, about 70 characters the fewest, 5 words the best
  (study A, about 300,000 videos of 2025);
  30-50 characters the steadiest, under 30 best in gaming and entertainment
  (study B, 18,080 channels).
- Words on the thumbnail: 84 % have them, and those got about 19 % fewer views; best is none, or under 10 characters
  (study A).
- Faces: on 69 % of 500 breakout videos, 80 % of the top 50, about a third of the frame
  (study C, June 2026); but across 11,223 covers of big channels
  the best and the rest hardly differ (72 % against 70 %), and in gaming only 47 % show a face; a shocked face is on
  1 in 10 (1 in 4 in gaming); channels over 2 M subscribers more often use no words (32 % against 19 %) and fewer
  arrows (study D, Sept 2026).
  So "always a shocked face" is not a rule: the niche card decides.
- In India 87 % of YouTube time is on phones
  ([report](https://bestmediainfo.com/insights/socials-new-prime-time-is-tv-youtube-ctv-time-up-219-in-india-10445366)):
  phone size first.
- Negative framing about 22 % more views than positive (study A); questions 0.82 times the average, weak in gaming
  (study C's makers, 4 M uploads of 2026); capitals help in gaming
  and entertainment; numbers help only as a clear promise (study B).
- Script: 0 of about 330 recent titles on 11 big Indian channels used Devanagari. Seen, not measured reach.
- YouTube's own advice: accurate, short, the most important words first, "limit ALL CAPS and emoji", the title and
  the thumbnail "work together to tell a story"
  ([help](https://support.google.com/youtube/answer/12340300?hl=en)).
- Half of all channels have a click rate between 2 % and 10 %; a click rate alone misleads (few impressions look
  better; clickbait with weak watch time is shown less) ([help](https://support.google.com/youtube/answer/7628154?hl=en)).

**3. YouTube itself.**
- **Test & compare:** up to 3 thumbnails, 3 titles, or both, on a long video; the winner by share of watch time, not
  clicks; a few days to 2 weeks; desktop Studio only, needs "advanced features"; any thumbnail under 1280 x 720 makes
  all of them 480p; near-identical ones take longer; no way to start it from a program
  ([help](https://support.google.com/youtube/answer/16391400?hl=en)).
- **Dynamic thumbnails** (rolling out from 9 Dec 2026): 2-3 thumbnails stay live and different viewers see different
  ones ([report](https://9to5google.com/2026/12/10/youtube-dynamic-thumbnails-rolling-out/)). Three truly different
  ones (say: led by him, by the character, by a word) serve both this and the test.
- **Blood and gore meant to shock** in a thumbnail can get the video age-restricted; a thumbnail that shows what the
  video doesn't have can be removed ([help](https://support.google.com/youtube/answer/9229980?hl=en)). The admired
  look uses blood often: a warning in the checks (phase 4), he decides.
- **Limits:** title 100 characters, no `<` `>`; description 5,000; tags "play a minimal role"
  ([help](https://support.google.com/youtube/answer/146402?hl=en)); more than 60 hashtags and all are ignored, up to
  3 show by the title ([help](https://support.google.com/youtube/answer/6390658?hl=en)); chapters: first at 0:00, at
  least 3, each 10 s or more (already in `post`). Thumbnail: 16:9, at least 640 wide, 3840 x 2160 recommended, up to
  50 MB since September 2026 ([help](https://support.google.com/youtube/answer/72431?hl=en)).
- **Description:** "search terms are matched with the video and the text in the description"; 1-2 main words in both
  title and description; the first lines describe the video; unique per video
  ([help](https://support.google.com/youtube/answer/12948449?hl=en)). No number is published for how much shows
  before "more". A credit does not make a clip fair use
  ([help](https://support.google.com/youtube/answer/9783148?hl=en)).
- **Clickbait rule (India, 18 Dec 2024):** a title or thumbnail promising what the video doesn't deliver can be
  removed ([Google India](https://blog.google/intl/en-in/products/platforms/strengthening-enforcement-against-egregious-clickbait-on-youtube/)).
- **YouTube's rules for programs** forbid making "new or derived data or metrics" from its numbers and keeping public
  numbers over 30 days ([developer policies](https://developers.google.com/youtube/terms/developer-policies)). The
  study below reads public pages with yt-dlp, as the B-roll search does, and keeps the card, not the numbers. A risk
  to name when this is open-sourced.

**4. Making the picture (tested on his computer on 23 Dec 2026, with his yes).**
- **His computer:** an NVIDIA RTX 3050 Laptop card with 4 GB, 15 GB of memory. The first version of this spec said
  no picture model fits. Wrong since late 2025: small models in compressed files, run by a program that keeps most
  of the model in ordinary memory, do fit.
- **The program:** stable-diffusion.cpp (MIT; release `master-1288` of 22 Dec 2026, the Windows CUDA 12 build with
  its runtime files; [the project](https://github.com/leejet/stable-diffusion.cpp),
  [memory guide](https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/guides/performance.md)). One
  command-line program, nothing to install into EditKaro's Python.
- **Two models, both Apache 2.0:**

  | | Z-Image-Turbo | FLUX.2 klein 4B |
  |---|---|---|
  | Files | `z_image_turbo-Q3_K.gguf` 3.1 GB, `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` 2.5 GB, `ae.safetensors` 0.3 GB | `flux-2-klein-4b-Q4_0.gguf` 2.5 GB, `Qwen3-4B-Q4_K_M.gguf` 2.5 GB, `flux2-vae.safetensors` 0.3 GB |
  | Does | a scene from words; goes over a given picture lightly (`-i`, `--strength`) | a scene from words; changes or continues given pictures (`-r`, one or two) |
  | Steps | 8 | 4 |
  | Measured | 1024 x 576 in 39 s; 1280 x 720 in 59 s; a light pass (strength 0.25) in about 25 s | 1024 x 576 in 17 s; 1280 x 720 with references in about 60 s |
  | Guide | [z_image.md](https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/z_image.md) | [flux2.md](https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/flux2.md) |

  The flags that worked: `--cfg-scale 1.0 --steps 8` (klein: `4`, with references `--sampling-method euler`)
  `--offload-to-cpu --vae-tiling`. Nothing else was stopped; the card had 171 MB in use. Everything: 13 GB in the
  EditKaro material folder (`tools/picture-model/`, on D for him).
- **A blank head works:** "a completely blank, smooth, featureless head with a thin cross" comes out exactly so,
  with hair, body, clothes, prop and light right.
- **His face, the hard part, in the order that worked:**
  1. klein, given a close photo of him, draws a man of his type in the scene (glasses, beard, hair, the expression,
     the scene's light), but not him: he judged it "40 % like me". It is a stand-in, never the result.
  2. His whole head (hair, glasses, ears), cut out cleanly from his own 4K frame, is set over the stand-in: the five
     face points of both (the face finder EditKaro has) give the place, size and turn; 5 % bigger so the stand-in is
     covered; faded out at the jaw so the drawn neck stays; his colours pulled three quarters of the way to the
     stand-in's, and the stand-in's large light and shadow shapes carried onto his face.
  3. Z-Image-Turbo goes over the whole picture at strength 0.25: edges and light melt together, and he stays
     himself. At 0.4 the expression gets stronger but the face starts to change.
  4. His true face (eyes, nose, mouth) from step 2 is set back softly on top (85 %).
  - What failed first: only the inner face pasted with a soft edge (he called it ugly: a cut-out stuck on); a stand-in
    with a turned head against a photo looking straight (two pairs of glasses); a prop in front of the neck gets
    covered by his cut-out. So: the scene is asked for the head direction of the chosen photo, the face bank holds
    three directions, and props stay clear of the head or are masked.
- **The cut-out:** the BiRefNet general model (MIT, 1 GB, ONNX) with EditKaro's own onnxruntime. On the 4 GB card it
  runs out of memory (DirectML): the processor, 20-50 s a picture. The model for blurring his background (made for a
  person on video) loses half of a cloak on a still: not for this.
- **Sharpening:** Real-ESRGAN's small Windows program (BSD), four times bigger in seconds on the card.
- **His expressions are already measured:** `read/face-hands.json` holds happiness, surprise and sadness five times a
  second for every recording; the strongest frames, 8 s apart, came out by code in seconds. They are talking faces,
  milder than a posed one: the face bank is still wanted.
- **Picture makers on the internet, tried with his keys:** one gives a free daily allowance that draws a 1024 x 576
  background without people in 2-6 s, but answers "flagged" when a film still is the reference: a spare for
  backgrounds only (`"thumbnail_spare": true`). Another's picture service ended on 6 Dec 2026. Gemini's free key for
  programs makes no pictures, and its page refuses real public figures; his plan there ends in three months.
- **Words:** the headless Chrome that the moving graphics already use. Roman letters only (his answer); the brand's
  font, else a heavy free one (OFL): Anek Latin, Poppins, Teko, Khand, Baloo 2
  ([list](https://api.fontsource.org/v1/fonts)).
- **Is it still him:** OpenCV's face-match model (SFace, in the OpenCV model zoo EditKaro already downloads from;
  check its licence and threshold when building).
- **No score predicts clicks:** no open model or data exists; the paid tools don't publish how theirs work.
- **Film and game pictures:** the B-roll library's own stills first, then the film database EditKaro already uses
  (its terms speak of non-commercial use and no "derivatives": told to him, his decision is to use them), then the
  researcher's web search for a game's official art.
- **The craft of finishing** (how professionals make a face belong to a scene, the edge light, the grade, the
  letters): studied from designers' own tutorials and articles the same night; phase 2 puts it into
  `docs/knowledge/thumbnail-craft.md` and follows it.

### The code today
- `editkaro/post.py:92` `texts()`: reads Claude's `final/post-texts.json` (`youtube.title`, one title), checks
  lengths, adds chapters and the credits. Nothing about what makes a title good.
- `editkaro/style.py`: reference channels per niche (`--add`, `--list --best` = the most-viewed of the latest 60),
  `styles/<niche>/sources.json` local only. The study reuses the channel list.
- `editkaro/reader.py`, `read/reader.json`: what the video is, its mood, the people and films, the openings. The
  ideas start here.
- `editkaro/gestures.py:197` `expressions()`: his expression five times a second (laugh, big smile); `facecheck.py`:
  YuNet faces. The photo picker reuses both.
- `editkaro/brand.py`, `colours.py`: his fonts and colours. `graphics.py`: pages turned into pictures by a headless
  Chrome (`assets/graphics/*.html`). `boardserver.py`, `firstboard.py`: a page with answer boxes and one Submit.
- `editkaro/youtube.py`: the one way to run yt-dlp. `library.py`: `library.db`, where learning across videos lives.
- `editkaro/card.py`: the one place a step asks for the graphics card (EK-016); `timing`: the stopwatch.
- No thumbnail code. After `final`, Claude saves frames to `final/thumbnail-photos/` by hand.

### The evidence
- `output/fresh-test/final/thumbnail-photos/`: the 8 photos picked by hand on 15 Dec (the picker should find these
  or better). `output/fresh-test/read/reader.json`: what the ideas are made from.
- On the owner's computer only, from the night of tests: the two designers' 80 posts and channel-7's sheets, the
  test pictures (the scene with a blank head, the stand-in, his head set in, the blended result) and three small
  test scripts (the fetch of the posts, the head setting, the face picking). The builder reads the research file
  named in `private/sources.md` first.

## The plan
The thumbnail first (his words: "mostly it is for thumbnail"), the titles after.

### Phase 1: his faces
1. `editkaro/cutout.py`: the cut-out model as a part of EditKaro (asks `card.py`; the processor when the card
   cannot; one picture at a time; the model in `vision.py`'s list of models, 1 GB, asked before the download).
2. `editkaro/thumbphotos.py`, `python run.py thumbnail <project> --photos`: candidates from `read/face-hands.json`
   (the strongest of each expression, 8 s apart) and the gesture marks (a laugh, a hand on the face, pointing);
   scored by sharpness, eyes open, face size, how strong the expression is; each gets its head direction (from the
   five face points: straight, left, right) and a cut-out; the best 8-12 as full frames from the raw recording
   (never an edit copy) in `final/thumbnail/photos/`, with `photos.json`.
3. **The face bank:** `python run.py thumbnail --faces "<a clip of expressions>"` picks the same way and keeps the
   photos in the EditKaro material folder (`faces/`, on D for him) with `faces.json` (name, direction, how strong,
   the file, its cut-out), reused by every video. He says each expression's name before making it
   ([face-bank-guide.md](face-bank-guide.md), which moves to `docs/face-bank.md`): the transcript's word times name
   the photos; one without a spoken name is named by the expression model, marked unsure. The cut-outs run in the
   background with progress (about 40 s each on his processor).

### Phase 2: the picture maker (may need two windows)
4. `editkaro/picturemodel.py`: finds the program and the models in the material folder (`tools/picture-model/`);
   `python run.py thumbnail --setup` lists what is missing with sizes and downloads it after a yes (13 GB; resumes a
   broken download; his network resets often). Three calls: `scene(words, size, seed)`, `change(pictures, words)`,
   `go_over(picture, strength)`. One at a time (rule 6), through `card.py`, timed by the stopwatch. No card, or a
   card under 4 GB: it says so and offers the spare on the internet for backgrounds, or his own picture dropped
   into `A/in/`.
5. **An idea is a file:** `final/thumbnail/A/idea.json`: the scene in three layers (what is near the camera, who is
   in the middle and what they do to each other, the one-colour background), the people (`owner` with the expression
   and direction wanted; `still` with a file; `drawn` for a mask, a suit, a creature, a game character), the prop,
   the words (0-3), the colour, where the empty space is.
6. `editkaro/thumbnail.py`, `python run.py thumbnail <project> --make [A]`, the order that worked in the tests:
   - the scene by the model, with a stand-in where he will be (klein with his chosen photo as the reference, the
     head direction of that photo asked for in words; no prop across the head or neck);
   - his cut-out head set over the stand-in (place, size and turn from the five face points; 5 % bigger; faded at
     the jaw; colours and large light shapes pulled to the stand-in's);
   - real people other than him: only their real stills, cut out and set in the same way; nothing of them is drawn;
   - a light pass over the whole picture (strength 0.25), then the true faces set back softly;
   - the finish from the craft handbook (the edge light, clarity, one grade over everything, a dark edge), in code;
   - four times bigger and sharp, cut to 2560 x 1440;
   - the words by the headless Chrome (`assets/thumbnail/words.html`: the brand's font and colours, a box or a bar,
     a slight tilt), then JPEGs at 2560 x 1440 and 1280 x 720.
   Every step keeps its picture in `A/steps/`, so a bad result shows where it went wrong.
7. **The checks,** `thumbnail <project> --check`, facts from code: the size; his face matches his photo (the
   face-match model; fails: made again with another seed, at most 3 times); the biggest face's share of the height;
   the words' count and their height at 320 x 180; the bottom right corner free; the words differ from the title; a
   seam check around each set-in head (a hard edge in the picture where the cut-out ended).
8. `docs/knowledge/thumbnail-craft.md`: the craft handbook in simple words, with its sources.

### Phase 3: thinking for itself
9. **What works now.** `editkaro/thumbstudy.py`, `python run.py thumbnail --study <niche> [--add <channel link>]`:
   - channels: the niche's `sources.json`; none: Claude proposes 5 by a web search and he confirms (as `style --add`);
   - per channel the last 50 long videos (yt-dlp's flat list: id, views, length, title; fill missing views one by one);
   - **outlier** = views / the channel's median views; skip videos under 7 days old; "winners" = the top 8,
     "ordinary" = 8 around the median; two sheets per channel under `styles/<niche>/thumbnails/` (local only);
   - **the designers' posts:** a small script run with PostKaro's own Python (it holds the Instagram login; EditKaro
     starts it as a separate program, as `post` does, and shares no code) saves new posts with their words and likes
     to `styles/<niche>/thumbnails/liked/<designer>/`. Before the ideas, when the last look is over 7 days old.
     PostKaro missing or not connected: skipped with one line.
10. A new helper `editkaro-thumbnail-analyst` (Read, Write), one per channel or designer, all at once: per thumbnail
    the layout (from the fixed list), words, colours, face size, whose face; what the winners have that the ordinary
    ones lack; from a designer's sketch, what he notes. Code joins them into `styles/<niche>/thumbnails.json` and
    `thumbnails.md` (the 5-6 layouts that win, with how often; words; colours; title shapes). Over 30 days old: looked
    at again. Setting `"thumbnail_study": true`.
11. **Three ideas.** `thumbnail <project> --ideas` writes `ideas-input.txt` (what the video is from reader.json, the
    hook, the people and films, the card's winning layouts, the playbook rules, the faces on hand, the stills the
    library has). Claude writes three `idea.json` files that differ in the idea itself (say: led by him, by the
    character, by one word), each one scene where two things touch, with its title.
12. **Finding the pictures.** For every `still`: the B-roll library's moments first (the sharpest frame of the
    person, facing the way the scene needs), then the film database, then the researcher's web search. Not found:
    EditKaro stops and asks once, naming what is missing ("send a picture", "take the other idea", "without it").
13. **Among today's thumbnails.** A page like YouTube's home (light and dark, phone width) with A, B and C among 12
    of the card's recent thumbnails. A new blind helper `editkaro-thumbnail-critic` (Read, Write) gets that picture
    only: which three it would click first, what each of ours says in a second, what is hard to read, what looks
    stuck on. A thumbnail it cannot read or never picks is made again (at most 2 rounds). His page shows A, B, C,
    the checks and the critic's words, with a box under each and one Submit (`boardserver.py`).
14. `python run.py thumbnail <project>` runs 9-13 in order. A new skill `thumbnail`, a step in `full-edit` after the
    final storyboard and in `edit-video` step 8. `"thumbnail_ideas": "ask"` shows the three ideas as sketches (an
    outline per figure, a cross for where a face looks, the words' box, short notes) for his yes first. It warns,
    never blocks: blood that may age-restrict the video, a child, a poster used whole, his face missing in a gaming
    thumbnail.

### Phase 4: the rules, the titles, the description
15. `docs/knowledge/packaging.md`: the research above, in simple words, with the links.
16. `data/packaging-playbook.md`, numbered rules, "Universal" then "Gaming and live streams", "Tech", "Movies,
    entertainment, anime", each with its source. The starting set:
    - **The pair:** the title and the thumbnail are one message in two halves; the thumbnail never repeats the title.
    - **Thumbnail:** one scene where two things touch, readable in a second at phone size; one or two faces, the
      biggest at least half the height; a prop that tells the story; one background colour; 0-3 words in Roman
      letters that give the feeling; nothing important in the bottom right corner; it shows what the video has.
      Gaming and live streams: his face in every one. Movies: his face when the idea carries it (the default: yes).
    - **Title:** 30-50 characters when it can; the film or game first; one angle; Latin letters for Hinglish; at most
      one or two words in capitals (gaming may use all capitals); a number only as a promise; true.
    - **Three pairs differ in the idea,** not in a colour.
    - **Description:** two lines that say what the video is, with the film's or game's name and the one or two words
      people search; then chapters; links; credits; up to 3 hashtags; nothing copied from the last video.
17. `post-texts.json` gets `youtube.titles` (a list of 3, each naming its thumbnail; `title` alone still works) and
    `youtube.hashtags`. `post.py` checks: length (warn over 60, refuse over 100), capitals, hashtags (over 3 warn,
    over 60 refuse), the first two lines name the subject. Warn, never block (rule 9), except YouTube's hard limits.
    Setting `"titles": 3`. The `edit-video` skill (step 8) and `full-edit` write the texts by the playbook.

### Phase 5: learning
18. `thumbnail <project> --won B [--title C]`: kept in `library.db` (a new table: project, niche, the three ideas'
    layouts, words, colours, which won, the click rate he reads out). `learn --progress` shows it. From 3 videos on,
    the ideas get "on your channel, X won 3 of 4" as hints, never rules. Rules only with his yes.

## Tests
- Unit tests (made-up Ramayan examples): the outlier number and the 7-day skip; the title and hashtag checks; the
  ideas file's shape; the words' height at phone size; the corner check on drawn pictures; the photo picker's
  "different expressions" rule on made-up scores; the won table.
- Real checks, on a copy of a finished project, never the original: phase 1, the photos beside the 8 picked by
  hand, and his face bank from his clip; phase 2, three thumbnails from three written ideas, every step's picture
  looked at; phase 3, a card for one niche from 3 channels and the two designers, then A, B and C with nothing done
  by hand; phase 4, three titles and a description that pass.
- The picture model is never run by the unit tests (they use a small drawn picture in its place).
- Count the false alarms of each check and report them; don't tune the numbers to one video.

## Docs to update
`docs/usage.md` (the commands and settings), a new `docs/thumbnail.md` (simple words, with pictures of the pages),
`docs/README.md`, `docs/test.md` (what he tests), the `edit-video`, `full-edit` and new `thumbnail` skills,
`CHANGELOG.md`, CLAUDE.md (the status line and "use the `thumbnail` skill").

## Cost and risk
- **Windows:** five to six, about one session each; phase 2 is the largest.
- **Claude usage per video:** the ideas (small), one critic look (one picture), at most two rounds. **Per niche, once
  a month:** one analyst per channel (two sheets each); the designers' new posts weekly (a few pictures).
- **Money:** none. **His time:** recording the face bank once (3-5 minutes); then looking at A, B and C.
- **His computer:** about 10-15 minutes of the graphics card for three thumbnails (a scene, a light pass, and up to
  3 tries each), the cut-outs on the processor (40 s each). 13 GB on D for the picture models, 1 GB for the cut-out
  model; D had 30 GB free on 23 Dec 2026: say so before the download on another creator's computer too.
- **Risks:**
  - A set-in head can still look stuck on when the light in his photo is very different from the scene's (a face lit
    flat from the front, in a scene lit from one side). The face bank's soft front light is the easiest to relight;
    the seam check and the critic catch the rest; a scene is then asked for with softer light.
  - Real stills of actors rarely look the way a scene needs. Then the idea is built on characters in masks or suits,
    on posters and things, or on him alone: the ideas step knows which stills exist before it writes.
  - The picture models and the program change from week to week (step 0). A creator with no NVIDIA card gets a slow
    road or the spare: say what to expect at `--setup`.
  - The film database's terms and YouTube's rules for programs (above): told to him, he decides.
  - Copying one channel's look too closely: the card mixes several channels, and his brand's colours and font.
  - A thumbnail that shows what the video doesn't have can be removed by YouTube: the ideas come from the reader's
    account of the video, and the check "does it show what the video has" stays with the critic.
  - It cannot promise views. The docs say so.

## The designers' posts
- **Tested on 23 Dec 2026:** Instagram's own interface for programs ("Business Discovery",
  [docs](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery))
  gives another professional account's posts to a connected professional account: the pictures (2160 x 2700), every
  picture of a post with several, the words, the date and the likes. Both designers' accounts answered. A reel whose
  owner turned downloads off comes without its video (the changelog of June 2026); none was among the newest posts.
- **The login is PostKaro's,** not EditKaro's (the two don't share code). For this task the pictures only have to be
  in `styles/<niche>/thumbnails/liked/<designer>/` with a small list (date, likes, words): the analyst of phase 2
  reads them beside the channels' thumbnails, the designers' sketches first.
- **Watching for new posts** (his answer: from this computer): step 9 runs the test script's way with PostKaro's
  own Python whenever a thumbnail is to be made and the last look is over a week old. The script must run in UTF-8
  mode (an emoji in a post's words stopped the first run). His assistant on the server announcing new posts is a
  task of its own, when he asks.
- **Also possible:** Claude's Chrome extension looking at the pages in his own browser (for a reel that the
  interface leaves out). Not done: a downloader signed in with his Instagram login (against Instagram's rules).

## Still unknown
- How good the set-in head looks with a posed face from the face bank (tested so far with a talking frame).
- Whether a face-swap model for his own face (openly licensed ones exist) beats the head setting: try both in
  phase 2 on three scenes, keep the better, write why.
- How real stills of actors take the same setting (a film's light is rarely the scene's).
- Whether the larger file of each model (less compressed) is worth its time on his card.

## Changes while building

**24 Dec 2026: its own project, and real pictures first.**
- **Where the code is.** The owner asked for a tool of its own ("make a repo for that", 23 Dec) and named it
  Gravity (24 Dec). So nothing is built inside EditKaro: no `thumbnail` command there, no change to `post`. Gravity
  stands alone (its own Python environment, settings, tests, docs, skill and critic helper) and reads an edit's
  folder as files: `project.json`, `read/reader.json`, `read/face-hands.json`, `final/post-texts.json`. A phase is
  built in a fresh window opened inside the Gravity folder ("Build GR-001, phase N"); tests: `python run.py test`
  there. Where this spec says "EditKaro's X", read "Gravity's own X, or the file EditKaro leaves".
- **A recipe instead of one command per thumbnail.** The first four thumbnails were each a one-off script; nothing
  could be reused. Now a thumbnail is a text file (layers, places as parts of the frame, the words) and `build`
  makes it. A change is a number or a word, then 5 seconds. The same recipe always gives the same picture.
- **Real pictures first, the model second.** The owner rejected the model-drawn scene ("it seems like there is a
  green screen", "the villain is drawn by the model. Why you are not using real images?"). The better way found:
  an official close-up as the thing, real smoke from another still as the background, his real photo or a real
  still of a hero as the face, all joined by one light and one finish. The model's scene and the head setting stay
  for ideas no real picture can give (phase 2's road, working: `scene`, `headset`, `blend`).
- **Two versions every time** (with his face, without) in place of three ideas led by him, a character and a
  word; a third, different idea when YouTube's test has room.
- **What code measures now:** faces and their size, brightness, light against dark, the corner of the video's
  length, the words' number and size at phone size, words that repeat the title. Not yet: "it is still his face".
- **The face recipe's numbers** (grow 1.05, the jaw fade, the side cut, colour pull 0.75, the soft pass at 0.25,
  the true face core at 0.85) are in Gravity's `gravity/headset.py`; the person's fitting in `gravity/compose.py`.

**30 Dec 2026: phase 4, titles and the description.**
- **Where it is.** `knowledge/packaging.md` (step 15), `knowledge/packaging-playbook.md` (step 16), `gravity/texts.py`,
  `gravity/edit.py` and `gravity/texts_page.html` (step 17), the skill `write-titles`. Nothing in EditKaro was changed.
- **Two rules softened,** as the report of 30 Dec suggested: a title's length gives no warning (only over 100 letters is
  refused), and the owner's face in a gaming thumbnail is the usual choice, not a rule.
- **"The film or game first" became "named in every title".** The owner likes a Hinglish hook with the game's name at the
  end, and a hook needs its strongest words first. The plain searched title has the film first; for a film it is one of
  the three.
- **A count of Hindi titles,** because no study has one: 1,926 long videos of eleven big Hindi channels, each compared with
  the 20 videos around it on its own channel. The numbers are in `knowledge/packaging.md`, the channels' names only in
  the owner's private research folder.
- **Every title names its line** (`"from": "L170"`). The check prints what is said there, so a promise the video doesn't
  keep is seen before it is uploaded. Only lines and words the finished video keeps count: in the film review a rating
  that is in the recording had been cut on purpose.
- **Times of the finished video.** Gravity works out a line's second in the finished video itself (cuts, the cold open,
  the places where a meme stops the video), so the page shows the description with its chapters.
- **A page to copy from** (`texts.html`): YouTube's test can only be started by hand, with three titles and three pictures.
- **Added:** a helper that never saw the video reads the three titles (`gravity-title-reader`): what it expects from each, which one it
  would click, what it doesn't understand. In the trial it found a word with two meanings and a promise that rested on one joke. It
  only finds what is unclear; which title wins is still decided by YouTube's test with real viewers.

### What EditKaro needs (a small change there, for later)
Gravity leaves `final/thumbnail/post-texts.json` beside its thumbnails. It has exactly the shape EditKaro's `post` reads
today from `final/post-texts.json`, plus one new key:
`"youtube": {"titles": [{"text": "...", "thumbnail": "with-face"}, ...]}`; `title` is the first of them.
1. `post.py`, `texts()`: when `final/thumbnail/post-texts.json` is there and newer than `final/post-texts.json`, say so and
   take it after a yes (never by itself: the owner may have changed the older one).
2. `post.py`, `texts()`: check every title of `titles` as it checks `title`, and put the list into `final/post.json`
   (`clips[0].text.youtube.titles`).
3. PostKaro shows the other two titles and thumbnails under the video ("for YouTube's test"), with copy buttons. It can't
   start the test: YouTube has no way for programs.
4. The edit-video skill, step 8: "titles and thumbnail: Gravity, when it is installed".
Until then: copy the file to `final/post-texts.json` and run `post` again.
