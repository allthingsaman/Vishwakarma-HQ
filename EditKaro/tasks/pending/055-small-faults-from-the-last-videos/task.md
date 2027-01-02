# EK-055: eight small faults from the last stream videos

- **Status:** waiting for yes
- **Project:** EditKaro
- **Kind:** fix
- **Size:** one window
- **Asked:** 2 Jan 2027, in the chat: "give me the update of whatever is pending ... and make the task file in that way so I can use the other window as well"
- **Approved:**
- **Spec:** [spec.md](spec.md)

## What you want
"We need to keep improving." The next stream video should come out right the first time, without these things being mended by hand.

## The eight points
1. **A written line on your large face.** A dry line has one fixed place. When your face is large at that second, the line lies on it. It should move by itself.
2. **A joke that only moved a little is judged again.** Three jokes moved by a few seconds cost a whole helper. Under 5 seconds on the same picture, the answer should stay.
3. **A misheard line in large letters in the opening.** The words that stand large there should be heard a second time by themselves, when something looks odd (the same word three times, or one word that takes a second).
4. **The opening keeps dull seconds** because somebody says "bhai" or "kya hai" in them. A word nobody needs should not hold them.
5. **A joke stops the video while the game still writes its line.** It waits for the end of your sentence already; it should wait for the game's line too.
6. **A thrown-away version counts as a video.** The editor is told "this clip was in your last video", although that version was deleted and nobody ever saw it. So good clips are held back for nothing.
7. **Some words in the subtitles are still spelled two ways:** "kuchh" and "kuch", "ismen" and "ismein", "paagal" and "pagal". The cause is found: a word that was corrected by hand skips the house spelling.
8. **A finished older video is called "not ready"** because of a check that did not exist when it was made.

## Done when
- Each point has a test with a made-up example, and was tried on a copy of a finished video's small files: it finds the place that was mended by hand, and stays quiet where all was well.
- The whole test suite passes (`python run.py test --full`).
- You have nothing to check: the next stream video shows it.

## The way back
Points 1, 3, 4 and 5 change a picture or a time: a setting each, and only videos begun after the build follow them. The others were mistakes.

## Not in this task
- The film lines and their shelves: EK-054, phase 2.
- Finished videos are not built again.

## Result
