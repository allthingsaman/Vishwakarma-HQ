# EK-039: EditKaro as its own app on the desktop

- **Status:** on hold (26 Dec 2026, the owner: "we are going to hold that")
- **Project:** EditKaro
- **Kind:** feature
- **Size:** big (four phases, about six windows in all; **not one night**. Phase 1 is one window and useful by itself)
- **Asked:** 25 Dec 2026: "first, we will build all the essential feature"; they are built now
- **Approved:** not yet. On hold because an app may not use a Claude plan by itself; he thinks about another way first
- **Spec:** [spec.md](spec.md)

## What you want
A program with EditKaro's icon, for people who don't want an editor like VS Code and never want to see a terminal. Double-click it, drop a video in,
see how far it is, answer the plan and the storyboard in the same window, open DaVinci Resolve.

## Why
[EK-026](../../done/026-sample-project/task.md)'s guide brought EditKaro into the Claude app's Code tab. That works, but it is a chat: you must know
what to type, you paste the path of your video, and every page opens somewhere in the browser.

## How Claude gets in: what is allowed (read on Anthropic's own pages, 26 Dec 2026)
An app may not ask you for your Claude login and use your plan with it. So there are four shapes:

| | What you see | What it costs you | Allowed? |
|---|---|---|---|
| **1. EditKaro's window beside the Claude app** (recommended) | You drop the video; the Claude app opens with the message already written, you confirm the folder and press Enter. Everything else is in EditKaro's window | your Claude plan, as today | yes |
| 2. EditKaro starts Claude Code hidden, with the login you made there yourself | one window for everything | your plan, as today | **not clear**: Anthropic has to be asked first |
| 3. An API key of your own inside the app | one window for everything | paid by use, on top of the plan: probably some dollars for a full edit (not measured). The Max plan gives 100 dollars of credit for it every month, Ultra 200 (Pro none): claimed once in the plan's billing page, gone when not used in that month | yes |
| 4. A panel inside the Claude app | Claude's window, with EditKaro's buttons beside the chat | your plan, as today | yes |

Shape 1 first. It can become 4 later, and 2 if Anthropic says yes.

## Done when (phase 1)
- One double-click opens EditKaro's window. No terminal is seen.
- Drop a video, choose "just take the mistakes out" or "the full edit": the Claude app opens in the right folder with the right message.
- The window shows every project, what runs now and for how long, and what waits for you.
- The storyboard, the review studio and the lists open inside this window. Your answers reach Claude as they do today.
- Close the window at any time: the edit goes on.
- Everything also works without the window, as today. EditKaro's own tests pass (`python run.py test --full`), with new tests.

The later phases: everything answered in the window (2), a real installer (3), updates and perhaps no second window (4).

## The way back
Don't open it. The window is an extra; the chat, the terminal and the browser pages stay.

## What needs you
- A yes to shape 1.
- A click through phase 1 on your computer: Claude can't see how it feels.
- **Before phase 3:** the name and picture of the app, and how it is signed (a signature costs money or conditions; without one Windows warns "Windows
  protected your PC" at every new version).
- **Before shape 2:** your question to Anthropic. The spec has the text.

## Not in this task
A Mac or Linux app. An app on the phone. Editing without Claude. Selling it.

## Result
