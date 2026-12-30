# Spec CK-010: Decorated gaming clips

- **Written:** 29 December 2026
- **Research last checked:** 30 December 2026
- **Code:** ClipKaro, on a branch of its own (`decor-trial`) from `develop`; merged only after the owner's yes

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": how
   gaming Shorts are edited now, and the platforms' rules on short pieces of films in a clip.
2. Check that the facts below still hold: the code as it is today, and what is on EditKaro's shelf.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
From 45 gaming Shorts of seven channels (about one picture a second, 29 December 2026):

| Added thing | In how many of 45 | How |
|---|---|---|
| meme, picture or film clip | about 20 | 0.2 to 2 s; over the game or the whole picture; shows what was just said, or ends the clip. Half of these Shorts have exactly one |
| the face large | about 20 | jumps large at the reaction |
| grey moment | 8 | about 2 s, at a fail |
| a viewer's comment as a card | 5 | at the start |
| frozen picture | 1 or 2 | |
| drawn joke | 0 | |

From EditKaro's study of long gaming videos (`docs/knowledge/gaming.md` there):
- First ask: "is this second funny already?" If yes, leave it alone.
- The order is always: it happens, half a second to a second passes, the face gets large, and only then maybe one
  thing. Nothing covers the first reaction.
- A meme says again what he just said, or speaks for somebody (the chat, the friend, the game).
- A joke has a sound, and silence right after a fail is a strong tool.
- Within 20 seconds something should happen. In a stream clip, a quiet stretch before the next moment is where a meme
  helps most; when the stretch is only dull, cut it instead.

### The code today
All in ClipKaro at `5c82b47`.
- `clipper/kind.py:338` `is_irregular()` is true for gaming, for every live stream and for every webcam overlay. A live
  podcast is irregular too, so this must **not** be the test for decoration.
- `clipper/edit.py:476` `_render_python()`: the loop that draws every frame. B-roll already replaces frames there
  (`broll.pieces`, `broll.frames`), and emojis are drawn over them (`draw_emojis`). Decoration fits in the same place.
- `clipper/edit.py:667` `edit_one()`: reads the clip's marks from clips.json and builds the plan and the sounds.
- `clipper/plan.py:469` `sfx_cues()`: sounds placed on their moment. `sounds/<mood>/` holds the owner's sounds.
- `clipper/cut.py`: the webcam's box and its zoomed framings are known for every clip, so a large face can be cut from
  the source in full sharpness.

### Where the memes come from
- **First choice: EditKaro's library** (his wish, 29 December 2026): 349 memes that fill the picture, 23 that go over the game,
  26 stickers, 187 sounds and 59 pieces of music. Each one was looked at. Most name the moments they fit (fail, roast,
  shock, death, betrayal ...), the words said in them, when to use them and how well known they are.
- **A checked copy is on the laptop** since 29 December 2026: `~/Desktop/Vishwakarma/EditKaro-library-from-Windows/` (752 MB,
  private). `things.json` there has every row of the library with its details, and `file`: the path inside that folder.
  No file is missing. The original stays on his Windows disk.
- **Keeping it fresh:** EditKaro looks for new memes once a week, where the list of places (`fun/sources.json`) is; the copy
  has that list too. EK-045 adds what people laugh about now. When the trial is kept, decide in phase 2 how the
  laptop gets the new ones: its own weekly look, or a new copy.
- Vidur's private collection (508 memes with a description) is the reserve for a moment the library has nothing for.
- ClipKaro is public, so memes are never in the repo and no site is named. A user without EditKaro has a folder of their
  own, like `sounds/`. How a new user gets a first set is EK-049's question; use its answer.

### The evidence
The trial's stream: `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/` (2 h 34 min, 44 clips picked, the full
video still there). Keep its `source/` until the trial is decided.

## The plan
**Phase 1: the trial (one window, after CK-009).**
1. **Which videos.** `kind.fun_ok(project)`: true for gaming. For anything else only when project.json says
   `"entertainment": true` with a reason. Claude writes that after reading, when it is an unscripted stream in which the
   person mostly watches and reacts to funny videos. In doubt it is no. A film review, a talk or any scripted video is no,
   also when it is funny. Everything else gets no decoration, and the code refuses marks on it.
2. **The marks.** clips.json gets `"decor"` per clip:
   `{"at": <second in the source>, "kind": "meme" | "face" | "freeze" | "grey" | "joke", "item": <file>, "len": 1.2,
   "where": "game" | "full", "sound": <mood or file>, "why": "..."}`. An entry without a "why" is refused. No entry is a
   normal answer.
