# SH-001: The Vishwakarma website

- **Status:** online since 26 Dec 2026 at https://allthingsaman.github.io/vishwakarma/; done once a test message from Contact arrives (it needs your
  Web3Forms key) and you have looked at it on your laptop and phone
- **Project:** all six (ClipKaro, PostKaro, EditKaro, DesignKaro, Vidur, Tulika AI). The website shows them; it changes
  none of their code. It is a new repo of its own, designed and built with DesignKaro.
- **Kind:** feature (a new website)
- **Size:** big, in three phases, one window each, then the publish
- **Asked:** 18 Dec 2026, a message in the chat
- **Choices:** 18 Dec 2026, "go with your picks" (the picks are under "What was decided")
- **Approved:** 18 Dec 2026, "yes, approved"
- **Spec:** [spec.md](spec.md)

## What you want
In your words (18 Dec 2026):
- "Make a branding page … to showcase all of our Vishwakarma project, because all of its project live mostly in
  Claude Code. Only Post Karo has a web interface. Apart from that, all of us are just skills. So we need a web
  interface to showcase these things."
- "Don't make it only a single page. Keep it a contact us page as well."
- "The branding page should be feature rich. It should look whole on different level."
- "Use the bestest skills from design karo … I want this to be visual treat. If anyone has clicked on the link and
  come here, he should be eager to read the whole thing, eager to explore this website."
- "Use motion graphics and all to make it feature rich."
- "If you need a mascot or animation on Vishwakarma as well, you can tell me … if I can just prompt it and some free
  tool can generate some animation."

