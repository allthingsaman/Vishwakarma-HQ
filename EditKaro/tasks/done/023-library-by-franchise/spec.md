# Spec EK-023: The B-roll library sorted by type, franchise, title and character

- **Written:** 25 Dec 2026
- **Research last checked:** 25 Dec 2026 (again while building)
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
- **TMDB** (EditKaro already uses it with the owner's free key) answered in a trial: a film's `belongs_to_collection`, and
  keywords that name a shared film universe and "anime". Its terms: credit it, non-commercial use for the free key, and
  data kept at most 6 months (`assets.TMDB_DAYS`), so a label from it carries its date and is looked up again.
- A collection is often one hero's films, smaller than the whole universe: use the universe keyword as the franchise when
  there is one, and the collection as a level under it.
- **Games are not in TMDB.** Wikidata (free, no key) has "part of the series" (P179) and "media franchise" (P8345): in a trial it
  named the series of one big game and had none for another. So some games need Claude or the owner.
- Labels, not folders, are the usual answer when one thing belongs to several groups; SQLite does this with the link table
  the library already has.

### The code today
- `libraryfirst.py`: `plan_subjects()` (233) stores a franchise only when the plan gives `subject.franchise`, and the planner's
  instructions never ask for it, so `part_of` has 0 rows. `tag_sources()` (287) labels only a subject's researched pool.
  `Snapshot.rank()` (842) and `cover()` (968) look at every moment for every place.
- `library.py`: tables `subjects`, `subject_links` (played_by, in, part_of), `source_subjects`; `backup()` (830, the last 5 kept).
- The time goes into comparing names letter by letter (`assets._close`, Python's difflib: 1.25 million calls for 142 places), not
  into SQLite: opening the library takes 0.15 s, one word search about 1 ms.

### The evidence
Measured on a copy, 25 Dec 2026: 2,208 sources, 7,399 current moments in 168 videos; 55 of the 168 have a film recorded; 142 places
in 24.6 s, 42.1 s with 5 times the moments and 65.6 s with 10 times (made-up copies under other titles).

## The plan
1. `librarytree.py`: `branch_of(title, year, kind)` -> type, franchise(s), title. Order: what the library knows, TMDB, Wikidata, else
   "not sorted yet". Asked once per title, kept with its date. Two franchises are allowed (a crossover).
2. Links in `subject_links`: film `part_of` franchise (the slot that exists), franchise `is_a` type. No new table.
3. Labels for sources: from the film recorded with it, its title (`assets.names_it`), who is in its moments, and the place it was
   searched for (`queries`, `query_sources`). Only a sure match gets a label; the rest is counted as "not sorted yet".
4. `library --tree` (`--dry` first): a backup, then one transaction; the counts of every table before and after must be equal, or
   everything is put back. `library --put <source> "<title or franchise>"` for a correction by hand, which always wins.
5. The planner names the franchise when it is sure (one line in its instructions); `record_subjects()` keeps it.
6. `Snapshot.rank()`: the place's branch first (title, then franchise, then type). No good moment there: everything, as today. A
   moment without a label is always looked at too, so a missing label can hide nothing.
7. The names: compare a name with each different "who" text once for the whole edit (2,802 texts for 7,399 moments).
8. The judge's line says the branch, so it sees at once when a clip comes from another franchise.
9. Versions: a character's subject stays one per title (as `subjects` has it now), and versions of the same character are linked (`version_of`), so
   a place that names no title may use all of them and one that names a title only its own.
10. `library --tree` ends with the thin branches: only low clips, no official one, or only moments used in the last `USED_LAST` videos. It
   is a list for EK-024 and for him, it searches nothing.

## Tests
- `tests/test_librarytree.py`, a made-up library: two Ramayan series, an anime and a game; the same first name in two
  franchises; a crossover in both; a source without a label is still found; the dry run writes nothing; a count that differs
  puts everything back; TMDB and Wikidata mocked, and unreachable.
- On a copy of the real library: time for the last plan's places before and after; how often the clip that was finally used is
  among the 3 offered, before and after; Claude looks at 20 labels.

## Docs to update
`docs/usage.md` (library), `docs/architecture.md`, `docs/assets-and-copyright.md` (what is asked of TMDB and Wikidata), the broll
skill, the planner's and the judge's helper files, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
Hardly any Claude usage: code sorts; Claude looks only at what is unsure. Risk: a wrong label ranks a good clip lower. That is
why it always goes wider, and why his correction wins.

## Changes while building
**25 Dec 2026**
- **Step 0:** nothing newer found. TMDB's terms are the same (credit, non-commercial, 6 months at most). Wikidata answers "too many" after
  about ten quick questions, so it is asked once a second. The game databases with a free key need an account, so Wikidata stays.
- **The film kept with a clip is not used as proof** (step 3 said it would be). It is the film of the video the clip was searched for, not of the
  clip: nearly every one named the same film. The place it was searched for has the same fault. What counts: the clip's own title, TMDB's own
  number on its pictures, and somebody of the film beside a title that is also a plain word.
- **The type sits on the title, not on the franchise:** one franchise can have films, an anime and a game.
- **A label keeps who said it** (the sorting, a plan, the owner) and why, so his word always wins and the sorting can be taken off again.
  That needed two new columns in two tables (library version 10). The library is copied once, by itself, before they are added.
- **More titles are known than the plans name:** also the films the researchers named, and names with a year in a clip's title, when TMDB
  knows them and at least 100 people rated them.
- **Versions got their own rows.** The library had one character per name, not one per title, so two actors' versions were mixed. Now: one version
  for each actor, or for each title when nobody knows the actor.
- **A name that is only a franchise's** ("Ramayan" without a year) brings a clip nearer, but never pushes it away: it may be a crossover.
- **Nothing good in the nearer branches: exactly the old order.** The wider clips fill up what is left of the three.
- **`data/franchises.txt`:** short names and shared film worlds, one line each, for him to add to.
- **Added:** `--tree --undo`, `--tree --again`, and `--put ... none` and `auto`.
- **The names (step 7)** were the slow part, as the spec said. The same answers as before, checked on 175,000 pairs.
