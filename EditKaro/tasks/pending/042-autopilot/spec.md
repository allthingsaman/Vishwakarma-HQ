# Spec EK-042: Autopilot: one word, no questions

- **Written:** 27 Dec 2026
- **Research last checked:** 27 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.

## What we know
### Research
How others let a program decide by itself ([five levels, from the one who does everything to the one who only watches](https://knightcolumbia.org/content/levels-of-autonomy-for-ai-agents-1);
[which steps need a yes](https://dzone.com/articles/human-in-the-loop-approval-enterprise-ai-agents)). What they agree on, and what it means here:
- Not one switch for everything: a step that can be taken back may go alone (an edit), one that can't may not (deleting, posting, paying).
- Every decision is written down with its reason, and says how to undo it.
- Fewer questions must not mean fewer checks.

### The code today
Four places wait for a yes: the stream's list, the plan, the storyboard before B-roll, the last storyboard. Two more ask in between: `questions`, and the blur. The skills tell Claude to ask at each.

## The plan
1. `editkaro/autopilot.py`: is it on (project.json `"autopilot"`, else settings `"autopilot": "streams"`), the decisions (`autopilot.json`), what is missing, the message at the end.
2. The four yeses take `"by": "autopilot"` when no words of his came with them; the planners read "decided on autopilot".
3. `questions --ask`, the plan's own questions, the unclear words and the blur question: nobody is asked, the decision is written down.
4. `render` refuses on autopilot while the critic, the viewer of a gaming video, the checks (`qa.json`: made for this very edit) or the storyboard is missing.
5. `stream`: on by itself, `--ask` for the list first; `--what` says whether a link is a live stream or a normal video. `ingest --autopilot`.
6. The skills (edit-video 0b, full-edit), the docs, the README.

## Tests
`tests/test_autopilot.py`: which videos, no question, whose yes, no check left out, the last message, a stream's list. Made-up Ramayan examples.

## Cost and risk
No extra model and no download. The risk is a wrong decision nobody sees in time: so the message names them, and nothing final happens without him.

## Changes while building
None so far.
