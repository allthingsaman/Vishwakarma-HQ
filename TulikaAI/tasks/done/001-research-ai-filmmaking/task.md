# TA-001: Learn first: research AI filmmaking before anything is built

- **Status:** done (26 Dec 2026)
- **Project:** TulikaAI (its last part also says how EditKaro and Tulika AI will work together)
- **Kind:** research (no app code; knowledge files and a plan come out of it)
- **Size:** big (five parts; one window can run them one after another, with a helper for each part)
- **Asked:** 2026-12-26, your message in the EditKaro window, after Tulika AI was set up on Windows
- **Approved:** 26 Dec 2026: "Yes, I approve TA-001 as written. Build TA-001. It is research only: write no app code."
  Two things he fixed again with his yes: the story comes first (Tulika writes it, he reads and approves it, only then is
  any picture made), and the right way to earn from AI videos comes from the platforms' own rules, "not from people who
  sell courses". He was away during the run: "take the option you recommend and go on."
- **Spec:** [spec.md](spec.md)

## What you want
In your words:
- "For Tulika AI, my vision is an AI filmmaker. So it should have all the filmmaking knowledge, because Tulika AI
  should be able to make a video with just an idea."
- "I will give it the idea about my filmmaking, and it will just make my idea and make the video out of it. That's
  the main vision."
- "We may need to use 3D ... to make a Blender blueprint. Then we will give it to our AI agent. Then it will make the
  whole video. I don't know that stuff in detail. So first I would suggest you do research on that."
- "Research if there is any tool already doing something like that. We have to be aware of all that, take inspiration
  from them, and at the end we'll be better than all the tools doing the same kind of stuff."
- "Learn the filmmaking, like we learned editing for EditKaro. Learn the AI filmmaking, read the articles, watch the
  YouTube videos, and then we will start the implementation."
- "EditKaro and Tulika AI are two sides of the same coin ... If EditKaro has to make some AI-generated video for its
  B-roll, it can take help from Tulika. But Tulika is a standalone, different product."
- **The story comes first (added the same evening):** "Before making the video, we will first make the story. I will
  read it myself, then approve that."
- **Earning from AI videos (added the same evening):** "It seems AI content could also be monetized if we are doing it
  in the right way ... we will research on that and find the possible way, and our Tulika AI will follow those rules
  as well."
- One film you are curious to make for yourself: a published comic you love, animated and dubbed in Hindi. Its details
  stay in Tulika's private notes.

## Why
- The plan of 27 Nov 2026 was written before you said this. It is built around documentaries, with drawn-in-code
  scenes first. Your vision is wider: a filmmaker that turns any idea into a film.
- Tools for AI video change every few weeks. Building on last month's knowledge would waste your time and your plan.
- EditKaro became good because it first learned how editors work and what other tools do. Tulika gets the same start.
- A reel you sent shows free code libraries for 3D scenes, camera moves, light effects and sound, and a bridge from
  Claude to a 3D program. Nobody here has tried them yet.

## Done when
- Five reports exist in `TulikaAI/private/research/`, each fact with its link and the date it was read:
  1. the tools that already make a video from an idea, and what each does well and badly;
  2. filmmaking itself: story, shots, camera, light, sound, pace;
  3. how AI films are really made today, what it costs, what runs on your laptop, and **the rules for earning from
     AI videos**, each from the platform's own pages;
  4. 3D and animation made by code, and the "blueprint" idea, with small trials on your laptop;
  5. one plan: what Tulika AI should be, where it can be better than the others, how it works with EditKaro, the
     honest risks, and the first three build tasks it suggests.
- `TulikaAI/data/filmmaking-playbook.md` exists: numbered rules a director follows, each with its reason and source,
  the way EditKaro has its editing playbook.
- `TulikaAI/data/earning-rules.md` exists: a short checklist a video must pass before it is posted on a channel that
  earns, each line with the platform's own page as its source.
- `TulikaAI/docs/knowledge/` holds the clean, public version of what was learned (no other creators' or rival tools'
  names).
- `TulikaAI/private/research/READ-ME-FIRST.md` is at most two pages, in simple words: what was found, what is
  suggested, and the questions only you can answer.
- `git check-ignore -v private/research/READ-ME-FIRST.md` in TulikaAI shows the private files are ignored, and a
  search of the public files finds none of the names kept in `private/names-not-public.txt`.
- Nothing was installed and no money was spent without your yes. `python check.py` here says "All good".

## The way back
It adds files only. Nothing existing is changed or removed: the plan of 27 Nov stays where it is, and the new plan
sits next to it until you choose.

## Not in this task
- No app code, no first film, no paid service, no rented graphics card.
- The build tasks (TA-002 and after) are only suggested in report 5. They are written after you and Claude have
  talked the plan through.
- Nothing changes in EditKaro.

## Result
Done on 26 December 2026, in one evening (TulikaAI commits b00ebec, 9baf2a3, 9e5ca64, b438fe7 and d75cda8, on `develop`,
not pushed). No program was installed, no account was made, no money was spent.

**What exists now**
- Five full reports, the plan and the two-page `READ-ME-FIRST.md` in `TulikaAI/private/research/` (on the owner's
  computer only: they name other tools and people).
- Public, in TulikaAI: the filmmaking playbook (90 rules, 13 of them marked as our own starting points), the earning
  rules (27 checks with the platforms' own pages), five knowledge pages, and `docs/research.md` with the choices.
- One measured trial, `phase0/3d-test`: a 10-second 3D shot made only by code, with sound. It renders in 31 seconds on the
  laptop's NVIDIA card and in 10 minutes on the built-in graphics, the same file every run.

**What it says, in five lines**
- Many tools do parts of the vision, none does all of it. Tulika can be better as the director, not as the camera.
- Story first is right for the film, for the money, and for the platforms' rules.
- AI videos may earn. Mass-made ones may not. Only the platform's review decides.
- The blueprint idea holds for one shot. The same character across many shots is not proven by anyone.
- The laptop can make a short film in a drawn look at no cost. AI video needs a rented card or a paid service.

**The checks**
- `git check-ignore` shows every private file is ignored. A search of the 24 new public files for 270 names that must
  stay private found none.
- A fresh helper that saw none of the work read the plan and the two-page file. It found 11 claims that were too strong or
  differed from the reports, some without a source, and sentences that were hard to follow. They were corrected.

**Not perfect**
- Meta's own policy pages did not open, so the Instagram and Facebook checks rest on Meta's news posts.
- Two big discussion sites were closed to the reader, so users' opinions come from fewer places.
- Some facts were seen only in search results. The reports mark them.
- Nobody has listened to the trial's sound yet.

**Waiting for the owner:** the seven questions in `READ-ME-FIRST.md`. TA-002 to TA-004 are only suggested. They are written
after we have talked.
