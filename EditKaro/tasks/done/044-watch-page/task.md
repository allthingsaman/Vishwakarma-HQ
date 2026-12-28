# EK-044: The watch page: the finished video, its storyboard, and boxes for your feedback

- **Status:** done (28 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 28 Dec 2026, in the chat, after he saw such a page for the eight stream videos
- **Approved:** 28 Dec 2026, with the wish itself: "with that, we can release the new version. So let's prepare for the new version"
- **Spec:** [spec.md](spec.md)

## What you want
- "I like this feature very much, that you will show your end result like that with all the timestamp where to check and your feedback lines."
- "Whenever we run things on autopilot, this should come at the end for the video."
- "Give a suggestion or feedbacks box as well below the video, like we did on storyboard. So I can write my feedback there and send it to you, and it will then open in Claude and do the thing."
- "Add the basic feature as well, like 10-second forward, 10-second backward with button, spacebar to pause and play, like the basic editor. So it feels good, and the user experience will also be top notch."
- "You can make whole storyboard as well with that. That will be below with each frame ... it can write in the feedback box, main feedback box, or with the specific story card box. And then at the end, there will be
  a send button ... and with that all of the feedback, the main one and the story cards one will go to the Claude, and then Claude will do the thing required."
- After the first look: no buttons for the 10 seconds, the arrow keys and simple icons are enough; the cards scrolling on the left with the video on the right "is a good idea".

## Why
On 28 Dec 2026 a page was made by hand for eight finished videos: each one with a button for every place to look at before the upload. It was the best way to review them. But it could not take an answer, and
after a restart of the computer its links were dead: the small program behind them had stopped with the Claude window, and nothing said so.

## Done when
- A video made on autopilot ends on this page, without anybody asking for it.
- On the page: the video, a button for each place to look at (the video jumps there), what was decided for you and why, and what EditKaro is not sure about.
- The player works like a basic editor: the left and right arrow keys jump 10 seconds, the space bar plays and pauses, one picture at a time, a mark on the line for every place.
- Below it the whole storyboard: a picture of every moment, which plays the video from there, with a box of its own.
- Below the video: a box for feedback. One click writes the current time into it; one click on a place or a decision starts the line for you.
- One button at the end sends the big box and all the cards' boxes. Claude gets it and starts. When no Claude window is waiting, the feedback is kept and Claude opens with it.
- After the change the page shows the new video, and what was done from your feedback, each with its time.
- After a restart the page still opens (a double click on one file), and the feedback still reaches Claude.
- The project's own tests pass, with new ones for this.

**Decided for him** (say it, and it changes):
- Several finished videos stand on one page, the newest first, as he saw it with the eight.
- There are two buttons, always in reach: "Send all my feedback" and "Looks good".
- One video at a time, the others as tabs. While you read the cards, the video stands beside them.
- The page works for any saved video too: "show me the finished video".
- It is a page on his own computer only. Nothing is uploaded.

## The way back
Settings `"watch_page": false`: the message with the list, as before.

## Not in this task
Posting from the page. Watching from the phone.

## Result
Built on 28 Dec 2026 on `develop`, for 2.5.0.
- `python run.py watch <project>`: the page as you described it. A video made on autopilot goes there by itself; any other saved video with "show me the finished video".
- Your eight stream videos stand on it: 742 storyboard cards. Each one plays from its own second, and its picture comes out of the finished video, so a meme or a text shows as it is.
- What you send reaches a waiting Claude within a second, each line with the moment it means. If none waits, it is kept, and Claude opens with your words in its box; there you press Enter, because Claude's own links
  can only fill the box in.
- **Why your link was dead:** the program behind it ran inside the Claude window. It now runs on its own and stays when that window closes. A restart of the computer ends it like every program; then it comes back with
  the same address as soon as Claude is open in the EditKaro folder, or you double-click `output/watch.html`.
- What you type is kept while you type, also over a restart.
- Tests: 31 new ones, one of them in a real browser, and one run from the button to a waiting Claude with the real commands.
- Not done, on purpose: the program does not start with Windows. That would change your computer's settings; say so if you want it.
