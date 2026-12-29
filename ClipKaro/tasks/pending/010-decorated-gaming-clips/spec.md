# Spec CK-010: Decorated gaming clips

- **Written:** 29 December 2026
- **Research last checked:** 29 December 2026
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
- EditKaro's shelf on the owner's laptop holds 33 sounds and **no memes yet** (checked 29 December 2026).
- Vidur's private collection on the same laptop has 508 memes with a description (the line, the meaning, the feeling,
  when it fits and when it does not) and about 5,850 short clips with no description. Good enough for the trial.
- ClipKaro is public, so memes are never in the repo: each user has a folder of their own, like `sounds/`.

### The evidence
The trial's stream: `output/lucia-ne-toh-had-kar-di-gta-6-chapter-1-v2963910360/` (2 h 34 min, 44 clips picked, the full
video still there). Keep its `source/` until the trial is decided.

## The plan
**Phase 1: the trial (one window, after CK-009).**
1. **Which videos.** `kind.fun_ok(project)`: true for gaming. For anything else only when project.json says
   `"entertainment": true` with a reason. Claude writes that after reading, when the person mostly watches and reacts to
   funny videos; in doubt it is no. Everything else gets no decoration, and the code refuses marks on it.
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
5. **The meme folder.** `memes/<feeling>/` with a `memes.json` (what it says, when it fits, when not, where it is from),
   git-ignored. For the trial: 40 to 60 memes from Vidur's collection, each one looked at. Sounds come from `sounds/`; a
   film's own sound only when its line is the joke.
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
  free sounds are safer than film clips with their own sound. Say this in the report.
- **Taste:** a wrong meme is worse than none. That is why the owner decides on real clips.

## Changes while building
None yet.
