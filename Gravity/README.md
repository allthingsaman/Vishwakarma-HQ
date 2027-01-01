# Gravity

**Thumbnails that pull the eye and hold it, made on the creator's own computer.** Say "make a thumbnail for this
video" and it reads what the video is about, thinks of ideas, finds real pictures (a film's or game's official
stills, the creator's own face), builds the thumbnails, checks them the way a viewer sees them (small, on a phone,
between other thumbnails), lets a fresh critic look, and shows two versions: one with the creator's face, one
without. It writes the titles and the description too.

- **Code:** its own repo, `Gravity`, next to the others on the owner's computer (not on GitHub yet; the owner
  pushes it).
- **State:** version 0.3.0 (30 Dec 2026) makes thumbnails from real pictures, and writes three titles and a description
  with their checks; the face bank and learning from tests are open.
- **Building a task:** a fresh Claude window opened inside the `Gravity` folder. Tests: `python run.py test` there.
- **Why the name:** a good thumbnail pulls the eye and holds it.

## How it fits the family

EditKaro edits the video and already understands it: the title, the main point, every film and person named, the
creator's strongest expressions. Gravity reads that from the edit's folder, so nothing is explained twice. The
finished thumbnail and texts go on to PostKaro.

## Ideas waiting to become tasks

- **A fuller hand-over from EditKaro** (the owner, 24 Dec 2026: "it will be very good if we make a pipeline between
  them to share the data"): today Gravity reads what an edit happens to leave. To decide: what EditKaro should
  write for Gravity on purpose (the stills it already found in its B-roll library, the best frames of the creator,
  the verdict, the hook it chose), and whether a full edit should end by asking for the thumbnail.
- **The designers' new posts and the admired channels watched by the assistant on the server**, so the look stays
  current (a task of Vidur's when the owner wants it).

## Tasks

| ID | Task | Kind | Status |
|---|---|---|---|
| GR-001 | [A thumbnail, titles and a description that earn the click](tasks/pending/001-thumbnails-titles-descriptions/task.md) | feature | building (five phases; phase 4 is built, 30 Dec 2026; the first part of phases 2 and 3 on 24 Dec) |
| GR-002 | [Thumbnails at a designer's level: the real face with the right feeling, checked before you see it; then vertical covers and a page](tasks/pending/002-no-broken-faces-and-vertical-covers/task.md) | fix and feature | approved (31 Dec 2026; five phases; phase 1 done the same day: [report](tasks/pending/002-no-broken-faces-and-vertical-covers/trial-report.md); all built, 1 Jan 2027; he sees a thumbnail from 8.5 on; phase 6, real covers as the model and the glow on Shorts covers, is built too, 0.9.0; **on hold since 1 Jan 2027: he sends examples first**) |

GR-001 was written as EK-015 in EditKaro's list on 23 Dec 2026 and moved here on 24 Dec, when the owner asked for a
tool of its own.