3. **The rules in code** (`clipper/decor.py`). They are about place and time, never about how many: not two at once; not
   over the second in which something happens; a meme starts after the sentence it answers; the captions stay on top and
   readable; a freeze only where nobody speaks.
4. **Drawing it.** In the frame loop, beside b-roll. `face`: the webcam fills the picture for 0.7 to 2 s, an instant
   jump there and back. `freeze`: the picture stops while the clip's time runs on, so captions and sound stay in step.
   `grey`: 1.5 to 2.5 s without colour. `joke`: one line on a simple card.
5. **The memes.** `clipper/memes.py` reads EditKaro's library (setting `"meme_library"`: a folder; empty = EditKaro's own
   place when it is there; for the trial the copy above), read-only, and after it the user's own folder
   `memes/<feeling>/`, git-ignored. It offers only
   what fits the moment and the words, and later what a clip of the same video already used. Short film clips are fine
   (his word), at most 2.5 s.
6. **The trial.** Eight to ten of the 44 picked clips: fails, deaths, big reactions, a joke with a friend, and two where
   the right answer is probably "nothing". Each one plain and decorated, face on top, into `trial-decor/` inside the
   project. The `edited/` folder and PostKaro are not touched.
7. **The check before he sees them.** A fresh reviewer, who did not choose the marks, looks at pictures of every added
   thing and answers: does it fit what was just said, is it clear without knowing the game, would the clip be better
   without it? What fails is taken out.

**Phase 2: only after "keep".** The picking step in the skill for every gaming and entertainment video, the setting
`"decorate": "auto" | "off"`, the phrases "no decoration" and "plain clips", a switch per added thing in the review
Studio, a credit line in the posting texts, the docs, and a release.

## Tests
- Unit tests in `tests/test_clipkaro.py`: a podcast, a live podcast with a webcam and a tutorial get no decoration, even
  with marks in clips.json; gaming does; each rule of step 3; a clip without marks gives today's plan, byte for byte;
  a freeze changes neither the length nor the caption times.
- On real files: the trial itself, plus one podcast clip edited before and after with the same result.

## Docs to update
Phase 2 only: README, `docs/usage.md`, `docs/architecture.md`, the skill and `references/picking-moments.md`,
CHANGELOG, `docs/since-v1.1.md` (marked ⚠, costs more).

## Cost and risk
- Claude usage: a little more per gaming video, for choosing and checking. Measure it in the trial and tell him.
- Disk: the trial needs less than 1 GB.
- **Copyright:** a piece of a film can bring a claim on YouTube (usually the ad money goes to the studio). Pictures and
  free sounds are safer than film clips with their own sound. He knows this and said short film clips are fine. Say it once
  in the report.
- **Taste:** a wrong meme is worse than none. That is why the owner decides on real clips.

## Changes while building
Phase 1 (the trial), 30 December 2026, on the branch `decor-trial`.

- **Research again:** nothing newer changed the plan. Search results were mostly general advice. YouTube's help pages still
  say that unedited pieces of films do not earn in Shorts by themselves, and that added value of one's own matters
  ([Shorts monetisation](https://support.google.com/youtube/answer/12504220),
  [channel monetisation](https://support.google.com/youtube/answer/1311392)).
- **Which videos:** `gaming` in project.json is true for any webcam, so a live podcast with a webcam would have passed. The
  test is now: YouTube's category Gaming on a live stream or webcam video, else `"entertainment": true` with
  `"entertainment_why"`. The trial's stream has no Gaming category (it comes from Twitch), so the flag was written in the
  trial's working copy. `"entertainment": false` is always no.
- **The marks** have one more field, `"after"`: the second of what the mark answers. Without it the code cannot know the
  second in which something happens. Also `"from"` (start later inside a long meme) and `"text"` (the joke).
- **Rules in code:** nothing from 0.1 s before to 1 s after such a second (the mood sounds' seconds count too); 0.3 s
  between two added things; memes, freezes and jokes never while words are said.
- **The large face** is the webcam's circle made large on a soft wash of its own colours, placed under the caption line.
- **Way back:** `edit --no-decor` gives plain clips from the same marks. The setting `"decorate"` stays in phase 2.
- **Docs:** no user docs and no line in since-v1.1.md, as this spec says (phase 2), since nothing reaches `develop`.
- **Not tried on real clips:** the frozen picture and the drawn joke. No good place was found in these clips. Green-screen
  memes are not supported yet.
