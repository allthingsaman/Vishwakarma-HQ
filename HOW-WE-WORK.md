# How we work

Every real piece of work starts here as a **task** and a **spec**, before any code is written.
The owner says what he wants, Claude writes it down and researches it, the owner says yes, and then a fresh Claude
window builds it.

Why it works:
- A big problem becomes small pieces, built one at a time.
- A fresh window reads one task and one spec (a few thousand words), not a long chat. That costs far less of the
  Claude plan, and the work is easier to check.
- Every piece leaves a record: what was asked, why, how it was built, and what came out different.

EditKaro worked this way first: its tasks 001 to 014 were built from 15 to 17 Dec 2026, and they are kept in
[EditKaro/tasks/done/](EditKaro/tasks/done/).

## Where things live

| Here, in Vishwakarma-HQ | In each project's own repo |
|---|---|
| The tasks and specs, pending and done | The code and its tests |
| Each project's page: what it is and its task list | Its CHANGELOG, docs and user guide |
| The vision of the whole family | Its own CLAUDE.md: how to test, branch and release there |

How a project tests, branches and releases is written once, in that project's repo, and never copied here.

## When a task is needed

- **Yes:** a new feature, a change in how something behaves, a fix that needs research, or anything bigger than about
  an hour of building.
- **No:** a small fix of a few lines, README work, release notes, a typo. These go straight to work (still after the
  owner's yes to the change).
- **Vidur:** new features are tasks. Quick tuning of a prompt or a critic stays direct, so Vidur keeps its speed (it
  still follows Vidur's own rule: tested on the laptop first).

## Task IDs

Each project counts its own tasks, from 001, and a number is never used twice.

| Project | Code | Example |
|---|---|---|
| ClipKaro | CK | CK-001 |
| PostKaro | PK | PK-001 |
| EditKaro | EK | EK-015 (EK-001 to EK-014 were called "vision 001" to "vision 014" in EditKaro) |
| DesignKaro | DK | DK-001 |
| Gravity | GR | GR-001 (it was EK-015 in EditKaro's list until 24 Dec 2026) |
| Vidur | VD | VD-001 |
| Tulika AI | TA | TA-001 |
| Shared (two or more projects) | SH | SH-001 |

A task is a folder named `NNN-short-name` (for example `PK-002` lives in `PostKaro/tasks/pending/002-reject-a-clip/`).
It keeps its number for life, including after it moves to `done/`.

## The two files

- **task.md: what the owner wants.** In his words where possible: what, why, "done when", the way back. One page.
  This is the one he reads.
- **spec.md: how it will be built.** The research online (with links), the code as it is today, the plan, the tests,
  the docs to update, the cost and the risks. A fresh window builds from it. He can skip it.

Both start from [_templates/](_templates/).

## Research first, always

Tools change from week to week. A spec written last week may already have a better library, model or way.
So every spec begins with **Step 0: research again**: before any code, the builder searches for anything newer or
simpler, checks the spec's facts still hold, and takes the better way if there is one, writing it under
"Changes while building" with the source.

**Only the *how* is free.** A change to *what* the task does needs the owner's yes first.

## The life of a task

| Status | What happens |
|---|---|
| **waiting for yes** | The owner says "new task: ...". Claude takes the next number, writes task.md, researches online, writes spec.md, adds a line to the project's task list, runs `python3 check.py`, commits here, and waits. |
| **approved** | The owner reads task.md and says yes (or changes it). The date and his words go in task.md. |
| **building** | A fresh window opened **inside the project's folder** (its skills load only there): "Build PK-002". It reads the task and the spec from this repo, does Step 0, builds in the project's repo with a commit after every piece, adds tests and runs them. |
| **done** | The builder fills "Result" in task.md (date, commits, what came out different), moves the folder with `git mv` to `done/`, updates the project's list and its CHANGELOG, runs `python3 check.py`, and commits here. |
| **dropped** | The owner decides against it: it moves to `done/` with the reason, so the record stays. |

A big task is split into phases, one window each (like EK-010).
A done task is never rewritten; only its "Result" may get a note. A task that turns out wrong later gets a new task.

## Shared tasks

A task that changes two or more projects (for example ClipKaro and PostKaro) lives in [shared/](shared/) with an SH
number. Its "Project" line names every project it touches, and each of those projects' pages links to it.

## This repo is public

It is the link the owner gives when he shows Vishwakarma to people. So nothing goes in that should not be seen:
- no keys, logins, `.env` files or private settings;
- no channel numbers, earnings or private plans;
- no names of other creators, channels or rival tools (comparisons stay in the chat);
- private evidence (videos, outputs, his own lines) only by its local path, never copied in.

Anything that must stay on the laptop goes in a `private/` folder, which git ignores.

## Before every commit

Run `python3 check.py`. It checks that every task has both files and is on its project's list, that every link
inside this repo works, and that no key or forbidden word slipped in.

Commits here happen at three moments per task: written, approved, done. The code's own commits stay in the project's
repo. Nothing is pushed to GitHub until the owner says so.
