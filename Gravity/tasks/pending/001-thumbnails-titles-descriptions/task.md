# GR-001: A thumbnail, titles and a description that earn the click

- **Status:** building (phase 4 is built, 30 Dec 2026; the first part of phases 2 and 3 on 24 Dec)
- **Project:** Gravity (until 24 Dec 2026 this was EK-015 in EditKaro's list)
- **Kind:** feature (for every creator; the owner's kinds of channel, gaming, tech and movies / entertainment /
  anime, come first)
- **Size:** big (five phases, one window each; phase 2 may need two)
- **Asked:** 2026-12-23, your message with two designers' Instagram pages; rewritten the same night after your first
  real number, your wider wish, and a night of tests on your computer
- **Approved:** 2026-12-23, late night: "Whatever you need, just go ahead and do that." With it: "treat it as a
  software, not just this session work. I want you to make a tool which I can reuse ... make a repo for that."
- **Spec:** [spec.md](spec.md)
- **Fits into:** the posting step (`post`, 0.13.0), the reader (what the video is about), the gestures step (your
  expressions, already measured), the B-roll library (film pictures), the critic (a fresh look before you see it),
  brands (your colours and fonts)

## Where this lives now (24 Dec 2026)
- **Its own project, Gravity.** You asked for a tool of its own, like the others, and chose the name on 24 Dec. The
  code is in the `Gravity` folder next to the other projects; the tasks are here.
- **EditKaro hands the video over by files.** Gravity reads the folder an edit leaves (the title, the main point,
  who is in it, your expressions) and changes nothing there. A fuller hand-over between the two is an idea for a
  task of its own (the list on [Gravity's page](../../../README.md)).
- **The commands below were planned as EditKaro's** (`python run.py thumbnail ...`). In Gravity they are its own:
  `video`, `faces`, `stills`, `build`, `check` and more (Gravity's `docs/usage.md`). What each phase must do stays
  as written.
- **Answers changed** (below): three thumbnails for every video, the audience decides, and real pictures.

## What you want
"I made EditKaro to edit my video, then ClipKaro to clip my video, but still there is something missing. A good title,
description and thumbnail matter a lot."
- **An extension of EditKaro that thinks for itself.** It finds out what works on YouTube right now, has the ideas,
  finds the pictures (the B-roll library first, then the internet), and makes the thumbnail. **It asks you only when
  it cannot find what an idea needs.** Mostly the thumbnail; the titles and the description too.
- **The look you admire:** the thumbnails two designers make, above all those of the Hindi movie-explainer channel
  you like, and a big gaming channel's for your streams. (Names stay on this computer: `private/sources.md`.)
- **The best tools there are, on your own computer.** "Your intelligence, my thumbnail is dependent on your
  intelligence": Claude studies how professional designers work, and EditKaro carries that knowledge.
- **Nothing that ends in three months.** Your Google plan ends; Claude stays. So the picture is not made in Google's
  page.
- **Your picture comes from you** (a face bank you record once); film and game pictures from the library and the
  internet, with the keys EditKaro has.
- **No money.** **General too:** later you may open-source it, so it must work for any creator and niche.

## Your answers (23 Dec 2026)
- **Where the picture is made:** on your computer. Tested that night: two free picture models run on your 4 GB
  graphics card as it is (a full-size scene in 17 seconds to 1 minute).
- **Three thumbnails for every video** (24 Dec, later the same day): the first without your face, the second with
  your face, the third one that follows a trend in India (a meme, something everyone is using). The three can be
  completely different ideas. All three go into YouTube's experiment; after a week or two we know what works on
  your channel.
- **The audience decides, not taste** (24 Dec): "We cannot depend on what we like. We have to find what the audience
  likes, what's working on that platform. Maybe something we don't like, but that's what's working." Gravity follows
  what is working and guides you: your own thumbnails had too many hooks.
- **Real actors, real people and film characters** (made stricter 23 Dec, after you saw a drawn villain): only
  real stills and photos, never drawn by the model. "Why you are not using real images?" The model draws only
  what no real picture can give: a place, smoke, a prop, a body with a stand-in head.
- **What you see:** the three finished thumbnails, not the ideas first. EditKaro asks before that only when
  something is missing.
- **Words on the thumbnail:** whatever fits the video (English or Hinglish), always in Roman letters.
- **The designers' new posts:** fetched from this computer (the Instagram login PostKaro holds), whenever a thumbnail
  is to be made and the last look is over a week old. Your assistant on the server may announce new posts later.
- **The face bank:** you record the clip ([face-bank-guide.md](face-bank-guide.md)). Until then: frames from your
  recordings (EditKaro already knows your strongest expressions in each) and your 8 earlier photos.
- **Film pictures:** the film database's pictures are fine to use (your decision).
- **The pose pack** (99 grey figures in poses): a help for ideas and poses; there is no other part.
- **Gaming and tech:** the thumbnails of one creator's two channels (tech and gaming), the second designer's gaming
  thumbnails, and the big gaming channel you named. Tech joins gaming and movies as a kind of video.

## Why
- **The first real number.** The thumbnail of a film review, put together on 23 Dec from nine separate pieces with
  seven groups of words, got **2.6 % of 235 viewers to click** in its first hours. Too few to be sure, but it breaks
  everything measured: many small things, small faces, words that repeat the title.
- **The thumbnails you admire are not a collage.** 80 posts of the two designers and 48 thumbnails of the two
  channels, looked at one by one: each is ONE scene where two things touch (a villain's hand on a scared man's neck;
  a host holding burning popcorn in a burning cinema), one or two very big faces, one prop that tells the story, one
  background colour, 0 to 3 words that give the feeling and never repeat the title.
- **They all work the same way, and it can be done here.** The designer sketches the idea; a picture model draws the
  scene with an empty or stand-in face; the real face goes in last; the finish is by hand. Tested on your computer:
  the scene, your real head set into it, and the blending all work (the spec, "Tested on his computer").
- **YouTube tests thumbnails itself now:** up to 3 thumbnails and 3 titles on your own viewers; the one with the
  most watch time stays. So the honest job is 3 strong, different pairs.
- **Nobody can promise "viral".** What EditKaro can do: follow what is measured, look like the best of your niche,
  check itself before you see it, and learn from which one won.

## Done when
Built in five phases, one fresh window each, in this order (the thumbnail first, as you asked).

1. **Your faces.** `python run.py thumbnail --faces "<your clip>"` fills a **face bank** (each expression, looking
   straight, left and right, cut out cleanly), kept on D and used by every video. Without a clip, EditKaro takes the
   strongest expressions from the recording itself. On your clip: at least 12 named expressions you agree are you at
   your most expressive.
2. **The picture maker.** From one idea written as a scene, `python run.py thumbnail <project> --make` produces a
   finished thumbnail on your computer, with nothing done by hand:
   - the scene drawn by the picture model, in three layers (something near the camera, the faces, a simple background
     in one colour);
   - your real head from the face bank set in, lit like the scene, blended; real actors from real stills;
   - the finish a professional gives it (the edge light, sharpness, one colour grade over everything), from the
     craft handbook;
   - the words drawn by code (0 to 3, Roman letters, your brand's font);
   - checks by code: it is still your face, readable at phone size, the corner where YouTube puts the time is free,
     the words differ from the title.
   On the film review: three thumbnails (at least 1280 x 720) that you would upload.
3. **Thinking for itself.** `python run.py thumbnail <project>` does everything: looks at what works now (the
   designers' new posts, the most-watched thumbnails of your niche's channels, kept as a **thumbnail card**), writes
   three different ideas from what the video is about, finds the pictures, makes the three thumbnails, and lets a
   fresh critic compare them at phone size with today's thumbnails of your niche (two rounds of fixes at most). You
   get one page with A, B and C. It stops to ask only when an idea's picture cannot be found.
4. **The titles and the description.** A playbook of rules (each with where it comes from); `post` gives **3 titles**
   (short, the film or game first, each a different angle, each paired with a thumbnail) and a description built by
   the rules; `python run.py post <project> --check` says what breaks a rule.
5. **Learning.** `python run.py thumbnail <project> --won B` keeps which pair won YouTube's test, with what it looked
   like. After a few videos EditKaro shows what wins on your channel, as hints (rules only with your yes).
6. Every phase: EditKaro's own tests pass (`python run.py test --full`), with new tests for what changed, on
   made-up Ramayan examples.

## The way back
- `"thumbnail": false`: no thumbnail work; photos and a prompt as today.
- `"thumbnail_ideas": "ask"`: the three ideas are shown for your yes before any picture is made.
- `"titles": 1`: one title, as today.
- `"thumbnail_study": false`: the playbook alone, nothing measured.
- The picture models are files in one folder on D (13 GB): deleting the folder removes them.

## Not in this task
- **A score that predicts clicks:** none can be trusted. YouTube's own test decides.
- **Uploading the thumbnail and starting the test for you:** YouTube's test can only be started in YouTube Studio.
- **Drawing real people's faces with the model.** Only your own face is ever blended by a model, on your computer,
  from your own photos.
- **A picture maker on the internet as the main road.** One free one works with your key and is kept as a spare for
  backgrounds without people; it refuses film stills.
- **Your assistant on the server watching the designers:** a task of its own (a VD number) when you want it.
- **Covers for Shorts and the Instagram teaser:** ClipKaro's side; a later task.

## Built so far (24 Dec 2026, Gravity 0.2.0)
- **The builder:** a thumbnail is a small recipe file beside its pictures; `build` makes the picture from it in
  about 5 seconds, the same every time. Layers: a background with depth, real pictures set by one point with melted
  edges, a person made to belong (brightness, colour, the scene's light from one side), one finish over all, the
  words last.
- **Real pictures:** a film's or show's official posters and stills as numbered sheets (`stills`); a frame of any
  video (`frame`); cut-outs (`cut`); small pictures made sharp (`sharpen`).
- **Your face without a face bank:** the frames where EditKaro measured your strongest feelings (`faces`).
- **Knowing the video:** `video` reads the edit's folder: the exact title, the main point, the mood, the strongest
  lines, every film and character named.
- **The checks and the critic:** a sheet at phone size among other channels' thumbnails, in grey and tiny, and
  measured facts (the face's size, brightness, the corner, the words against the title); a fresh blind critic.
- **The picture model and your head in a drawn scene** (`scene`, `blend`, `headset`), for what no real picture
  gives.
- **The knowledge:** the designer's rules, the craft handbook (186 rules), layouts, YouTube's facts, and the
  lessons from every verdict of yours, read before every thumbnail.
- **Three thumbnails for every video** (your ask of 24 Dec): without your face, with it, and one that rides a trend
  in India; three different ideas, all three for YouTube's test.
- **The trend of the week:** `trends` reads what India talks about right now (memes about the video's own film or
  game in the news, the gaming videos trending on YouTube, new memes, the top searches), without a login, and the
  knowledge says when a trend fits a thumbnail and when it does not.
- **What works in India:** the most watched thumbnails of big Hindi film and gaming channels looked at as pictures,
  your own channel's beside them, and what the studies do and do not show (nobody has measured India: your own
  tests will be the first real numbers).
- **On the film review:** two thumbnails from real pictures only (with your face, without it); you put both into
  YouTube's test beside your first one.
- **Still open:** phase 1 (the face bank from your clip), the thumbnail card and three ideas by itself (the rest
  of phase 3), phase 5 (learning from the test by itself), the series layout for games and live streams.

## Phase 4: titles and the description (built 30 Dec 2026, Gravity 0.3.0)
- **Three titles with three angles** (a moment, what people search, a question, ...), each going with one of the three
  thumbnails, each true to a line of the finished video, and a description whose first two lines say what the video is.
- **The rules:** 25, each with where it comes from (YouTube's own pages, a count, a study, your word, a designer's
  view). Nobody had numbers for Hindi titles, so 1,926 titles of eleven big Hindi channels were counted: length, capitals,
  emoji and Hinglish against English make no difference worth a rule; in gaming a title with an episode number did better
  in none of seven channels; for a film the plain "<Film> Movie Review" is the strongest.
- **The check** (`python run.py texts "<edit folder>" --check`): what YouTube refuses has to be changed, everything
  else is a hint and you decide.
- **A page** with the three pairs, the description and the tags, each with a copy button, and how to put them into
  YouTube's test.
- **Decided for you that night** (the report of 30 Dec suggested both; you allowed it by starting this part):
  1. your face in a gaming thumbnail is the usual choice, not a rule: one of the three is always without it;
  2. the length of a title gives no warning, only YouTube's limit of 100 letters.
- **Tried on two of your finished videos,** words only: one gaming video, one film review.
- **Not done:** EditKaro takes the texts by itself (a small change there, written down in the spec, "What EditKaro
  needs"); a test of three titles on YouTube (yours to start).

## Result
