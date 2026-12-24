# Spec SH-001: The Vishwakarma website

- **Written:** 18 Dec 2026
- **Research last checked:** 18 Dec 2026
- **Code:** a new repo. Folder `~/Desktop/Vishwakarma/Vishwakarma-Site`, GitHub `allthingsaman/vishwakarma` (public;
  the owner creates it at the publish), branch `main`. Plain HTML, CSS and a little JavaScript, no build step: GitHub
  Pages serves the folder as it is.
- **Built with:** the DesignKaro skill (installed for every chat at `~/.claude/skills/designkaro`), in a fresh window
  opened inside the site's folder: "Build SH-001, phase 1" (then 2, then 3).

Read [task.md](task.md) first: it says what is wanted and what was decided. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, browser features, free form services, display faces that set Devanagari and Latin together.
2. Check that the facts below still hold: the GSAP version DesignKaro pins, Web3Forms' free plan and its form fields
   (the redirect field and the spam trap), GitHub Pages' limits, View Transitions support, the versions of the six
   projects.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know

### Research (18 Dec 2026)
- **GitHub Pages:** a published site may be at most 1 GB; bandwidth has a soft limit of 100 GB a month; 10 builds
  an hour ([GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)).
  A project site lives under a path: `https://allthingsaman.github.io/vishwakarma/`. **So every link and file
  address in the site must be relative.** A link that starts with `/` goes to `allthingsaman.github.io`, which is a
  different site (the owner's business site).
- **Web3Forms:** free for 250 messages a month, "free forever"
  ([web3forms.com](https://web3forms.com/), [pricing](https://web3forms.com/pricing)). The access key arrives by
  e-mail and is meant to sit in public page code ([docs](https://docs.web3forms.com/)). A form posts to
  `https://api.web3forms.com/submit`. Reviews say the free plan has spam protection, hCaptcha and a custom redirect
  ([a review](https://splitforms.com/reviews/web3forms)); check the field names in the official docs in Step 0.
  Webhooks are paid, so messages reach e-mail only.
- **GSAP:** free for every use since 2025, with all its plugins. DesignKaro pins **3.15.1**
  (`~/.claude/skills/designkaro/references/gsap.md`). Self-host it with
  `node ~/.claude/skills/designkaro/scripts/dk.mjs gsap add --plugins <the ones used> --out js/vendor`.
- **Page transitions:** View Transitions between pages work in Chrome 126, Safari 18.2 and Firefox 162
  (DesignKaro's `references/libraries.md`, checked 28 Nov 2026). Elsewhere the page simply changes, which is the
  right fallback.
- **The hamsa:** Vishwakarma's most common picture shows an old, white-bearded man with four arms, with his vahana,
  the hamsa (a goose or swan) ([Wikipedia: Vishvakarma](https://en.wikipedia.org/wiki/Vishvakarma),
  [Hamsa (bird)](https://en.wikipedia.org/wiki/Hamsa_%28bird%29)). In Bengal he rides an elephant. The hamsa stands for
  discernment: in the old saying it separates milk from water. Here the hamsa is the family's mascot and the logo's
  subject. The god himself is never drawn.
- **Moving mascots (optional):** free image-to-video tools give daily credits (their own claims, Nov–Dec 2026; the
  names were given in the chat, not here). The way in: a 4-second clip of a sticker on a flat green background, then
  ffmpeg cuts out the green (`chromakey` plus a despill), and the result is an animated WebP with see-through edges.
  It is set to play once. Animated WebP plays in every current browser. Prompt-to-Lottie tools were looked at and
  not used: about 10 free tries in total, and they don't match the sticker style.

### DesignKaro's rules that shape this site
Read the skill's `SKILL.md` in full before building. The parts that matter most here:
- **The floor** (never waived): real content only; gaps are marked slots (`data-slot="…"`) and listed at hand-over.
  Every value comes from tokens. None of the AI tells in `references/ai-tells.md`: purple-to-blue gradients, gradient
  text, glass cards, glows, emoji as icons, spaced-capital eyebrow labels, fake avatars. Two font families at most.
  One `h1` per page, a visible focus ring, AA contrast, 44 px touch targets. Motion only on `transform` and
  `opacity` (plus `clip-path` on one element). Every page is complete with JavaScript off and with motion turned off.
  `overflow-x: clip` on `html` and `body`. Library versions are pinned.
- **The cinematic level** (`references/motion.md`): a headline reveal and a few section reveals; **one scroll story
  per page** (a pinned chapter); a cross-fade between pages plus one shared element; at most about 80 KB of motion
  script. On phones (under 40rem), pinned chapters become plain stacked sections.
- **Never:** parallax, custom cursors, tilt cards, typewriter or scrambling text, endless loops. A video gets a
  poster first, `muted`, `playsinline`, and a visible pause; with motion turned off it shows the poster only
  (`references/imagery.md`).
- **One drawn SVG per page** (the "drawn once" recipe in `references/gsap/svg.md`): on Home, that is the mark.
- **Every picture is served from the site itself:** `dk shots` flags pictures taken from other sites. So the mascots
  are downloaded once from Cloudinary into the repo.
- **Before the hand-over:** `dk check`, `dk shots`, the eye pass and the fresh-eyes review (`references/review.md`).
  Before a launch: `references/launch.md` (titles, descriptions, share image, icons, 404, sitemap).

### The material (all real, on this laptop, 18 Dec 2026)
**Mascots** (the four stickers: thick white die-cut outline, bold black lines, glossy cartoon shading):
- ClipKaro, a bluebird with scissors and a film strip: Cloudinary `v1793979523/Cheerful_Bluebird_Filmstrip_Sticker_ugg1n5.png`
- PostKaro, the bluebird as a postman: Cloudinary `v1794369701/png_style_sticker_illustration_no_background_tr_ihlxsr.png`
- DesignKaro, a bowerbird with colour swatches: Cloudinary `v1795801456/Creative_Blue_Bird_Designer_Sticker_1_lczjjq.png`
- EditKaro, a clapperboard straightening a film strip: `EditKaro/docs/media/mascot.png`
- Vidur, a painted old counsellor in a white turban on a navy circle (not a sticker; it stays):
  `Vidur/docs/images/vidur.png`
- The Cloudinary account is `res.cloudinary.com/amanupadhyay1211/image/upload/…` (the full addresses are on this
  repo's [front page](../../../../README.md)).
- Still to come from the owner: the hamsa and the Tulika AI stickers (prompts in task.md).

**Each project's pictures** (paths inside each project's folder; GIFs are 800 px, 2–6 MB, 128 colours):

| Project | Pictures and GIFs |
|---|---|
| ClipKaro | `docs/media/`: hook-first, two-people, deep-clip, live-clipping, gameplay, gameplay-friends, compilation (GIFs); studio, caption-looks, captions-clear, landscape (PNGs) |
| EditKaro | `docs/media/`: hero (raw beside the edit), clean-cut, broll, cold-open, graphics, words-behind, blur, gestures, photo-pile (GIFs); storyboard, critic, how-it-works, library, library-tables (PNGs); resolve-broll, resolve-face (JPGs) |
| PostKaro | none in a README of its own; ClipKaro's README shows PostKaro's Studio page (`docs/media/studio.png`); plus screenshots of PostKaro itself (his word, 18 Dec 2026) |
| Vidur | `docs/images/`: hero (GIF of real posts), chat-day, chat-tap (Telegram, other creators' names already blurred), card-instagram, card-linkedin, post-framed, post-split, tab-setup, how-it-works |
| DesignKaro | `docs/images/`: conference, route, focus (GIFs); redesign-before/after, flask-before/after, writer, devtool (WebP) |
| Tulika AI | `TulikaAI/phase0/results/engine-hyperframes.mp4`: the 60-second Hindi map film, 1920×1080, 4.8 MB, no sound |

- **Where the GIFs came from:** ClipKaro and EditKaro make theirs with `docs/media/make_demos.py`, and DesignKaro with
  `docs/images/make-gifs.mjs`. Where a script can still run on this laptop, render MP4s from its sources (sharper
  than a 128-colour GIF). Otherwise convert the GIFs.
- **Clips for the opening:** ClipKaro's finished clips are `ClipKaro/output/<video>/edited/NN-<name>.mp4`. Which ones
  went live: PostKaro's database `~/.local/share/postkaro/postkaro.db`. Read a copy, never the live file. A post
  that went live on YouTube carries its link. Each clip starts on a good b-roll picture, never on the owner's face,
  and none carries another channel's watermark (his word, 18 Dec 2026, in place of "prefer clips of the owner
  talking"). Show him a sheet of the chosen clips before anything goes online.
- **Pictures come from the READMEs** (his word, 18 Dec 2026): they already show the real thing; never a random
  picture. **Each tool shows only its own material** (his word, 18 Dec 2026): PostKaro uses screenshots of PostKaro
  itself, never ClipKaro's live-clipping demo ("they are completely different things").
- **PostKaro screenshots, only if needed:** PostKaro's own memory notes say how to screenshot it and restart it safely:
  `~/.claude/projects/-home-amanu-Desktop-Vishwakarma-PostKaro/memory/`. Never restart it while it is posting. Blur
  account e-mails and anything private. Good screens: the Queue, the Schedule window (when and where every post
  goes), a video's clips with the When/Where panel, the Studio.

**Words** (public sources only):
- This repo's [front page](../../../../README.md) and [VISION.md](../../../../VISION.md).
- Each project's page here.
- Each project's README on GitHub.
- For Tulika AI, only its [page here](../../../../TulikaAI/README.md) and the facts in
  `TulikaAI/phase0/results/README.md`: for example, the film was rendered in 44.5 s on this laptop, with the Hindi
  letters correct. **Never** use the local plan files (`EditKaro/docs/plan-tulika.md`, `plan-from-scratch.md`): they
  name other tools and people.
- "What you type" lines come word for word from the READMEs. For example, ClipKaro's
  `install this repo: https://github.com/allthingsaman/ClipKaro`, and EditKaro's
  `edit the whole video: "<path to your video>"`. Find each tool's own.

**Numbers:**
- **Allowed:** versions, the number of releases (git tags), tests passing (each repo's own quick test run, with the
  date), languages (3), tasks done here.
- **Never:** channel numbers, views, followers, earnings.
- **Versions on 18 Dec 2026** (read again at build time): ClipKaro v3.1, PostKaro v0.18.2, EditKaro v2.1.1,
  DesignKaro v1.3.1, Vidur v1.20.0.

**The other site:** `allthingsaman.github.io` is the owner's business site ("All Things", in DesignKaro's Ledger
look). This task doesn't touch it. The e-mail it shows publicly is the one the Contact page shows.

## The design

```markdown
**DesignKaro · design plan**
- **Look** · a custom look, "Blueprint" (looks.md § Custom): a deep blueprint navy ground, chalk-white type and line
  drawings, one sunshine yellow for the main action and the journey's line, royal blue for secondary marks. Sample
  the exact blue and yellow from the stickers, and the navy from Vidur's roundel, then tune them for AA contrast.
  Type: Roman letters only, for a global audience (his word, 18 Dec 2026, in place of the Hindi headings first
  planned). One family, Anek (its Latin letters), condensed and heavy for headings, normal width for text.
  Self-hosted, display=swap.
- **Dark** · visitors open it on a phone from Instagram or Telegram, often in the evening, and the real videos read
  best on a dark ground.
- **Motion** · cinematic: the mark draws itself once; the headline's lines reveal; one pinned chapter on Home (the
  journey); the family cards come in once, each mascot with a small pop (within 16 px and 0.96 to 1.04 scale); numbers
  count up once; a cross-fade between pages with the mascot as the shared element (phase 3). Nothing loops.
- **Shape** · dealt by `dk deal --kind <the kind pages.md gives> --material product --look <the custom look>`; take
  the deal unless the material refuses it, and say why.
- **Pages** · Home · ClipKaro · EditKaro · PostKaro · Vidur · DesignKaro · Tulika AI · Contact · 404
- **Signature** · one video's journey through the family, as you scroll: idea, edit, clips, posts, numbers back to
  the idea
- **Material** · real: the five mascots, every README's pictures and GIFs, PostKaro's live screens, the Tulika film,
  posted clips, the HQ texts · missing: the hamsa and Tulika stickers, the Web3Forms key, the LinkedIn link, the
  owner's photo and lines
- **Not the default** · the default "AI tools" site is a dark page with a purple-blue glow, a centred hero with two
  buttons, three icon cards, a logo strip and invented testimonials. Here: the architect's blueprint from the brand's
  own name, the mascots' own blue and yellow, real output from real videos, and the loop the tools really make.
```

**The mark:** a hamsa drafted like an architect's drawing: compass arcs and straight edges, with the construction
circles kept faint. It works at 400 px (the opening, drawn once) and at 16 px (a simpler favicon form). It is used in
the header, as the favicon, on the share image, and on the 404 page.

### Home, top to bottom
1. **Header:** the mark and "Vishwakarma" (`translate="no"`). Links: The family, How it works, Tulika AI, Contact, and
   GitHub at the right. On phones, a native disclosure menu (`references/interactions.md`).
2. **The opening:**
   - The mark draws itself (about 1.2 s).
   - "Vishwakarma", and under it one short line that says whose name it is: the architect of the gods in Hindu
     stories, who rides a swan.
   - The line from this repo's front page: "Six AI tools that run a creator's channel, from the idea to the post. On
     the creator's own computer, in English, Hindi and Hinglish."
   - One action, "Follow one video" (to the journey), and a quiet "Contact" link.
   - Beside it, three vertical frames play real posted clips one after another, once, then rest on their posters. A
     pause/replay button. With motion off: the posters only. The clips are chosen for their b-roll: each starts on a
     good b-roll picture, never on the owner's face, and is encoded at 720×1280 (his word, 18 Dec 2026).
3. **The week:** VISION's sentence on the chores that are not creating (cutting clips, editing, designing pages,
   posting at the right times, reading numbers, finding the next idea), each paired with the tool that takes it.
4. **The journey (the signature):** a pinned chapter with five stops. A yellow line traces the loop as you scroll
   (the pinned chapter and scrubbed progress line recipes in `references/gsap/scroll.md`).
   - **Vidur:** the idea, from a Telegram screenshot.
   - **EditKaro:** the raw recording beside the edit.
   - **ClipKaro:** a hook-first clip.
   - **PostKaro:** its own post page, captured from PostKaro running on the laptop: one clip, live on all three.
   - **Back to Vidur:** a real card or report, "the next idea is better".

   Each stop has its mascot and one line. On phones: five stacked steps with the same material and a plain vertical
   line.
5. **The family:** six cards. Each has its mascot, the name, the one line from the
   front page, the live version, and "Open". Until phase 3, "Open" goes to GitHub; then to the tool's page. Tulika's
   card says "On hold · help build it".
6. **"It lives in Claude Code":** tabs, one per tool (the native tabs pattern). On one side, what you type, word for
   word from its README, in a plain terminal-like panel; static text, no typing effect. On the other side, what you
   get: a real video or picture. Vidur's tab shows what you send on Telegram. PostKaro's shows its own screens.
7. **The lines that don't move:** VISION's seven lines, set large and numbered, with no icons.
8. **In numbers:** counted up once, with "from the repos, <date>" under them.
9. **Tulika AI, the next one:**
   - The Phase 0 film: a poster and a play button; it has no sound.
   - Its real line: 60 seconds of Hindi map film, drawn by code alone, rendered in 44.5 s on a laptop. The film keeps
     its Hindi place names: the English name sits under each one (his word, 18 Dec 2026).
   - The four ways in, and what it needs, both from its page here.
   - "Help build it", which opens `contact.html?topic=tulika`.
10. **Built by one creator:**
    - The owner's name and GitHub.
    - His photo and lines if given; otherwise text only.
    - "Every task and spec is public", linking to this repo.
11. **Footer:**
    - The mark, the six tools, this repo, GitHub, Contact.
    - "Designed with DesignKaro", which is true and is itself a showcase.

### Contact
- An `h1` and one line.
- **The form:**
  - Fields: name, e-mail, topic, message. The topic is a radio group: use a tool / help build Tulika AI / work
    together / something else, preselected from `?topic=`.
  - Hidden fields: the access key, a subject line, a redirect to a thanks page (the no-JavaScript path), a spam trap.
  - With JavaScript: send with `fetch`, show the result inline in a polite live region, and keep the typed text when
    something fails.
- **Beside the form:** the e-mail (the public one), GitHub, LinkedIn (a slot until he gives it).
- **A thanks page** for the no-JavaScript path.

### The six tool pages (phase 3)
- **Each page:**
  - The opening: the mascot (the shared element from its card on Home), the name, one line, the live
    version.
  - "Get it": the real install line, with a copy button.
  - "See it work": the best features first, in its README's order, each with its real video or picture and two to
    four lines.
  - "How it works", where the repo has that picture (EditKaro, Vidur).
  - What comes next, from its page here.
  - Links to GitHub and to its page here; previous and next tool.
- **Per tool:**
  - DesignKaro adds the before/after divider (the Draggable recipe) on its redesign and Flask pairs, and "this site
    was designed with it".
  - PostKaro uses its real screenshots.
  - Vidur notes that it runs on a free server.
  - Tulika AI shows its plan summary, its phases table, the film, and "help build it".

## The plan

### Phase 1 (window 1): the base, the mark, the media, the opening and the journey
1. Create `~/Desktop/Vishwakarma/Vishwakarma-Site`:
   - `git init`, with the owner's git identity as in his other repos.
   - `.gitignore`: `.designkaro/`, `node_modules/`, `private/`, `*.env`. Plus `.nojekyll`.
   - A short `README.md`: what it is, how to open it locally, how to make the media again.
   - Add `Vishwakarma-HQ` to the folder's `.claude/settings.local.json` under `permissions.additionalDirectories`,
     as for the other projects (his yes to this task covers it).

   Commit.
2. Write `.designkaro/brief.md` (from task.md). Make the custom look (`looks.md` § Custom): `dk init`, then
   `css/tokens.css` with the sampled colours and the chosen faces. Write `.designkaro/system.md`. Commit.
3. Write `tools/make-media.sh` (ffmpeg; one job at a time; check `free -h` first and keep 1 GB free):
   - GIFs to MP4: H.264, CRF about 28, `-movflags +faststart`, no sound, at most 800 px wide.
   - A WebP poster for every video.
   - Posted clips to 540×960, 6–8 s each.
   - The Tulika film to 1280×720.
   - The mascots to WebP in `media/mascots/`.

   Make a contact sheet of each video's frames and look at it. Commit.
4. Draw the mark (`media/mark.svg`, plus the small favicon form). Commit.
5. Build the header, the footer and the opening. Run `dk shots`, look at the pictures, fix. Commit.
6. Build the journey chapter from the READMEs' pictures: desktop pinned, phones stacked. Run `dk shots` with
   `--stops` through the chapter, so every stop is seen. Commit.
7. Run `dk check` and `dk shots`, and fix. Write phase 1's line under "Result" in task.md here, then
   `python3 check.py` and commit here.

### Phase 2 (window 2): the rest of Home, Contact, 404, the launch details
1. Build the family, the Claude Code tabs, the lines that don't move, the numbers, Tulika's section, and "Built by".
   Run each repo's quick tests for the "tests passing" number only if they are cheap and run one at a time;
   otherwise leave that number out.
2. Live versions: a small script asks `https://api.github.com/repos/allthingsaman/<repo>/tags`. That's 5 calls a
   visit, against GitHub's 60 an hour without a login, so keep the answer in `sessionStorage`. Sort by version. The
   build-time version is written in the HTML as the fallback.
3. Build the Contact and thanks pages, and wire Web3Forms. Until his key comes, the form is a marked slot.
4. Build the 404 page. Then the head of every page:
   - a title and a description per page;
   - a share image, 1200×630, made by code from the mark and the name;
   - an SVG favicon, plus a PNG and an Apple touch icon;
   - the canonical address under `https://allthingsaman.github.io/vishwakarma/`.
5. Check the weight: the first screen in about 1 MB before videos, each video about 1.5 MB or less, and
   `preload="none"` on videos below the first screen.
6. Run all the checks, then the fresh-eyes review (`references/review.md`, a fresh helper that sees only the
   screenshots and the brief), and fix. Then the owner's own look:
   - On the laptop: `python3 -m http.server` (see Tests).
   - On his phone: through the laptop's address on the same Wi-Fi, if the firewall allows it. Otherwise after the
     publish. Never `sudo`.
7. If he wants it: publish now (below), so the link works sooner. The family's "Open" links go to GitHub until
   phase 3.

### Phase 3 (window 3): the six tool pages
1. Make a page template from Home's parts. Each page's content comes from its README and its page here (public facts
   only).
2. Page transitions: the `@view-transition` cross-fade, with the mascot as the shared element between its card and
   its page (`references/page-transitions.md`, "One shared element").
3. Put in the owner's new stickers (the hamsa, Tulika). If he has made moving clips: cut out the green, make animated
   WebP, play once when in view, and keep a still for motion-off.
4. Add `sitemap.xml` and `robots.txt`. Run the checks, the review and his look.

### The publish (only on the owner's word)
1. He creates the empty public repo `vishwakarma` on github.com.
2. Before pushing, scan for keys and private paths (the Web3Forms key is public by design):
   `git grep -nE "(sk-|gsk_|nvapi-|AIza|tvly-|ghp_)"`, plus a look for laptop paths and names of other creators or
   tools.
3. `git push git@github.com-personal:allthingsaman/vishwakarma.git develop`. Never `gh`. Claude pushes only to
   `develop` (his rule from 18 Dec 2026); `main` is his.
4. He makes `main` from `develop` on github.com (the branch menu, "View all branches", "New branch", source
   `develop`), then turns on Pages: Settings, Pages, branch `main`, folder `/ (root)`. Later changes reach the site
   when he merges `develop` into `main`.
5. `dk shots https://allthingsaman.github.io/vishwakarma/`, also as a returning visitor (`--returning`).
6. Add the links: this repo's front page (at the top), each project's page here, the top `CLAUDE.md` (the site's
   folder: Vishwakarma's front page, not a seventh project), `HANDOVER.md`, and the memory note `vishwakarma-hq.md`.

## Tests
A static site has no unit tests. These are the checks:
- **`dk check`** on the site's folder: 0 FAIL; each WARN fixed or explained next to it.
- **`dk shots`** on every page: desktop, phone, motion off, JavaScript off, 360 px, plus `--stops` through the
  journey. Open the pictures and look at them.
- **The path trap:** serve the site under a `/vishwakarma/` prefix, as GitHub will. For example, a folder with a link
  named `vishwakarma` pointing at the site, `python3 -m http.server 8090` in that folder, then
  `http://localhost:8090/vishwakarma/`. Every link, picture, font and video must load.
- **Contact:** one real message with his key, with JavaScript and without it (the thanks page).
- **Live versions:** with GitHub's address blocked, the build-time versions still show.
- **The fresh-eyes review** after phases 2 and 3.

## Docs to update
- The site's `README.md`: how to open it, change colours (the tokens), make the media again, and publish.
- Here: a line under "Result" per phase; at the end, `git mv` to `done/`, the list in `shared/README.md`, the links
  on the six project pages, the link on the front page, then `python3 check.py`.
- `~/Desktop/Vishwakarma/CLAUDE.md` and `HANDOVER.md` (the site's folder and repo), and the memory note
  `vishwakarma-hq.md`.

## Cost and risk
- **Time** (estimate): three windows of about 2–3 hours each. Claude usage, also an estimate: about 1–2M tokens a
  window, plus one fresh reviewer in phases 2 and 3.
- **Heavy jobs:** ffmpeg encodes and Chrome screenshots, one at a time, with 1 GB of memory kept free. On 18 Dec,
  14 GB of disk was free; the site's media should come to about 50–100 MB (estimate).
- **Risks:**
  1. **Paths under `/vishwakarma/`:** an absolute link breaks on GitHub. The path-trap test catches it.
  2. **Heavy videos on phones:** posters first, `preload="none"`, small encodes, play only when in view.
  3. **Film footage inside his clips (copyright):** they are already public on his channels and in ClipKaro's
     README. Say it once on the clip sheet; he decides. Prefer his own talking clips.
  4. **A god's name as the brand:** keep it respectful. The god is never drawn; the hamsa is the mascot.
  5. **The Web3Forms key in a public page:** that is by design. Spam: the trap field and their own filter. 250
     messages a month at most.
  6. **Live versions:** GitHub allows 60 calls an hour per visitor without a login; the fallback covers it.
  7. **Older browsers without View Transitions:** the page simply changes.
  8. **A public repo:** no keys, no private paths, and no other creators' or tools' names (the scan before the
     push).
  9. **New stickers that don't quite match:** the cards still work with the mark, and he can make them again.

## Changes while building
- 18 Dec 2026, his words: Roman letters only for a global audience; the clips start on b-roll, not his face, in high
  quality; pictures only from the READMEs; build all three phases in one go, taking the recommended option at each
  choice and listing the choices at the end.
- The journey uses the "one-at-a-time viewer" recipe of `references/gsap/scroll.md` instead of the pinned chapter:
  each stop has a big picture or video, and five of them can't stay on one screen.
- The tool pages show the name in Roman letters only.
- 18 Dec 2026, his word: each tool shows only its own material. The PostKaro journey stop shows PostKaro's own post
  page (a screenshot of it running, read-only); its Claude Code tab shows the Studio, with no ClipKaro demo.
- Web3Forms, checked in its docs on 18 Dec 2026: the redirect to a thanks page works on the free plan only on the
  same domain (ours is); the spam-trap field `botcheck` still works, though the docs now prefer a captcha; the
  answer to a fetch carries its message either at the top or under `body`, so the page reads both.
- After the fresh-eyes review (phase 2): the quiet link in the opening goes to the tools (`#family`) instead of
  Contact, so the main action is one tap from the first screen; Contact stays in the menu, the footer and "Built by".
  The seven lines are set as a drawing's numbered notes, one per row.

- Phase 3, 18 Dec 2026: the six tool pages come from one script, `tools/make-tool-pages.py` in the site repo, with
  the header and footer taken from `contact.html`, so they cannot drift apart.
- "How it works" is on every tool page, as numbered steps written from each README, not only where a repo has a
  picture of it. Vidur's own picture of it is left out: it names other tools.
- EditKaro's before-and-after videos: each poster is a frame where the edit shows (the B-roll shot, the CUT card, the
  TV bars, the badge, the words behind his head, the pile of photos), not the first frame, which was only his face.
- Vidur's 7 AM and 9 AM report panels show channel numbers in his README. On the site, everything below the first
  lines is blurred (the "no channel numbers" rule), and the captions say so. Home's journey uses the same panels.
- Vidur's LinkedIn picture is cropped to the two screens that show the post and the Post button; the third quotes
  other people's names.
- The before-and-after divider is DesignKaro's Draggable recipe plus a keyboard glide: Page Up, Page Down, Home and
  End glide; arrow steps, drags and "reduce motion" move at once. The recipe alone fails DesignKaro's own motion
  check (M3: GSAP with no "reduce motion" branch); that is a fix for DesignKaro later.
- Sections with one short list ("What comes next", Tulika's studio, phases and needs) put the heading on the left
  and the list on the right on wide screens, after `dk shots` flagged a narrow column alone on a wide screen.
- On phones, Tulika's phases table stacks each phase (its name and the rented card on one line, what it makes
  below), so no column runs off the screen.
- Long install lines wrap after a slash, never inside a word; the copy button copies the exact line. If the
  clipboard is refused, the line is selected for Ctrl+C.
- The publish pushes `develop` only (his rule from 18 Dec 2026): he makes `main` and turns on Pages.
- After the fresh-eyes review (phase 3): ClipKaro's live-clipping poster is second 8, where the posted clip shows
  (its first frame is a half-empty panel); the previous and next links run in a line, not a loop, because "Before it:
  Tulika AI" on ClipKaro's page read oddly for a planned tool; blurred pictures carry a "Numbers blurred" tag.
