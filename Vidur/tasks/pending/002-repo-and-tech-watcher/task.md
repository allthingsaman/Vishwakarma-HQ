# VD-002: Vidur watches for new repos and tech that would improve a Vishwakarma project

- **Status:** approved (phase 1 built and tested on the laptop, 23 December 2026; phase 2 waits for his yes on the two tiers)
- **Project:** Vidur
- **Kind:** feature
- **Size:** big (in phases, one window each)
- **Asked:** 22 December 2026, in a chat in the Vishwakarma folder
- **Approved:** 22 December 2026, on the plan with GitHub's trending list included and VD-001 first: "yes, approve
  VD-002"
- **Spec:** [spec.md](spec.md)

## What you want
His words: "make a watcher from Vidur which continuously watch on Instagram page which post about GitHub repo, trending
GitHub repo, or the repo which is like needful for the developer. And also I want Vidur to watch for technologies
update as well … if any new kind of technology or any new repo from GitHub can be like improvisation in any of our
Vishwakarma projects."

"Highly intelligent task, so you don't give me any random things which already we have make the feature … maybe that
thing already built with the better way."

"Go on that repo link. If they didn't provide link in caption … you have to watch the video for the repo … then you have
to read the code and readme. From there you could get the actual idea that if it is actually useful or just a promotion
by that page."

So:
- Vidur looks at the Instagram page he chose and at GitHub's own trending list, every day.
- For each post he finds the real repo, also when the caption doesn't name it.
- He reads the README and the code, and compares the repo with what each of the six projects already has.
- He writes to the owner only when something would clearly improve one project. Most days: nothing.
- Later: the same check for tech news, from the sources the owner will give.

## Why
New tools come out every day, and nobody has the time to check each against six projects. A list of "trending repos" is
no help by itself: most don't fit, and some do what a project already does better. The page also makes paid posts, so a
post there says nothing about the repo's quality.

## Done when
- A test on about 40 real repos, with the right answers written down first: no suggestion of something a project already
  has or can't use, and at least 3 of every 4 useful ones found. A fresh reviewer reads every answer too.
- For 20 real posts, the right repo is found for at least 19; when unsure, Vidur says so and never guesses.
- On Telegram, a find comes as one short card: what it is, which project, what we use there today, what would get
  better, the catch, and three buttons (Make it a task, Not useful, Later).
- No Gemini call is used, so the memes lose nothing (`python -m vidur calls` shows it).
- Vidur's tests pass (`python -m unittest`), with new tests for each part.

## The way back
One setting, `scout.repos.on: false`, or `/watches off repos` in the chat, turns it all off.

## Not in this task
- Installing, running or building anything a find suggests. A find becomes its own task and waits for his yes.
- The page's website (it asks AI bots to stay out).
- More Gemini keys, and VD-001's trial and deploy (they come first).

## Result
