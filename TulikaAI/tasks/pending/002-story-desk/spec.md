# Spec TA-002: The story desk

- **Written:** 29 Dec 2026
- **Research last checked:** 26 Dec 2026 (TA-001)
- **Code:** TulikaAI, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Ten minutes: anything newer about writing short stories with a model, above all in Hindi. Put today's date above.

## What we know
### Research (TA-001, in the TulikaAI repo)
- `data/filmmaking-playbook.md`: the 12 steps of every film, 14 story rules, the part for narrated stories, the checklist. `docs/knowledge/filmmaking.md` explains them.
- `data/earning-rules.md`: 27 checks. For the story they ask for a clear arc of its own; the same story with new names counts as a copy.
- `docs/knowledge/what-exists.md`: very few tools stop for a yes to the story. That stop is Tulika's strong side, so code holds it, not a sentence in a prompt.
- `docs/knowledge/earning-from-ai-videos.md`: a reviewer must be able to see that a person made the film. So every version of the story and the owner's
  own change requests are kept. The same page has the writer's checklist for a story that was inspired by a published one.
- `docs/knowledge/ai-filmmaking.md`, "Voices": a voice model wants Hindi in Devanagari, English words in Latin letters, numbers as words, one sentence at
  a time. The owner may like to read Roman letters. So a spoken line has two forms.
- `docs/knowledge/code-3d.md`: code is strong at places, light and camera, weak at acting faces. The story is written for that.
- **Speaking speed is not known.** The playbook's 130 to 150 words a minute (rule 65) is our own starting point. The owner talks much faster in his
  videos (about 3.9 words a second, measured on one recording), and narration is slower than talk.

### The code today
None. `docs/plan.md`, sections 1 and 9, has the plan of the folder: plain files after every step. Phase 0's tests stay as they are.

## The plan
A commit after every step.
1. **The frame:** `run.py` and a package `tulika/`, plain Python with nothing to install, UTF-8 on Windows, Linux and Mac. A film is a folder `output/<film>/` (git-ignored). `CLAUDE.md` for the repo: the rules that are not private
   (the story first; simple words; anything that costs money: the price first, then his yes; when a label or a piece of music is unsure, the careful way and
   one line to tell him; no AI name in commits).
2. **The files:** `idea.json` (his words, length, language, feeling, for whom), `story.json` (the two sentences, the ending, the scenes: place, who, what happens, each spoken line with an id and its speaker, what is heard, the
   feeling), `story.md` and `story.html` made from it by code. A spoken line has two forms: `read` (as he likes to read it) and `say` (for a voice: Devanagari,
   English words in Latin letters, numbers as words). Code checks that both have the same words. `versions/` keeps every version of `story.json` with its date,
   and `asked.jsonl` every change he asked for, in his words: nothing there is ever overwritten.
3. **The skill** `story-desk`: at most three questions; two sentences first; the ending before the middle; then the scenes, by the playbook's rules. Hindi in Roman letters or Devanagari, as he likes to read it. Every line sounds spoken.
   - "Three ideas": three of different kinds (funny with a twist, touching, mysterious), two or three lines each, original, few characters.
   - Written for the laptop: few characters, and what a scene must tell is carried by the place, the light, the body, the voice and the sound, never by a face
     acting (playbook rule 75a).
   - His private wishes (for example what a story must never do) are read from `CLAUDE.local.md`, which stays on his computer.
   - An idea that leans on a published story: said once, at the two sentences, with the writer's checklist beside the story. He decides (warn, never block).
4. **The reader:** a helper `tulika-story-reader`, always fresh. It gets the story alone and says what it is about, where it would stop watching, what is unclear, what it saw coming. At most two rounds of repairs.
5. **The checks by code:** the length when read aloud, shown as a range (at 130 to 150 words a minute, and at his own speed once he has read one story
   aloud; until then the range is said plainly, not one number), one main character, every scene changes something, every speaker known, no scene without a purpose.
6. **The yes:** `run.py story <film> --approve` writes `approvals.json` with a fingerprint of the story. `need(film, 'story')` is the one door every later command goes through: no yes, or another fingerprint, and it stops with one plain
   sentence. A change after the yes shows only the changed lines.
7. **The page:** `story.html`, opened by a double click: large letters, scene by scene, a number at every line, so that he can say "line 12". No server.

## Tests
- `tests/`, with made-up stories: the door is shut without a yes, open with it, shut again after one changed letter; the length; a speaker nobody introduced; Hindi letters survive every file; a film's name with spaces;
  the two forms of a line that differ in a word; a change keeps the old version and his words.
- One real run with the owner's first idea.

## Docs to update
README, CHANGELOG.md, `docs/usage.md` (new, one page), the state in this repo's `TulikaAI/README.md`.

## Cost and risk
- One window, no money, no graphics card (est.).
- The risk is a correct but dull story. Against it: the ending first, the fresh reader, and his own change at the two sentences, when a change costs nothing.

## Changes while building
