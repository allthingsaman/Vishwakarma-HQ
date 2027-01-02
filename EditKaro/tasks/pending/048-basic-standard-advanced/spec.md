# Spec EK-048: Three modes: basic, standard and advanced

- **Written:** 28 Dec 2026
- **Research last checked:** 30 Dec 2026
- **Code:** EditKaro, built on `develop`, after EK-045

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Start here: phase 2 (two fresh windows)
Read [NEXT.md](../../../../NEXT.md), "Rules for every window", and the task's "Result" with "What phase 2 needs".

**2a, the guides** (no graphics card, nothing needed from the owner; best after EK-054 phase 2 and EK-055 are joined): steps 9 to 11 of the plan, without the numbers.
- Work in your own copy of the code (`ek-048-2a`).
- Every page of `docs/` is read against what the program does now, page by page; `tests/test_docs*.py` finds wrong commands, not wrong sentences. What was built since 2.5.0 stands in `CHANGELOG.md`, "Unreleased".
- `docs/modes.md` is written with the table from the code. Where a measured number belongs, the page says "not measured yet".
- One fresh helper at the end reads README, `docs/modes.md` and BE-SMART-USER.md as somebody who never saw EditKaro, and says what it did not understand.

**2b, the measuring** (the graphics card, 7 to 9 hours): step 8.
- **The recording is a new one of the owner's, about 10 minutes, with films named in it.** Never a finished video edited again only as a test (his rule): the advanced version is the video he posts, standard and basic are made beside it from the same clean cut.
- The short piece of a stream: 20 minutes of a stream recorded after 2 January 2027. None there: left out, and the pages say so.
- Time from `timing`, tokens from `D:/EditKaro/tools/night/used.py "<start>"` (one window at a time, or the numbers mix). Then the numbers go into the pages of 2a.

## Step 0: research again (always, before any code)
1. Check that the switches and the measured numbers below still hold.
2. Read how ClipKaro's three modes are written (its README, "Three modes", and its `docs/usage.md`): the two apps use the same words.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Measured (28 Dec 2026, from the session files; tokens written and read new)
- **Film review** (24 minutes recorded, 16 finished): 12.8 million (2.3 written, 10.5 read). B-roll 8.5 of it: helpers 6.9 (71 judges, 17 researchers, 1 planner), the leading window 1.6. The critic's six helpers 0.6.
- **Eight stream videos:** 5.5 to 10.9 million each, 7.4 on average. In the editor's own part: jokes and polish 50 % of what is written, the cut 10 %, everything after the critic's first look 39 % (54 % of what is read).
- Read again from memory: 50 to 140 million an edit, much cheaper, shown apart.
- **Estimates, to be replaced by measuring:** basic about half of standard; standard about the stream numbers; advanced the most.

### The code today
The switches exist, each by itself (`settings.json`, `project.json`, `docs/usage.md`): `"research"` (`"quick"`), `"critic"`, `"min_score"` 9.5, `"max_fix_rounds"` 3, `"graphics"`, `"proof_cards"`, `"gaming_fun"`, `"stop_at_clear_match"`; from EK-045 `"joke_versions"`.
"B-roll only where I name someone" is a wish the planner follows, not a switch. How often the stranger (`editkaro-viewer`) looks is written in the polish skill ("at most twice"). Nothing records which way a video was made.

## The plan
A commit after every step.

### Phase 1: the modes
1. `modes.py`: one table, mode -> values of the switches. New switches where one is missing: `"broll_only": "named"`, `"viewer_looks"` (0, 1, 2), `"joke_designs"`.
   - **basic:** named only, `"research": "quick"`, no critic, no viewer, plain written jokes, no proof cards unless asked.
   - **standard:** as today without researchers (the library and the search steps stay), one look and one round of repairs, one viewer.
   - **advanced:** researchers, up to three rounds until 9.5, two viewers, three versions of a joke.
