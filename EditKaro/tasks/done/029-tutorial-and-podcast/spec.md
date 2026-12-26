# Spec EK-029: Two recordings at once: tutorials and podcasts

- **Written:** 25 Dec 2026
- **Research last checked:** 26 Dec 2026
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

Build it after EK-028: the face in a box and the views come from there.

**Needs from the owner before phase 2:** a few minutes of camera and screen recorded together, and of a talk with two cameras. Until then
phase 1 is built with recordings made from one video (split, shifted, one slowed a little).

## What we know
### Research
- **Lining up by sound** is the usual way: both recordings hear the same voice, and the shift where they match best is the answer. It fails when
  one of them has no sound, or only the computer's own.
- **Two clocks run apart** on long recordings, so the shift at the start and at the end can differ: measure at several places.
- Step 0 reads about who-is-talking models: each must be free to use, small enough for a 4 GB card and fine with Hindi. None chosen yet.
  With a microphone per person none is needed: the louder one is talking.

### The code today
- `ingest.ingest()` (175): several files are parts, one after another, joined into one sound file (`write_audio16k()`, 138).
- `finalcheck._lag()` (281) finds a shift by sound, step by step over a short stretch. Too slow for a search over minutes: do that with a
  Fourier transform (numpy has it), then `_lag` for the exact place.
- The timeline (`timeline.json`) has one source at a time on V1. Boxes exist for pictures on V2 (`export.py`, `polish.py`).
- ClipKaro has `reactions.py` and a camera that follows the speaker inside one picture: look there first.
- The playbook's "tutorial" and "podcast" sections have the rules (the finished result first, zoom to the place he talks about; hold a view for
  2 to 3 s, ignore "haan", the view changes a little after the voice).

### The evidence
None yet: he has no such recording at hand.

## The plan
**Phase 1: together in time**
1. project.json `"together"`: the main file (the best microphone) and the other with its shift and its speed difference.
2. `alongside.py`: the shift from the loudness curve over the whole length, then exact at the start, the middle and the end. The three must agree
   (or drift evenly, then the speed is corrected a tiny bit). Otherwise it stops and asks for one moment seen in both ("the click at 0:42").
3. The cut is decided on the main file only, and every piece takes the same stretch from the other.
4. Resolve: camera on V1, the second recording on a track of its own, in time, its sound there but switched off.

**Phase 2: tutorial**
5. The views: screen full with the face in a corner; face full; screen only. From the words ("yahan click karo", "dekho"), the movement on
   the screen, and the reader's marks (an opinion, a joke).
6. The corner: the one the screen uses least at that moment, and it doesn't jump around: one corner for a chapter.
7. A slow zoom to the place where the mouse works. E-mail addresses, keys and notifications on the screen are found with the text reader and
   shown to him for a blur before anything is saved.

**Phase 3: podcast**
8. Who talks: the louder of two microphones; with one, the moving mouth in each camera and the voice together.
9. The views by the playbook's rules; a reaction only when `reactions` says it is strong; the wide picture when both laugh.
10. The storyboard shows the view of each beat, and his "Beat 4: show the guest" changes it.

## Tests
- `tests/test_alongside.py`: made-up sound shifted by 0.4 s, 90 s and 11 minutes; one 0.01 % slower; noise on one; no sound; two that don't belong
  together (it must refuse).
- `tests/test_views.py`: no view under 2 s, "haan" changes nothing, the corner stays, a cut hits both tracks.
- By eye: his two recordings.

## Docs to update
`README.md`, `docs/usage.md`, `docs/user-guide.md`, `BE-SMART-USER.md` (clap once at the start; record sound on the screen recording too),
`docs/resolve.md`, `docs/architecture.md`, the playbook (tutorial, podcast), the edit-video, full-edit and storyboard skills,
`CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
The largest of the eight: the timeline, preview, export and critic all learn that two pictures run at once. That is why phase 1 changes
only the timing, and he can already use it in Resolve. Risk: choosing the view by rules looks mechanical; so every choice is on a track he can
change, and phases 2 and 3 wait for real recordings.

## Changes while building
**Step 0 (25 and 26 Dec 2026):** the tools for lining up two recordings find one shift for a whole file; two clocks run apart, so EditKaro measures it
itself. No model that finds the speaker fits (see phase 3).

**Phase 1 (25 Dec 2026)**
- **A command of its own, `pair`,** not a part of `ingest`: two files there already mean "one after the other", and mixing the two up would
  spoil an edit.
- **28 pieces, not three places.** The shift comes from pieces spread over the whole length that must agree on one line (shift and speed);
  the start, the middle and the end are then checked sample by sample. Three places alone could agree by chance when a sentence is said twice.
- **The camera decides the cut, also when the screen has the better sound.** The plan said "the main file (the best microphone)". The sound can come from
  the second recording by itself (6 dB clearer), so the cut and the reader still look at his face.
- **One file each.** A recording in several parts can't be paired yet (since EK-036 it can); it says so.

**Phase 2 (25 Dec 2026)**
- **Private things are blurred by themselves,** and the storyboard lists them ("leave E2 visible"). The plan was to ask before the blur; but a
  question nobody answers would leave a key readable.
- **The closer or blurred stretches are small files,** the same ones in the saved video, on the storyboard and in Resolve. A blur made in
  Resolve would need the paid version or work by hand, and the text would still be in the clip under it.
- **Files of its own** (`twoviews.py`, `screenlook.py`, `sidebyside.py`), not the gaming video's: there one picture has a webcam in it, here
  two pictures have to be placed.
- The corner may change only in a long stretch and only where a new page opens.

**Phase 3 (26 Dec 2026)**
- **A small voice model, not a model that finds the speaker.** The small ones for that have free code, but they were taught on film scenes whose terms
  are not clear for videos that earn money, and none says anything about Hindi. The first try had no model at all: the mouth that moves with the sound.
  On a real talk, two people half turned away, that was right only 72 % and 52 % of the time. Now a small model (26 MB, CC BY 4.0) tells the two
  voices apart, and who moves with each voice says whose it is: 99 % and 100 %, after one answer (next point).
- **One question when it isn't clear whose voice is whose** ("Who talks at 2:15?", with a picture of both). Until the answer both stay side by side.
- **Where only one camera was running, that one is seen.** The trial showed the same person twice in the seconds before the second camera started.
- **ClipKaro's `reactions`** is not needed: EditKaro's own expression model gives the laugh and the surprise.
- **"Beat 4: show the guest"** works as planned (`views --beat 4 guest`).