## What was decided (your "go with your picks", 18 Dec 2026)
1. **The idea:** Vishwakarma is the divine architect, so the site is the architect's blueprint: a deep blueprint navy,
   chalk-white line drawings, and one sunshine yellow. The colours come from your mascots (the royal-blue bluebirds
   with yellow beaks and shoes, Vidur's navy).
2. **What visitors remember:** one video's journey through the family, played as they scroll. Vidur suggests the
   idea, EditKaro edits it, ClipKaro cuts the clips, PostKaro posts them, and the numbers come back to Vidur. Shown
   with real screenshots and real output, never mock-ups.
3. **Pages:** Home (the branding page), Contact, a 404 page, then one page per tool (six; Tulika's page asks people to
   help build it).
4. **Motion:** DesignKaro's top level, "cinematic". Motion plays once and stops: nothing floats or loops forever.
   Every page is complete for people who turn motion off, and with JavaScript off.
5. **Phones first:** most visitors will come from Instagram and Telegram. The big scroll story is for laptops; phones
   get the same journey in a lighter form.
6. **Who it is for:** first, creators and builders, who should try a tool (on GitHub). Second, people who can help:
   someone who can back Tulika AI, a collaborator, or a company that wants to work with you.
7. **The address:** a new public repo `vishwakarma`, served free by GitHub Pages at
   `https://allthingsaman.github.io/vishwakarma/`. A custom domain costs money: your call, later.
8. **Contact:** a form through Web3Forms (free for 250 messages a month), which sends each message to your inbox.
   Also on the page: the e-mail already shown on `allthingsaman.github.io`, your GitHub and your LinkedIn.
9. **Language:** English only, in Roman letters, for a global audience: no Devanagari script on the site (your word,
   18 Dec 2026, in place of "English with Hindi headings"). One exception you allowed: the Tulika map film keeps its
   Hindi place names, because the English name sits under each one.
10. **You on the page:** "Built by one creator", with your name and GitHub. A photo of you and two or three lines in
    your own words go there if you give them; without them, the section is text only.
11. **Real material:** clips already posted on your channels may play in the opening; the code-made Hindi map film
    from Tulika's Phase 0 may be shown. You see the list of clips before anything goes online. The clips are chosen
   for their b-roll: each one starts on a good b-roll picture, not on your face, and plays in high quality (your
   word, 18 Dec 2026).
12. **Vidur's picture** stays a painting: the elder among the birds.
13. **Vishwakarma's own mascot is a hamsa** (the swan or goose he rides in his most common picture), so the family
    stays a family of birds and nobody draws a god as a cartoon. The site's logo is a hamsa drawn in the architect's
    lines, made by code.

## What only you can give
Each can come at any point; until it comes, the site shows a clearly marked gap (never something made up).
1. **Two mascot stickers**, made in the same tool as the bluebirds, with the ClipKaro bluebird attached as the
   reference picture:
   - **The hamsa:** *Sticker illustration in exactly the same style as the attached bluebird sticker (thick white
     die-cut outline, bold black lines, glossy cartoon shading, royal blue and sunshine yellow accents). A friendly
     white hamsa (Indian swan) as the master architect of a team of birds: a brass drafting compass in one wing, a
     rolled blue blueprint under the other, a small yellow pencil behind its head. Full body, centred, transparent
     background, no text.*
   - **Tulika AI:** *Same sticker style as the attached bluebird. The same bluebird as a painter: a big paintbrush
     whose wet stroke turns into a film strip with small scenes (a map, a comic panel, mountains), a small yellow
     beret, blue and yellow paint splashes. Full body, transparent background, no text.*
2. **The Web3Forms key:** sign up at web3forms.com with the e-mail that should receive the messages; the key comes by
   e-mail. It is made to sit in a public page, so it is not a secret.
3. **Your LinkedIn link**, and (optional) a photo of you and two or three lines in your own words.
4. **Your yes on the clips** that play on the site (Claude shows you a sheet of them).
5. **At the publish:** create the empty public repo `vishwakarma` on github.com, say "push", then turn on Pages
   (the repo's Settings, Pages, branch `main`, folder `/ (root)`).
6. **Optional, any time:** if you want the mascots to really move (a wave, a flap), make a 4-second clip of each
   sticker on a flat green background with a free image-to-video tool. Claude cuts the background out and makes it
   play once when the visitor reaches it.

## Why
- Five of the six tools live inside Claude Code as skills. Only PostKaro has screens of its own. Someone who opens a
  link has nothing to look at except GitHub pages of text and GIFs.
- This repo's front page is a good map, but it is a document. A pitch needs a place people want to explore.
- Tulika AI needs resources that aren't there yet. A page that shows what Phase 0 already made, and asks for help, is
  the way to find them.

## Done when
1. On the laptop, the site opens with Home, Contact and 404 (phases 1 and 2), then the six tool pages (phase 3).
2. `node ~/.claude/skills/designkaro/scripts/dk.mjs check <the site's folder>` says 0 FAIL, and every WARN is fixed
   or has its reason written next to it.
3. `node ~/.claude/skills/designkaro/scripts/dk.mjs shots <the site's folder>` leaves no browser finding open on any
   page: no sideways scroll down to 360 px, nothing running into anything, contrast, broken pictures, console errors,
   pinned stages that never move, a scroll left locked. With motion off, and with JavaScript off, every page is still
   complete.
4. Every picture, number and sentence is real: from the repos, VISION.md, the projects' pages here, or your words.
   No channel numbers or earnings. No names of other creators, channels or rival tools. Gaps are marked and listed.
5. The versions shown are the real latest ones, read live from GitHub, with the version at build time as the
   fallback.
6. The first screen is ready in about 1 MB, before the videos load, and each video is about 1.5 MB or less
   (targets, measured in phase 2).
7. A fresh reviewer who sees only the screenshots and the brief finds nothing generic left (DesignKaro's review),
   and you have looked at it on your laptop and your phone.
8. A test message sent from the Contact page reaches your inbox (you confirm).
9. Nothing is pushed until you say so. After the push and Pages, the site answers at
   `https://allthingsaman.github.io/vishwakarma/`, and this repo's front page and each project's page here link to it.

## The way back
The site is a new folder and a new repo. Nothing in the six projects changes. To take it offline: turn off Pages in
the repo's settings, or make the repo private. The links to it in this repo go with one commit.

## Not in this task
- A custom domain (it costs money: your call, later).
- A full Hindi version of the site.
- Visitor counting (analytics).
- Contact messages arriving on Telegram through Vidur (Web3Forms sends to e-mail only on the free plan).
- A blog or news page.
- Mascot clips that move: built in phase 3 only if you have made them by then; otherwise a small task later.

## Result
**Phase 1, done 18 Dec 2026** (site repo `~/Desktop/Vishwakarma/Vishwakarma-Site`, local, not pushed):
- The base and the Blueprint look (`67adcfa`), the media from the READMEs (`a180fb8`), the hamsa mark and favicon
  (`2202bc4`), the opening (`5d27b8c`), the journey (`b69a6df`).
- Different from the spec, on your word: Roman letters only; clips that start on b-roll, in 720×1280; pictures only
  from the READMEs, and each tool only its own (the PostKaro stop shows PostKaro's own post page, captured from it
  running; its Studio picture moved to its Claude Code tab).
- The journey is DesignKaro's one-at-a-time stage (each step replaces the last), not the pinned chapter where steps
  pile up: five big pictures can't share one screen.
- Checks: `dk check` 0 FAIL, 1 WARN (the share picture, phase 2); `dk shots` 0 FAIL, 0 WARN; a browser test of the
  stage (each step's video plays on stage and pauses when it leaves).
- Your word, 18 Dec: build all three phases one after another, take the recommended option at each choice, and list
  the choices at the end.

**Phase 2, done 18 Dec 2026** (same repo, local, not pushed):
- The rest of Home (`5754a1a`): the week and its chores, the family of six with live versions and release counts
  from GitHub (the build-day numbers stay if GitHub doesn't answer), the Claude Code tabs, the seven lines, Tulika
  AI with its map film, and "Built by one creator".
- Contact, thanks and 404 (`b786d92`): the form checks each field and sends through Web3Forms; without JavaScript it
  posts and lands on the thanks page. **Until your Web3Forms key is in, it sends nothing** and says plainly to use
  the e-mail beside it. The 404 page works at any address under the site.
- Share picture (1200×630) and icons, drawn by code from the mark (`tools/make-share.sh`); a title, description,
  canonical address and share tags on every page.
- Weight: the first screen is about 0.8 MB before videos; every video is 1.3 MB or less.
- Checks: `dk check` 0 FAIL, 0 WARN (6 allowed, each with its reason in the code); `dk shots` 0 FAIL. The WARNs that
  stay: R15 (five text edges on Home, each on purpose), R19 (the local test server sends no cache header; GitHub
  Pages sends a 10-minute one). A browser test of the form (errors, the topic from the link, the no-key message).
- The fresh-eyes review said "fix"; the fixes are in (`c26e2cb`), listed under "Changes while building" in the spec.
- Still to come from you: the Web3Forms key, the LinkedIn link, the hamsa and Tulika stickers, your photo (if you
  want one in "Built by").

**Phase 3, done 18 Dec 2026** (same repo, branch `develop`, local; GitHub has no `vishwakarma` repo yet):
- The six tool pages (`a9414a5`): ClipKaro, EditKaro, PostKaro, Vidur, DesignKaro and Tulika AI. Each has its mascot
  (it travels from its card on Home), its line and live version, "Get it" with the real install lines and a copy
  button, "See it work" from its README, "How it works", "What comes next", and the previous and next tool.
  DesignKaro's page has the two before-and-after dividers; Tulika's has its phases and "Help build it".
- One script makes all six (`tools/make-tool-pages.py`): change a tool's text there, not in its page.
- Home's cards and every footer now link to the tool pages; `sitemap.xml` and `robots.txt` are in.
- Different from the spec (each is under "Changes while building" in the spec): Vidur's report panels are blurred
  below the first lines, because they show channel numbers; EditKaro's posters show the edit, not your face;
  "How it works" is on every page, written from each README.
- Checks: `dk check` 0 FAIL, 0 WARN (13 allowed, each with its reason in the code); `dk shots` on all nine pages
  0 FAIL. The WARNs that stay: R15 on Home (as in phase 2) and R19 (the local server's cache header). Browser tests:
  the divider (keys, the glide, drag, "reduce motion"), the copy buttons (copied text is exact; if the clipboard is
  refused the line is selected), every local link and file on all ten pages, and every GitHub link.
- The fresh-eyes review said "fix". Fixed (`000e71d`): ClipKaro's first film opens on a full picture; the previous and
  next links run in a line (ClipKaro has no "Before it", Tulika AI no "Next"); PostKaro says to install ClipKaro
  first; the blurred Vidur panels carry a "Numbers blurred" tag. Checked and left as they are, with the reason: the
  "tiny text" (measured: 17 to 24 px, captions 14 px, light on navy; the reviewer judged from shrunken sheets); the
  "empty boxes with JavaScript off" (a real browser with JavaScript off shows every picture; only the check's
  screenshot missed them); the install line one tap below the first screen (the "Get" button goes to it, with what
  it needs beside it); and the same page plan for all six (on purpose: one family, one layout).
**After phase 3, 18 Dec 2026: speed on phones** (`4719fba`, same branch, local). Lighthouse on every page (phone and
laptop, with files compressed as GitHub Pages serves them): accessibility, best practices and SEO 100 everywhere
(best practices 96 only while GitHub's version-number answers were rate-limited by the tests themselves). Two fixes:
- On phones the header grew 76 px until the script folded the links into the Menu button, so the page jumped
  (layout shift 0.087). A one-line script in each page's head now folds it before the first paint. Without
  JavaScript the links stay in the page, as before.
- On phones Home's lead line (the largest thing on the first screen) waited for the motion script. It is there at
  once now; the headline, the mark and the buttons still play the opening.
- Speed after: phones 94 to 100 on the tool pages, Contact and Tulika; Home on a phone 99 with real throttling
  (lead at 1.6 s) and 84 in Google's quick simulation, which counts the video posters that every page loads at the
  start (about 1 MB on Home). Loading the posters only when near the screen would lift it: offered, not done.
  Laptops: 99 to 100. No layout shift on any page.

**Then the posters, 18 Dec 2026** (`9d2cba6`, his yes to "fix the video posters"): a video's poster used to download at
once wherever the video was. Now the players below the first screen get theirs one screen ahead (without script a
picture shows the same frame), and Home's small mascot marks use 144 and 320 px files instead of 480 px. Lighthouse
on a phone: Home 91 (the start of the page 997 -> 477 KB), the tool pages 99; laptops 100.

- Still to come from you: the hamsa and Tulika stickers, the Web3Forms key, the LinkedIn link, your photo (optional),
  your look on the laptop and phone, then the publish (create the repo `vishwakarma`; see the spec's publish steps).

**On GitHub, 26 Dec 2026:** you created the repo (as `Vishwakarma`), and `develop` is pushed (`9d2cba6`, the same code
as above). Before the push, the whole history was checked: no keys, no private files; the only address in it is the
e-mail on the Contact page, which is meant to be there. GitHub Pages addresses care about capital letters, and the
site's links use `/vishwakarma/`, so the repo is renamed to `vishwakarma` (small letters) before Pages is turned on.
- Next, yours: rename the repo, make `main` from `develop` and make it the default branch, then turn on Pages
  (`main`, root). Then the live checks.

**Online, 26 Dec 2026:** you renamed the repo to `vishwakarma`, made `main` from `develop` and turned on Pages. The
site answers at https://allthingsaman.github.io/vishwakarma/ (`main` = `develop` = `9d2cba6`). Checks on the live site:
- Every page answers, and all 102 files and links inside the site work; all 14 links out (GitHub) work. A wrong
  address shows our own 404 page. `http` goes to `https`; files come compressed.
- DesignKaro's `shots` on all nine pages: 0 FAIL, 1 WARN (R15 on Home, on purpose, as before).
- Lighthouse: Home on a phone 99 (first view 1.8 s, 478 KB), on a laptop 100; ClipKaro on a phone 100. Accessibility
  and SEO 100. Best practices 96 only because GitHub refused this laptop's version-number requests after the tests
  had used up its hourly limit; the pages then show the build-day versions, as planned.
- This repo's front page and each project's page here now link to the site.
- Still open: the Web3Forms key and a test message (done-when 8), your look on laptop and phone (done-when 7).
- Not on the site yet: Gravity, the seventh project since 24 Dec 2026, and Tulika AI's move from "on hold" to "starts
  next" (26 Dec). The site still says "six tools". Changing that is new work: it waits for your yes.
