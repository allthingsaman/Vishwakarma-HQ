# CK-012: Your Hinglish is recognised, also when the game talks English

- **Status:** building (since 30 December 2026)
- **Project:** ClipKaro
- **Kind:** fix, proposed by Claude
- **Size:** one window (small)
- **Asked:** 30 December 2026: "write the task for language mix-up ... if you found some gap, then please write the task as well"
- **Approved:** 30 December 2026: "yes build ck-012 after" the decoration (CK-010) is done
- **Spec:** [spec.md](spec.md)

## What you want
You give ClipKaro a stream link and say nothing about the language. It should notice by itself that **you** speak
Hinglish, even when the game's characters speak English for most of the video.

## Why
- Before it writes down the words, ClipKaro listens to a few short bits and decides: is this Hindi/Hinglish or English?
- In a story game the characters talk English all the time. On your 2 h 34 min GTA 6 stream the bits were mostly the game's
  voices. ClipKaro heard "51 % English, 15 % Hindi" and decided: English.
- Then everything after it goes wrong. The English listener does not write what you said. It makes up English sentences
  that sound possible. The moments are picked from wrong words, the captions are wrong, and the careful listening and the
  fast listening for Hinglish never start.
- It is right today when the message says "it's in Hinglish". Talk videos are fine too: five of them were
  recognised without help.

## Done when
- The GTA 6 stream, given without any word about the language, comes out as Hinglish.
- Talk videos in Hinglish are still recognised, and **English videos stay English** (at least five are tested, two of them
  gameplay and one with an Indian speaker).
- When ClipKaro is not sure, it says so in one plain line, with how to change it.
- It costs no Claude usage and at most about 10 seconds more per video.
- `python run.py test` passes, with new tests for this.

## The way back
Say the language in the message ("it's in English", "it's in Hinglish"): that always wins. For good: `"language"` in
settings.json, as today.

## Not in this task
- Captions for the game's own characters: they stay without captions, as now.
- Other languages than Hindi, Hinglish and English.

## Result
Not built yet.
