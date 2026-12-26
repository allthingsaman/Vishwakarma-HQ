# Spec VD-002: Vidur watches for new repos and tech that would improve a Vishwakarma project

- **Written:** 22 December 2026
- **Research last checked:** 23 December 2026 (phase 2: Meta's fields, the text reader on the server, GitHub's limits)
- **Code:** Vidur's repo (Advisor-Vidur), a new branch from the VD-001 branch once that is deployed

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. Search online for anything newer: free strong models, their limits, GitHub's and Meta's APIs, small text readers (OCR).
2. Check that the facts below still hold, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know

### Research (all tested on 22 December 2026)
- **The Instagram page can be read** through Meta's official API with Vidur's own login (Business Discovery, as
  `radar._discovery` does): caption, time, link, views and the Reel's cover picture (`thumbnail_url`). The Reel's video
  file is not given. About 5 posts a day; captions never hold a link, and about 1 in 6 names no repo.
- **The cover holds the link.** The page's Reels start on the repo's page in a browser, so the address bar shows
  `github.com/owner/name`. A plain text reader (rapidocr, ClipKaro's `subtitles.py` uses it) read 4 of 4 exactly, in
  about 2 seconds each, with no AI call. The page's YouTube channel puts the repo's name in each title: a second way.
- **GitHub's trending list** loads without a login. Its API gives README, file list, code, commits and people: 60 calls
  an hour without a key.
- **The judge:** 14 real repos against facts about the six projects, the answers fixed first, one run:

  | Model | Right | Wrong suggestions |
  |---|---|---|
  | Nemotron 3 Ultra (NVIDIA, free) | 12 of 14 | 0 |
  | gpt-oss-120b (Groq, free) | 8 of 14 | 4 |
  | Nemotron 3.5 Super (NVIDIA, free) | 8 of 14, 5 with no answer | 0 |
  | four other big models on NVIDIA's free service | no answer within 50 seconds | - |

  Gemini was not tested: its free calls are used up by the memes every day.
- **NVIDIA's limit:** 14 calls at once were partly refused (429); 8 seconds apart, none. No daily limit is published;
  Vidur makes about 270 calls a day there with no error. The second NVIDIA key is unused. The free service is for trying
  things out and can be busy: on 22 December every picture call was refused for a while (503). So nothing here may
  depend on one service.

### The code today
- `vidur/scout/watches.py`: the watch engine (`OWN`, `make`, `timed`); a watch with nothing new sends nothing.
- `vidur/scout/news.py`: tech news at 10 AM from Hacker News and Google News, with a "why it matters" line from the
  headline only. It never compares a story with a project.
- `vidur/publish/radar.py` `_discovery`, `watched`: reads other Instagram pages, with rests after refusals.
- `vidur/ai.py` `ask_json`, `ai.meme_spare` (Nemotron 3 Ultra); `vidur/keys.py`; `vidur/collect/github.py`.
- `vidur/buttons.py`: cards with buttons in his chat.

### The evidence
`Vidur/private/reports/repo-watcher-test-2026-12-22/` (local only: the repos' names, the answer key, every raw answer).

## The plan

**Phase 1: the project cards and the judge, on the laptop. Nothing is deployed.**
1. One card per project in `private/cards/projects/`: what it has, which tool does each job and why that one was chosen,
   what was tried and rejected, what it still needs, what it can't use (no Mac, 4 GB graphics card, a server with no
   graphics card, zero rupees, three languages). Written from each project's README, CHANGELOG and docs, checked by the owner.
   Tulika's card holds nothing from its private plan that shouldn't reach an outside AI service.
2. `vidur/scout/repos.py`, the judge in four steps, cheapest first:
   - **Code gate, no AI:** seen before, no licence, archived, a paid service or a Mac needed.
   - **First look:** README and card facts → already have / doesn't fit / worth a look. Must name what the project uses today.
   - **Deep read, only for "worth a look":** the file list, the main code files, commits, people, age. Is there real code, or
     text around a paid product? Does the code do what the README claims? Read as text through the API: never cloned,
     installed or run.
   - **The doubter:** a second call told to prove the find is useless or already built. Only what survives is sent.
3. Role `ai.scout_judge`: Nemotron 3 Ultra; calls at least 8 seconds apart; second NVIDIA key first. When it is down the
   repo waits for the next run. No weaker model steps in, because a weak judge suggests what we already have.
4. The test: about 40 repos (30 posts and a day's trending list), answers fixed first, plus traps: things a project already has.
   Refine the cards and prompts until the pass mark in task.md holds. A fresh reviewer reads every answer.

**Phase 2: the watcher on the server.**
5. Finding the repo: caption name → cover's address bar by OCR (else the AI that sees pictures) → the YouTube title. Then GitHub
   must confirm that the repo exists and fits the caption. Unsure: marked "not found", never guessed.
6. `repos` joins `watches.OWN`: collected through the day, judged at night away from the 1 AM job, a card in the morning only when
   there is a find. DB table `repo_finds` (repo, source, day, verdict, project, why, his answer).
7. The card and its buttons. "Make it a task" keeps it on a list that the next Claude window reads: Claude checks the find once
   more, then writes the task in Vishwakarma-HQ. "Not useful" becomes a lesson for the judge.
8. The Sunday review gets one line: how many were looked at, sent, and why the rest were not.
9. Chat path: `/repos`, `/repos new`, "check this repo <link>", on/off through `/watches`.
10. The health card warns when the page can't be read for 2 days, or a project's version is newer than its card.

**Phase 3: tech news,** when the owner has given his sources. The 10 AM list stays; its stories also go through the judge, and
only a real fit for a project is marked. New sources are added in the settings.

## Tests
- Unit tests with made-up data: `tests/test_repos.py` (caption and address reading, the gate, each verdict, the doubter, a busy
  service, a README that tries to give orders), `tests/test_scout.py`, `tests/test_buttons.py`, `tests/test_db.py`.
- The real check: step 4, then three days on the server that only write to a log, read by Claude before the first card is sent.

## Docs to update
`docs/building.md`, `docs/capabilities.md`, `CHANGELOG.md`, `settings/vidur.example.yaml`, `CLAUDE.md`, `manual-tests.md`,
`../HANDOVER.md` and the memory note.

## Cost and risk
- Zero rupees. About 10 to 20 NVIDIA calls and under 100 GitHub calls a day (estimate), no Gemini. The server has 10 GB of memory
  free and a load of 0.3; OCR needs a small extra library there, to be measured first.
- The free judge missed 2 of 14 useful repos in the first test. Missing one is cheaper than sending junk; the test in step 4
  shows if better cards fix it.
- READMEs are strangers' text and may carry hidden orders. The judge has no tools, and its answer is only ever shown.
- Meta may stop giving the page or the cover: then GitHub's trending list still works.

## Changes while building
**Phase 1, 22 December 2026** (Vidur's branch `vidur-1.23.0`, on top of 1.22.0; nothing deployed):
- **The main NVIDIA key first, the next one only when it rests**, not "second key first": the owner's rule of 9 December
  2026. The judge makes 10 to 40 calls a day, so the main key has room, and no special code is needed.
- **Finding the repo, on 58 real Reels:** the address was read right on 58 of 58 (0.5 s each on two processor threads), and
  GitHub confirmed 56; the other two repos no longer exist there. One search call of GitHub confirms several repos at once
  and repairs look-alike letters (l and I, 0 and O). Two Reels showed a translated page and two a model's page on a model
  site: both are handled. So the page's YouTube titles aren't needed.
- **Code picks the telling lines** (memory, languages, systems, money, licence) out of the whole README, because what
  decides is often far down. The pages of models a README names are read too: they hold the weights' own licence.
- **The judge must copy the card line a repo touches, and code checks that the line exists** in that project's card.
- **A close call is asked three times and the middle answer counts:** the same repo got 6 of 10 in one run and 4 in the next.
- **A list of links is never a message**, only a line in the Sunday list, as are other near misses (5 of 10). A fresh
  reviewer called such lists homework, not an improvement.
- **Finds for a project on hold are marked** (`on_hold`), so the owner can choose: now, or when the project goes on.
- For phase 2: finds that meet the same need go out as one message.

**The tests, 22 and 23 December 2026** (answers fixed before each run; the server's own model; three fresh reviewers labelled
207 repos without seeing the judge's answers: 5 "send", 20 "maybe", 182 "no"):

| Repos the judge had never seen | Wrongly sent | Useful found |
|---|---|---|
| 60 | 0 of 47 | 2 of 4 |
| 96 | 1 of 75 | 1 of 4 |
| 62, what GitHub's search gives first for each open need (nobody picked them) | 2 of 45 | 2 of 3 |

So the goal "3 of every 4 useful ones found" was not met in any single run. Each run led to general fixes:
- **A model's page is judged on its weights**, not on code it doesn't have; the first reader's open questions and every line
  about Hindi reach the code reader; a licence GitHub can't name is read, not taken for "none".
- **Every step reads the facts of the owner's machines.** Without them the judge made up a graphics chip.
- **The gain must be a line that really stands in the repo's text**; code checks it. A find he already knows, or whose first
  step can't be done on his machines, is stopped by code.
- **Two tiers instead of one line** (his yes, 23 December 2026): a message only from 7 of 10; a 6, a list of links and every
  find for a project on hold go into one short Sunday list. The size moves by about one between runs, so one line either
  sends weak finds or loses good ones. With the two tiers: 2 messages, none of them a reviewer's "no"; 15 finds for the
  Sunday lists, 4 of them a "no". Of the 5 "send" repos 1 comes as a message, 3 on a Sunday, 1 is turned down.

**Phase 2, 23 December 2026** (Vidur 1.23.0; the plan's steps 5 to 10 are in Vidur's `docs/building.md`, section 3.31):
- **The text reader on the server, measured first:** 1.5 seconds a cover on one core, 365 MB of memory while it runs, 272 MB
  of disk in a Python folder of its own. 23 of 23 repos on the newest covers were found, one after GitHub repaired a letter.
- **No picture AI as a backup for the text reader.** The free one answered "busy" on every call for two days, and the
  text reader didn't need it. When no address is found the post counts as "not found".
- **A new kind of post:** a daily "top 10" of pictures names its repos only in the caption. Those names are taken from
  GitHub's own list, or looked up when one repo of exactly that name stands far above the rest (10 of 10 right).
- **One job of its own** (3 to 6 AM, after the 1 AM learning) collects and judges; the morning's card goes out with the other
  daily lists. Six new repos took the judge five minutes.
- **One message per need, at most three a morning.** A need that had a message in the last 30 days goes to the Sunday list.
- **"Not useful" reaches only the last reader**, for that project. Until there is one, the prompt is word for word the
  tested one.
- **A fresh reviewer read the code** before the deploy and found seven weak spots (an outage that could empty the waiting
  list, a failed call taken for "gone", numbered points taken for a list of repos, and others). All are fixed, with tests.

**A new judge, 26 December 2026** (Vidur 1.24.2, section 3.34 of `docs/building.md`): the free model was closed by its maker on 23
December. Four free models were tried on the labelled repos. The two small Google ones sent nearly nothing at their own
setting; told to think longer, one of them sent 5 of the 43 deciding repos (the reviewers: three "send", one "maybe", one
"no") and none of 125 ordinary ones. It is strict and misses useful ones, as the old judge did. Log only until its first
nights are read.
