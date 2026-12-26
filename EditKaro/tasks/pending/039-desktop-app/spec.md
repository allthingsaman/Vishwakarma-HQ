# Spec EK-039: EditKaro as its own app on the desktop

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
1. **The terms first:** open the pages under "How an app may use a user's Claude" again. The one on plans changed in June and in October 2026. A
   sentence that forbids what this spec does stops the phase.
2. Search online for anything newer, better or simpler: the window (pywebview), the link into the Claude app, plugins with panels.
3. Check that the facts below still hold: versions, licences, prices, and the code as it is today.
4. Better way found? Take it, and write it under "Changes while building" with the source. Put today's date in "Research last checked".

## What we know
### Research 1: how an app may use a user's Claude (Anthropic's own pages, 26 Dec 2026)
- **[Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance):** Anthropic "does not permit third-party developers to offer
  Claude.ai login into their own applications, or to route requests through Free, Pro, Max, or Ultra plan credentials on behalf of their users". An
  app may not collect or store a user's sign-in. A product may run Claude Code when it agrees to the Commercial Terms, leaves the program unchanged
  and removes no way to sign in; each user signs in with their own key or plan. The page also says nothing stops a user from signing in to the
  unchanged Claude Code with their own plan. The product's name and logo may not use Anthropic's; "runs Claude Code" in plain text is fine.
- **[Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview):** the library for building on Claude Code. For products of others: an API key, no
  claude.ai login and no plan limits, unless approved before.
