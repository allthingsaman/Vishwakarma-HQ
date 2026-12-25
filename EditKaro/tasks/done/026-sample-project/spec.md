# Spec EK-026: A sample project to try, and a guide for the Claude app's Code tab

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked".
2. Check that the facts below still hold: versions, limits, licences, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- **Voice: Kokoro-82M** (Apache-2.0, small, runs on the processor). It has Hindi voices, and `kokoro-onnx` 0.6.1 runs on Python below
  3.14. How it says Hinglish: not heard yet. A Hinglish version made by others is marked Apache-2.0 too, but was trained on
  recordings whose licence is unclear: not used.
- **Real recordings** in Hindi under an open licence: the ones found are CC BY-SA (whoever changes them must share under the same
  licence). Not worth it for a sample.
- **Pictures:** NASA's own photographs are generally free of copyright; Wikimedia Commons marks public domain and CC0 for each file.
- **The Claude desktop app:** its Code tab works on a folder of the computer, as the terminal does; the normal chat doesn't. Read its
  page again at Step 0: this changes often.

### The code today
- `docs/media/mascot.png` (the clapperboard), `docs/media/make_demos.py` (makes the README's pictures).
- `mine/` in a project holds the owner's own files, which come before any search: the sample's pictures go there.
- `.github/workflows/windows-check.yml` installs and tests on a real Windows computer for each change: `sample --check` fits there if
  the transcription is fast enough.

### The evidence
None yet: no one outside has tried it.

## The plan
1. The script, about 90 seconds: a greeting, two facts about the Moon landing, one about the Taj Mahal, a goodbye. On purpose: a line said
   three times (the last one right), a sentence that breaks off, "ek minute, phir se", a 6-second pause, a stutter.
2. `sample/make_sample.py`: the voice line by line, room noise under it, the mascot with a mouth that follows the loudness, blinking
   and swaying a little, 1080p at 30 fps. It is for us: users get the finished video and never need the voice model.
3. **Stop here:** the owner hears three voices and sees 10 seconds, and gets the table of sources, licences and sizes. Only his yes
   puts the files into the repo.
4. `sample/`: `raw.mp4`, `mine/` (3 to 5 pictures), `expected.json` (what must go, what must stay), `LICENCES.md`.
5. `python run.py sample`: copies it into `output/sample/`; "try the sample" in the edit-video skill does that and makes the clean
   cut, then offers the B-roll. `sample --check` compares the cut with `expected.json`, within 0.2 s.
6. It says plainly what a mascot can't show: the blurred room, hand gestures, words behind the head. The README's GIFs show those.
7. `docs/code-tab.md`: install the app, open the Code tab, choose the EditKaro folder, "set this up", "try the sample", then "edit this
   video: <path>". With pictures of each step, and what it needs (a paid Claude plan, disk space, a graphics card: optional).

## Tests
- `tests/test_sample.py`: `expected.json` fits the video's length; the check on a right cut, a cut that kept a retake and one that
  lost a good line; every file in `sample/` has a line in `LICENCES.md`; the folder's size.
- By hand: a fresh copy in a new folder, from "try the sample" to the finished cut, timed.

## Docs to update
`README.md` (top: "try it in minutes"), `docs/code-tab.md` (new), `docs/README.md`, `docs/installation.md`, `docs/user-guide.md`,
`docs/test.md`, the edit-video skill, `run.py`'s help, `CHANGELOG.md`.

## Cost and risk
Small. A few hundred MB for the voice model on the maker's computer only. Risks: a made voice may be too clean, or transcribed too
easily, to prove much about real recordings (so it is a first look, not our only test); a voice that sounds poor would hurt
EditKaro's name, which is why he hears it first.

## Changes while building

### Step 0 (25 Dec 2026)
- **Kokoro-82M is still the choice.** `kokoro-onnx` 0.6.1 (19 Aug 2026) is the newest and runs on Python 3.10 to 3.13. Its makers say the model
  learned only from sound that is free to use, and give their four Hindi voices the grade C. Its text is written in Devanagari: Hinglish in
  Latin letters is read as English.
- **The Claude app's Code tab** was read again on its own help pages: a paid plan is needed, and Git no longer is for work on the own computer.
- **NASA** says its pictures are generally not under copyright in the USA, asks to be named, and forbids using them as if it supported
  something. The Taj Mahal picture's own page says CC0.

### Built differently
- **The guide's picture is a drawing,** and says so, not screenshots: a screenshot of the app would show somebody's own chats, and gets old quickly.
- **The words come with the sample too** (`words.json`, 12 KB). Without an NVIDIA card a processor needed 3 min 15 s alone and 17 minutes
  on a busy laptop, and heard less exactly (5 of the 6 mistakes found). With the words beside it everybody sees the edit in minutes; it says so,
  and that their own videos do take longer. `--listen` has the processor do it after all. The Windows check is quick because of it too.
- **`--check` compares the sound, not the words:** in the seconds of a mistake nothing may be heard any more, in the seconds of a good line
  nothing may be missing. So it doesn't matter how the speech model spells. Before there is a cut, it says which mistakes were found.
- **`--pictures` writes the plan by itself** from the known answers. The normal B-roll steps lay the pictures; no search and no judge.
- **The mascot is drawn 15 times a second** in a video of 30, as cartoons often are: half the size.
- **"clap board", not "clapper board":** the voice says that word unclearly.
- **New for everybody:** a source note beside an own picture may end with `licence: ...`. The credits say that, instead of "unclear" and a
  warning. The sample's free pictures needed it.
- The voice tools and models (0.5 GB) were deleted after the build. The steps to get them again are at the top of `make_sample.py`.
