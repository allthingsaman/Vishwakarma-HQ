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

### The code today
None. `docs/plan.md`, sections 1 and 9, has the plan of the folder: plain files after every step. Phase 0's tests stay as they are.

## The plan
A commit after every step.
1. **The frame:** `run.py` and a package `tulika/`, plain Python with nothing to install, UTF-8 on Windows, Linux and Mac. A film is a folder `output/<film>/` (git-ignored). `CLAUDE.md` for the repo: the rules that are not private.
2. **The files:** `idea.json` (his words, length, language, feeling, for whom), `story.json` (the two sentences, the ending, the scenes: place, who, what happens, each spoken line with an id and its speaker, what is heard, the
   feeling), `story.md` and `story.html` made from it by code.
3. **The skill** `story-desk`: at most three questions; two sentences first; the ending before the middle; then the scenes, by the playbook's rules. Hindi in Roman letters or Devanagari, as he likes to read it. Every line sounds spoken.
4. **The reader:** a helper `tulika-story-reader`, always fresh. It gets the story alone and says what it is about, where it would stop watching, what is unclear, what it saw coming. At most two rounds of repairs.
5. **The checks by code:** the length when read aloud (words by a speaking speed; his own speed when he has recorded the test lines), one main character, every scene changes something, every speaker known, no scene without a purpose.
6. **The yes:** `run.py story <film> --approve` writes `approvals.json` with a fingerprint of the story. `need(film, 'story')` is the one door every later command goes through: no yes, or another fingerprint, and it stops with one plain
   sentence. A change after the yes shows only the changed lines.
7. **The page:** `story.html`, opened by a double click: large letters, scene by scene, a number at every line, so that he can say "line 12". No server.

## Tests
- `tests/`, with made-up stories: the door is shut without a yes, open with it, shut again after one changed letter; the length; a speaker nobody introduced; Hindi letters survive every file; a film's name with spaces.
- One real run with the owner's first idea.

## Docs to update
README, CHANGELOG.md, `docs/usage.md` (new, one page), the state in this repo's `TulikaAI/README.md`.

## Cost and risk
- One window, no money, no graphics card (est.).
- The risk is a correct but dull story. Against it: the ending first, the fresh reader, and his own change at the two sentences, when a change costs nothing.

## Changes while building