- **[Plans and the SDK](https://support.claude.com/en/articles/15036540):** a person's *own* use of `claude -p` or the SDK, signed in with the plan,
  still counts against the plan. That speaks of one's own use, not of an app given to others.
- **[Monthly API credit](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers):** Max $100, Ultra $200, Team $20 or $100 a
  seat; none with Pro or Free. For the API and the SDK, not for Claude Code; not carried over.
- **[Prices](https://platform.claude.com/docs/en/about-claude/pricing)** for a million tokens in / out: Opus 5.6 $4 / $20, Sonnet 5.6 $2 / $10, Haiku
  5.5 $0.10 / $0.50. EditKaro's own rough count (`docs/roadmap.md`): 20-35 thousand tokens for an hour's clean cut, 400-500 thousand for the B-roll of
  a 20-minute review, and real use is a few times what is read and written. So: cents for a clean cut, some dollars for a full edit. **An estimate,
  not measured.** One run with `claude -p --output-format json` and a key says `total_cost_usd`.
- **[Linked billing](https://support.claude.com/en/articles/18467148)** (beta): a company's account pays for an app. Needs a server and a review;
  plans can't be linked. Not for this app.
- **[Links into the Claude app](https://support.claude.com/en/articles/14729294):** `claude://code/new?q=<message>&folder=<folder>` opens the Code tab
  with the message written, **not sent**, at most about 14,000 characters; the app asks to confirm the folder. Reported trouble: asked every time, or
  a scratch folder opened instead ([111488](https://github.com/anthropics/claude-code/issues/111488),
  [95441](https://github.com/anthropics/claude-code/issues/95441), [106542](https://github.com/anthropics/claude-code/issues/106542),
  [92210](https://github.com/anthropics/claude-code/issues/92210)). For the terminal:
  [`claude-cli://open?cwd=...&q=...`](https://code.claude.com/docs/en/deep-links), at most 5,000 characters.
- **[The Code tab](https://code.claude.com/docs/en/desktop)** has a browser pane that shows pages of this computer, and starts local servers named in
  `.claude/launch.json`.
- **[Plugins with a panel ("mods")](https://code.claude.com/docs/en/plugins/mods/overview):** a plugin can draw a pane, buttons and fields beside the
  chat (Claude Code 2.1.286 or newer in the app). They run with the user's full rights.
- **[Desktop extensions](https://claude.com/docs/connectors/building/mcpb)** (`.mcpb`): tools for the app's *chat*. They don't bring skills and
  helpers, which EditKaro lives on, and the directory takes no new ones. Not used.

**The four shapes.**
- **1, beside the Claude app: allowed, plan pays.** EditKaro never touches a sign-in: it opens a link, and reads files that EditKaro itself wrote.
  **Recommended.**
- **2, Claude Code started by EditKaro's window: not clear.** "Unchanged program, the user's own sign-in" speaks for it, "route requests through plan
  credentials on behalf of their users" against it. Don't build it on a guess. The question to send (to Anthropic's sales or support form): *"Our
  free, open-source desktop app edits videos on the user's own computer. It would start the unmodified Claude Code that the user installed and signed
  in to with their own plan, in the background, and show its progress. We never see or store credentials and don't pay for usage. Is that allowed
  under the Commercial Terms, or must such an app use API keys only?"*
- **3, the user's own API key: allowed, paid by use.** A small extra once shape 2's code exists; the key stays in the user's own file, never in the repo.
- **4, a panel in the Claude app: allowed, plan pays.** Young, and it lives only while a session is open. Phase 4.

### Research 2: the window
| | Size | Licence | For us |
|---|---|---|---|
| **[pywebview](https://pypi.org/project/pywebview/) 6.2.1** (15 Apr 2026) | 0.5 MB, plus its bridge to .NET | BSD-3 | Python, like EditKaro. Shows our pages with the WebView2 that Windows has. Gives the **full path of a dropped file** ([`pywebviewFullPath`](https://pywebview.flowrl.com/examples/drag_drop)), which a browser hides |
| [Tauri](https://v2.tauri.app/start/) | from 0.6 MB | MIT / Apache 2.0 (check) | needs Rust and a second program that starts Python |
| Electron | about 100 MB and more (no official number found) | MIT (check) | brings a whole browser and Node.js |
| Edge or Chrome with `--app=<address>` | nothing | - | no paths of dropped files; the fallback when pywebview fails |

**Choice: pywebview.** WebView2 [is part of Windows 11 and on nearly every Windows
10](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution); a missing one is fetched by a 2 MB installer from Microsoft.
pywebview also [needs .NET Framework 4.6.2](https://pywebview.flowrl.com/guide/web_engine) or newer, which Windows has. To check in Step 0:
`pythonnet` for Python 3.13. The laptop has WebView2 159.

### Research 3: installer and signature (for phase 3)
- **[SmartScreen](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)** (Microsoft, Aug 2026): unsigned:
  "Windows protected your PC", the user must choose "Run anyway", again at **every** new version. Signed: still a warning at first, with the
  publisher's name, until enough people have installed it. The expensive EV certificates don't help any more. Smart App Control can block an unsigned
  program completely. No warning at all: only through the Microsoft Store.
- **[Azure Artifact Signing](https://learn.microsoft.com/en-us/azure/artifact-signing/quickstart):** $9.99 a month, but single developers only from
  the USA or Canada, and organisations only from a list of countries that leaves out many, India among them.
- **[SignPath Foundation](https://signpath.org/terms):** free for open source. Their name stands as publisher, two-step sign-in for everybody, the
  build made from the public repo, no closed parts. EditKaro is MIT; they decide.
- **Microsoft Store:** [free for single developers since Sep
  2025](https://blogs.windows.com/windowsdeveloper/2025/09/10/free-developer-registration-for-individual-developers-on-microsoft-store/), and
  Microsoft signs MSIX packages itself. But an MSIX program can't write into its own folder, and EditKaro does so everywhere (`output/`, `.venv`,
  `settings.local.json`). A bigger change; look at it when many people want the app.
- **[Inno Setup](https://jrsoftware.org/isorder.php):** free to use, a paid licence is asked of commercial users, not required. Installs for one user
  without administrator rights (from memory: check).
- EditKaro's `.venv` is 2.5 GB on the laptop, most of it NVIDIA's libraries; ffmpeg's full build is GPL. So the installer stays small and *fetches*
  them, as `install.py` does.

### The code today (`EditKaro/editkaro/`)
- **Pages there are:** `studio_server.serve` (224; Starlette and uvicorn, a free port, a key in the link, then a cookie; 127.0.0.1 only, checks Host
  and Origin), `boardserver` (`storyboard --open` and `--first --open`; ports 8710-8790, ends when he sends, prints the answers so that Claude is told
  at once), and the same `Board` for `stream --open` and `shorten --open`. Both open the browser with `webbrowser.open` (`studio_server.py` 231,
  `boardserver.py` 270): the only two places.
- **What runs, and for how long:** `run.py`'s `timed` writes a line to `output/<project>/timing.jsonl` when a command **ends**. While it runs nothing
  says so; the command tells its project through the file named in `EDITKARO_CLOCK` (`common.clock(project=...)`).
- **Where a project stands** is spread over files: `project.json`, `transcript/words.json`, `takes.txt`, `cut.json`, `timeline.json`, the plan
  (`brief.path_of`, `brief.approved`), the storyboards (`storyboard.page_paths`: `first.html`, `first-replies.json`, `replies.json`),
  `questions.load`, `final.look` (an export that waits).
- **Without Claude** these already work: `ingest`, `takes`, `resolve`, `final`, `studio`, `cleanup` (its list), `timing`, `gpu`, `login`. The cut, the
  plan, B-roll and polish need Claude.
- `web/studio/` has the look to follow. `starlette`, `uvicorn` and `httpx` (for tests) are installed.

### The evidence
`docs/code-tab.md`: six steps for the first time and four for every video, among them "don't drop the video into the chat".

## The plan
### Phase 1: the window (one window of work, useful by itself)
`python run.py app` opens it; `app --shortcut` puts an icon on the desktop and in the Start menu (`pythonw`, so no terminal shows). New:
`editkaro/desk.py` (what the window knows), `desk_server.py` (its pages, copied from `studio_server`'s safety), `web/desk/`.
1. **Where a project stands:** `desk.stage(pdir)` reads the files above and gives one of about ten answers with a plain sentence and the next button
   ("the plan waits for your yes"). Only reads. Unknown or half-written: "working". A test per answer.
2. **What runs now:** `timed` in `run.py` also writes `~/.cache/editkaro/now/<pid>.json` (command, start, the clock file) and removes it at the end;
   the window shows it with the minutes it took last time (`timing.jsonl`, `estimate`). A dead process is ignored. A failure here never stops a
   command.
3. **The home page:** a drop area; the projects with a picture, their stage and one button; what runs. Refreshed every 2 seconds from the files. In
   the look of the studio, readable on a small laptop.
4. **Drop a video:** its path, length and size are shown (`probe`); two files at once: "one after another, or at the same time (camera and screen)?".
   Choices: just the mistakes out / the full edit; the language (automatic). Then **"Hand it to Claude"**: the message
   (`edit the whole video: "<path>"`) through `claude://code/new`, with the EditKaro folder. Beside it always "Copy the message", with one picture of
   where to paste it: the link has known faults. No Claude app: how to get it (`docs/code-tab.md`).
5. **The pages inside the window:** one function `common.show_page(url, project, kind)` replaces the two `webbrowser.open`. With the window open it
   writes the address (it holds the page's key) to `~/.cache/editkaro/pages/`, readable by this user only, and the window shows it as a tab; else the
   browser, as today. So Claude's side doesn't change at all: the same command waits, ends and prints the answers.
6. **Buttons that need no Claude:** Open in DaVinci Resolve (`resolve`), Review (`studio`), Make the upload video (`final`), Open the folder. One
   heavy job at a time: greyed out while something runs, with the reason. Clean-up shows its list and asks, as always.
7. pywebview joins `requirements.txt` for Windows only. Missing or failing: `app` opens the same page with Edge's `--app`, and the drop area becomes a
   "Choose a file" button (Python's own dialog).

**Done when:** the list in task.md; a full pass with the sample project, the window opened, closed and opened again in the middle.

### Phase 2: every answer in the window (one or two windows of work)
1. The plan as a page (`brief <project> --open`), made like the storyboard's: the lines, a box for each, "Yes, start" and "Change this". Printed for
   Claude when sent. The same for the open questions, the blur's before and after, and the yes to a style card.
2. What Claude can't be told by a waiting command (new wishes, "make it 10 minutes") becomes a ready message: again the link and "Copy".
3. The settings people really change, in plain words, written to `settings.local.json`; his brands; the YouTube login file (`login "<path>"`: dropped
   in, never shown).
4. A Windows notification when something waits for him or an edit is done.
5. The skills say it once: when the window is open, don't tell him to look in the browser.

**Done when:** a full edit of the sample needs the chat only for pressing Enter.

### Phase 3: a real installer (two windows of work, and the owner's decisions)
1. `EditKaro-Setup.exe` (Inno Setup, for this user only): puts the program there, gets Python 3.13 and ffmpeg when missing, runs `install.py` with a
   progress page in plain words, asks before every big download (NVIDIA's libraries 1.5-2.5 GB), makes the icon. Never into a folder that OneDrive
   copies.
2. Built by GitHub from a tag (`windows-check.yml` shows how; the owner pushes it, never Claude), so anybody can compare it with the source; its
   checksum on the release page.
3. Signed the way the owner chose, or unsigned with an honest picture of the warning and what to press.
4. Uninstall: asks what happens to `output/` (his edits) and says how large it is. Default: keep.

**Done when:** a clean Windows (GitHub's machine, then a real second computer) goes from the download to the sample edit without a terminal.

### Phase 4: updates, and one window less (one or two windows of work)
1. "A new version is there" (the latest release, asked once a day at most, can be switched off: `"app_update_check"`), what is new in three lines, one
   button. Never while an edit runs; the old version stays until the new one has passed `test`.
2. Then **one** of these, by the answers there are: EditKaro's panel inside the Claude app (shape 4, as a plugin), or Claude Code started from the
   window (shape 2, only with Anthropic's written yes), and the user's own API key (shape 3) with its cost shown before and after every edit.

One commit after every numbered step.

## Tests
New `tests/test_desk.py`, with Starlette's test client as in `test_studio.py`. No real window in the tests.
- Every stage from made-up project folders; broken and half-written files.
- Safety: wrong Host, wrong key, foreign Origin, a path that isn't a video, a project name with `..`. The page never sends paths back except the
  dropped one, and starts only commands from a fixed list.
- The message and the link: spaces, `&`, `#`, Hindi letters and quotes in a path.
- `now/`: a command that fails, is stopped, or whose process is gone.
- `show_page` with and without the window; storyboard answers arrive as before.
- By hand: Windows 11 at 125 and 150 % size, a second screen, the window closed in the middle of a job.

## Docs to update
`README.md` (two pictures), `docs/installation.md`, `docs/code-tab.md` (the window beside it), `docs/user-guide.md`, `docs/usage.md` (`app`),
`docs/architecture.md`, `docs/research.md` (the choices above), the full-edit, storyboard and studio skills, `run.py`'s help, `CLAUDE.md`,
`CHANGELOG.md`.

## Cost and risk
- **Honest size: about six windows of work, with the owner's decisions in between. One night brings phase 1.**
- Phase 1 adds one small package and no Claude usage.
- **The link into the Claude app** is the weak point: not ours, with open faults. That's why "Copy the message" is always there. It wasn't tried for
  this spec: try it first, before building step 4.
- **Terms can change.** Shape 1 depends on nothing but a link and the user's own app.
- **Two places to answer** (chat and window): the first answer counts, the other one says "already answered". Files decide, never the window's memory.
- **A page that can start commands** is a door. Only this computer, a key, a fixed list of commands, no free text into a command line.
- pywebview is made by a small team. The pages are ordinary web pages, so another window can show them.

## Changes while building