2. **Who wins:** a wish in the message, then project.json, then `settings.local.json`, then the mode, then the default. `settings()` keeps one door: the mode is laid under what the user set himself.
3. `"mode"` in settings (default `"standard"`; `"off"` = as today) and in project.json, fixed when the project begins; it can also be written for each kind: `{"default": "advanced", "gaming": "standard"}`. Old projects without one: `"off"`.
4. Words in the skills: basic / quick / "save my limit"; standard; advanced / deep / "best quality". The first message names the mode and what it leaves out. Changed in the middle: only the steps still to come.
5. The measured checks (cut, sound, loudness, private data, captions) read no mode; a test holds that.
6. The owner's copy: `settings.local.json` `"mode": "advanced"`, and the line in his preferences.
7. `timing` says the mode. `python run.py usage <project>`, only if it is easy from Claude Code's own session files: tokens for each step, so users see their own number. If not, `/usage` before and after stays the advice.

### Phase 2: measure, then write
8. One recording of about 10 minutes that has film names in it, edited in all three modes, and one short piece of a stream. The numbers go into the docs with the date and the computer.
9. `docs/modes.md`: the table, what stays the same, which one for whom, the measured numbers, an example of the same 20 seconds in the three modes (a GIF, `docs/media/make_demos.py`).
10. README (the table, short), BE-SMART-USER.md (section 2 around the modes), `docs/usage.md`, `docs/user-guide.md`, `docs/code-tab.md`, `docs/requirements.md`, the setup guide (PDF, 2 pages stay 2 pages).
11. **The whole docs before the release:** every page of `docs/` against the code; what is old is corrected, plans that are done say so at the top. `docs/test.md`: open boxes that the finished videos have answered are ticked.

## Tests
- `tests/test_modes.py`, with made-up Ramayan projects: each mode's switches; a wish wins over a setting, a setting over the mode; `"off"` gives today's values one by one; a kind with its own mode; the checks are the same in all three; an old project stays as it was.
- `tests/test_docs.py`: the table is the same in `docs/modes.md`, the README and the code.

## Docs to update
Listed in phase 2; CLAUDE.md, CHANGELOG.md and the skills too.

## Cost and risk
- Phase 1 is one window. Phase 2 edits three small videos: the usage of about one full edit, and some hours of the computer.
- The risk is a basic mode that looks cheap. So the first message says what is left out, and one word brings it back.
- A second risk is that the owner's next video changes by itself. His copy is set to advanced in the same commit that brings the modes.

## Changes while building
(research last checked: 30 Dec 2026; the words are ClipKaro's: "Quick (basic)", "Standard, say nothing", "Deep (advanced)", "Not sure? Use Standard")
1. **Not `settings(pdir)` but `modes.value(pdir, switch)` beside it.** The mode is only looked up where a switch of the table is read. So a check can't follow a mode by accident, and nothing else in the app had to change.
2. **`"research": "library"` is new, instead of `"quick"` for basic.** "Quick" also switches off the library and the look for newer footage, and the task says "the library first" for basic and "the library and the search steps stay" for standard. In "library" no helper
   researches: code gives every person and film an empty answer, and the search goes its usual way (library, newer official footage, the place's own steps). "Quick B-roll" still means what it meant.
3. **A fourth new switch, `"gaming_music_looks"`.** The task's table gives music and effects over the picture only from standard on, and no switch did that.
4. **`min_score` is not in the table.** The bar is the same in every mode; only the number of rounds differs. In standard an edit may therefore end under 9.5, and the message says the honest score.
5. **What is done stays.** Changed in the middle: a place that was searched, a joke the judge chose, a drawn joke that is built, a proof card with its page, a researcher's answer: all stay. `mode` names the one thing that is half done (a critic who had begun).
6. **`"asked": true`** on one entry brings back one thing the mode leaves out (a clip where nobody is named, one song, one drawn joke). The task asks for this: "one word brings it back".
7. A note for basic that the spec didn't have: `broll --check` lists places where the name isn't said just before (it came out of the look at the real film review).
8. A project of a stream made before the modes gets today's setting for the videos made from it from now on.
9. `python run.py usage <project>` is left out (part 3).
