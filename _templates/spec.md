# Spec <ID>: <the task in a few words>

- **Written:** <date>
- **Research last checked:** <date>
- **Code:** <the project's repo>, built on <the branch its CLAUDE.md asks for>

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
<What was found online, with links and dates. What it means for us. What is still unknown.>

### The code today
<The files and functions involved (path:line in the project's repo), and why they do the wrong thing now.>

### The evidence
<Local files that show the problem, by their path only. Never copy private material into this repo.>

## The plan
<Numbered steps: which file, what changes, the names of new settings with their defaults. One commit per step.>

## Tests
- Unit tests: <which file; made-up examples, never real private material>.
- The check on real files: <on a copy, never the original; what it should find>.

## Docs to update
<The project's docs, skills, CHANGELOG.md, CLAUDE.md when a command or setting changes.>

## Cost and risk
<Rough time for a fresh window, Claude usage, heavy jobs (one at a time), what could go wrong.>

## Changes while building
<Empty until building. Each change: what, why, the source.>
