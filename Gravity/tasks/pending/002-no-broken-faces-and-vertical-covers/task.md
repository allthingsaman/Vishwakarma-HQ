# GR-002: No broken faces, covers for vertical videos, and a page to finish a thumbnail by hand

- **Status:** waiting for yes
- **Project:** Gravity
- **Kind:** fix and feature
- **Size:** big (three phases, one window each)
- **Asked:** 31 Dec 2026, in the chat, after the first gaming thumbnail could not be used
- **Approved:**
- **Spec:** [spec.md](spec.md)

## What you want
- The first gaming thumbnail "was so bad, my face got cut and blurred, so I didn't use that. I use my handmade thumbnail."
- "Gravity can make thumbnail for normal videos, landscape, and as well as vertical videos as well."
- Take inspiration from a friend's open thumbnail tool.
- "My main concern is my gaming channel and my movie review channel."

## Why
What went wrong in that thumbnail was looked up on 31 Dec 2026:
- **The game character's head lost its hair.** Gravity made the small picture four times bigger and cut it out afterwards. Cut from the original picture, most of the hair stays (tried).
- **Your hands were already blurred in the photo.** Gravity took the photo anyway and made it a little softer still.
- **At the bottom your shirt is a row of streaks,** because the photo ended there and Gravity stretched its last line.
- **Nothing stopped it.** Gravity's own check has no test for a cut head or a blurred face, and the critic called the hair a small thing ("could").
- **Vertical does not work today.** A test on 31 Dec: the words ran out of the picture, and half of you was streaks.

## Done when
1. **No broken faces** (phase 1).
   - A cut head, a blurred face or hand, or a stretched edge stops the thumbnail before you see it. Gravity takes another photo, or tells you in one line what it needs.
   - The gaming thumbnail of 28 Dec is built again, and one for your newest gaming video. You would upload both.
2. **Vertical covers** (phase 2). "Make a cover for this Short" gives a 9:16 picture:
   - face and words where no app cuts them off, checked by code;
   - layouts that popular Hindi gaming and film channels use on their vertical videos;
   - from an idea that has a normal thumbnail already, the vertical one is laid out new, never squeezed.
   - Two covers you would post: one gaming, one film.
3. **New ideas and your own hand** (phase 3).
   - Four new layouts: a giant against a small hero; everything grey except one thing; strips ("1 against 5"); one huge face.
   - One coloured word inside a line, and free fonts that come with Gravity (today the letters look different on Linux).
   - A page where you move, enlarge and mirror the pieces, change the words, see it at phone size at once, and save.
4. Gravity's tests pass, with new ones for each point, on made-up Ramayan examples.

## The way back
- `"guards": false`: the new checks only tell, they stop nothing.
- Normal thumbnails stay the way they are made today when nothing vertical is asked.
- The page is extra: without it everything works as before.

## Not in this task
- **Your face bank** (3 to 5 minutes of posed faces): that is [GR-001](../001-thumbnails-titles-descriptions/task.md), phase 1. It helps more than anything here, because every photo so far is a calm, talking face.
- **A glowing line around people.** The friend's tool does it; you said no to it on 15 Dec.
- **Sending titles or your words to a picture service on the internet.** Gravity stays on your computer.
- **Your own cover on Instagram:** PostKaro can only choose a frame of the video there. A small idea for ClipKaro and PostKaro later.

## Result
