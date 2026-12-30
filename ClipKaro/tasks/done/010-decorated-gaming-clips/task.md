# CK-010: Decorated gaming clips (a meme, a large face or a freeze, where the moment needs it)

- **Status:** done
- **Project:** ClipKaro
- **Kind:** feature, as a trial: he keeps it or drops it after seeing real clips
- **Size:** big (in phases, one window each)
- **Asked:** 29 December 2026, in the talk about gaming clips
- **Approved:** 29 December 2026, for the trial: "So you have to apply this decoration stuff only there"
- **Kept:** 30 December 2026, after watching the clips: "the decoration features looks good. It actually provide a little bit of
  more entertainment value, so I would say that to keep it up."
- **Spec:** [spec.md](spec.md)

## What you want
In his words: "this decoration stuff ... it is only should be applicable for gaming clip or entertainment clip ... The
podcast and the normal video should be completely out from these ... don't make any strict rule that only one meme can
be used. If it is required, we will use one. If it is not required, we will use none."

And: "if you have any stream on local, let's try those on that stream to make the clip in that way ... I will review
that, and if I find that feature is good, then we are going to keep it, or otherwise we will discard that."

- **Where:** gameplay, and entertainment videos such as a stream where he watches and reacts to funny reels.
- **Never:** podcasts, interviews, talks, film reviews, tutorials and every other normal or scripted video.
- **What may be added:** a meme (a picture or a very short clip), his face large at a big reaction, a frozen or grey
  moment at a fail, and rarely a drawn joke. Each with a fitting sound. Short film clips are fine as memes.
- **How many:** no fixed number. Every one needs a reason, and "nothing" is a good answer when the moment is already
  funny.

## Why
- His reason: a recorded video follows a script, so it already has what viewers watch it for. In a stream it is different:
  "mainly we are just playing game, so we don't have like hooks or all to say", and so "there it is needed to make that
  video entertaining".
- 45 Shorts of seven big Hindi gaming channels were watched (29 December 2026). About 20 had an added meme, picture or
  film clip, about 20 made the face large at the reaction, 8 had a grey moment, one or two a frozen picture, none a
  drawn joke.
- Memes alone do not bring views: inside one channel, Shorts with and without them did the same. They must make the
  moment funnier, so the trial decides.

## Done when
- Eight to ten clips of his GTA 6 stream exist twice, plain and decorated, in a folder of their own. He watched them and
  said keep or drop.
- A podcast and a normal video come out exactly as before: a test holds this.
- Nothing added covers his words, the captions or the second in which something happens.
- `python run.py test` passes, with new tests for what changed.

## The way back
- "No decoration" in the message, or `"decorate": "off"` in settings.json.
- In the trial nothing reaches `develop`: the work stays on its own branch. If he drops it, the branch goes, and this
  task gets the status dropped with his reason.

## Not in this task
- Face on top and game below: CK-009, built first, because the trial uses it.
- EditKaro's long videos have their own fun layer (EK-040 to EK-043).
- Music under a clip stays off.

## Result
**Phase 1 (the trial): made and kept.** (30 December 2026)

- Ten clips of the GTA 6 stream exist twice, plain and decorated, in the folder `trial-decor/` inside the stream's project
  on the laptop, with `what-was-added.md` that lists every addition.
- Six clips have one addition each: two memes, one grey moment, three times your face large. Four clips are the same in
  both versions: two on purpose, two because a second viewer said the addition made them worse.
- No frozen picture and no drawn joke: no good place for them in these clips, so you cannot judge those two yet.
- A podcast and a normal video come out as before: tests hold this, and one film review clip edited before and after gave
  the same picture and sound.
- The code is on the branch `decor-trial` on the laptop only. Nothing of it is on `develop`.

**Phase 2: built.** (30 December 2026, on `develop`, not released yet)

- Gaming and entertainment videos now get this by themselves in standard and advanced mode. Basic mode only when the
  message asks. Never in live clipping. "Plain clips" or "no decoration" turns it off for one video,
  `"decorate": "off"` for good.
- Podcasts, live podcasts, talks and tutorials are refused: tests hold this. A Twitch gameplay stream is accepted.
- Tried once as the skill describes it on a copy of the GTA 6 stream: 6 of 44 clips got something (1 meme, 2 times your
  face large, 1 frozen picture, 1 drawn joke, 1 grey moment). The second look took out one large face.
- The frozen picture and the drawn joke are now seen on real clips. The six clips, each plain and decorated, are in
  `output/zz-decor-phase2/for-you/` in the ClipKaro folder.
- It costs about 3 thousand tokens a clip (the trial cost 15 to 20 thousand).
- PostKaro 0.22.0: every added thing has its own switch in the Studio. Clicked once in a browser on a
  separate copy: it shows the saved state and sends the right change.
- Fixed after the check: words no longer cross the large face when the game is on top; politicians' memes are left out by the
  code; a plain copy no longer removes the meme credit. 345 tests pass, and the start-to-end test too.
- Still to see: your own watching of the new clips, with sound.

