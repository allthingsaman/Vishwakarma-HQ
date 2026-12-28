# Spec EK-044: The watch page

- **Written:** 28 Dec 2026
- **Research last checked:** 28 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.

## What we know
### Research
- **Opening Claude from a page.** Claude has links of its own ([deep links](https://code.claude.com/docs/en/deep-links), [VS Code](https://code.claude.com/docs/en/vs-code),
  [the desktop app](https://support.claude.com/en/articles/14729294)): one for VS Code (`vscode://anthropic.claude-code/open?prompt=`), one for the desktop app (`claude://code/new?q=...&folder=`), one for the
  terminal (`claude-cli://open?q=...&cwd=`). All three only fill in the box; nothing can press Enter for him. So the way that needs no hand is a Claude that already waits; the link is the second way.
- **How long a link may be:** Windows and the browsers stop near 2,000 letters. Longer feedback is saved first and the link only names it; from the file it goes over the clipboard.
- **Video in a page:** a browser keeps only six connections to one address. Eight videos on one page need the file in pieces (4 MB here), or the seventh never loads.
- **An editor's keys:** the space bar, J K L, the arrows, comma and full stop for one picture are what video editors and players share.
- **Windows:** a program started from a window ends with it unless it is started apart from it; two programs may share one address there when "address reuse" is on, so it is off.

### The code today
`autopilot --report` ends with a message in text. The storyboard's page (`answers.py`) already takes notes and hands them to a waiting Claude, but it shows no video and ends with the Claude window.
The page made by hand for the eight videos ran inside the Claude window too.

## The plan
1. `editkaro/watchpage.py`, `python run.py watch`: which videos are on the page, their places (`lookfirst.py`), the decisions (`autopilot.py`), what was done; `--open` waits, `--feedback`, `--done`, `--stop`.
2. The program behind the link: apart from the Claude window, the same address and key each time, only this computer, the video in pieces. The same page as a file, `output/watch.html`.
3. The design and the player in `web/watch/`. One video at a time, the others as tabs.
4. The storyboard below: `beats()` finds each card's second in the finished video (the opening plays first, a meme that stops the video moves everything after it). A box a card, one button for all.
5. `autopilot --report` ends with the page. `final --look` names feedback nobody took, and starts the program again after a restart.
6. Settings `"watch_page"` (true) and `"claude_app"` ("auto"). The skills, the docs, a picture for the README.

## Tests
`tests/test_watch.py`: the page, the cards' times, the feedback with its moments, only its own files and only with the key, another website can't send, the program starts once and keeps its address, and his hands in a
real browser. Made-up Ramayan examples.

## Cost and risk
No download, no model. The risk is a note that gets lost: so it is saved before anything else happens, and stays open until its change is done.

## Changes while building
- **The player and the storyboard's cards** came with his next two messages while it was being built.
- **The video beside the cards, not over them:** in the first version it followed in the corner and covered the box he would write in.
- **The cards' pictures come out of the finished video,** not from the storyboard: its stills showed the game where a meme or a frozen picture stops the video. About 20 seconds a video, once for each version.
- **No buttons for 10 seconds back and forward:** the first version had them. He meant the arrow keys, and icons instead of words.
- **No link to the old storyboard page:** its cards are on this page now.
