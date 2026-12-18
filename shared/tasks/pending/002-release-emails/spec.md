# Spec SH-002: Release emails

- **Written:** 18 Dec 2026
- **Research last checked:** 18 Dec 2026
- **Code:** the site repo `vishwakarma` (local folder `Vishwakarma-Site`), on `develop`. It holds the form, the privacy
  page and the sending workflow. Then one caller file in each tool repo, each on the branch its own CLAUDE.md asks for.

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today. Above all:
   - Kit's free plan, on Kit's own pages: the subscriber limit, the email limit, and whether the v4 API (with
     `POST /v4/broadcasts`) is open on the free plan.
   - Kit's forms: double opt-in, tags chosen by tick boxes in a plain HTML form, and the form's post address.
   - How Kit sends from a free address such as gmail (Gmail and Yahoo require DMARC alignment).
   - GitHub: a reusable workflow in one public repo called from other public repos; which commit's workflow file runs
     on a `release` event.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (18 Dec 2026)
**The easy automatic way is paid everywhere.** Turning a feed of releases into emails by itself (RSS to email) is a
paid feature at every service checked. So the sending is done by a small GitHub workflow that calls the service's API
when a release is published.

**The free plans** (from review sites; Step 0 checks the official pages):

| Service | Free subscribers | Free emails | RSS to email | API on the free plan |
|---|---|---|---|---|
| Kit | up to 10,000 | no limit on broadcasts | paid | likely yes (v4) |
| Brevo | 100,000 contacts | 300 a day | n/a | yes |
| EmailOctopus | 2,500 | 10,000 a month | not found | not found |
| MailerLite | 250 | about 2,500 a month | paid | n/a |
| Buttondown | 100 | n/a | paid | unclear |

- **Pick: Kit.** It has the largest free list, no limit on emails, tags (one per tool) and double opt-in forms. It is
  made for creators, and its v4 API can create and send a broadcast to subscribers with a given tag.
  Sources: [Kit free plan, 10,000 subscribers](https://markrelay.com/research/site.kit.com-pricing-free-newsletter),
  [RSS is paid](https://www.builtbyfoundry.io/blog/kit-review-2026-is-the-free-plan-really-free),
  [Create a broadcast (v4)](https://developers.kit.com/api-reference/broadcasts/create-a-broadcast),
  [Kit API overview](https://help.kit.com/en/articles/9902901-kit-api-overview).
- **Fallback 1: Brevo**, if Kit's API turns out to be paid. Its free plan has API access and room for 100,000
  contacts, but it sends 300 emails a day, so a large list would get one release over several days.
  Sources: [Brevo free plan limits](https://help.brevo.com/hc/en-us/articles/208580669).
- **Fallback 2: EmailOctopus:** 2,500 subscribers and 10,000 emails a month free. Step 0 checks its API.
  Source: [EmailOctopus pricing](https://www.emailtooltester.com/en/reviews/emailoctopus/pricing/).
- **Sending from a gmail address:** since February 2024, Gmail and Yahoo want the sender's domain to match the
  service that sends. Services handle a free address by sending "via" their own domain. That works, but a custom
  domain lands in the inbox more often. A domain costs money, so it is not in this task.
  Source: [Brevo on the sender rules](https://help.brevo.com/hc/en-us/articles/14925263522578).

**Which tools publish releases** (each repo's public feed, `https://github.com/allthingsaman/<repo>/releases.atom`,
checked 18 Dec 2026):
- ClipKaro, PostKaro, EditKaro and DesignKaro publish releases from their own repos.
- Vidur publishes from its public repo `Advisor-Vidur`. Vidur's working repo is private and has no remote: the public
  repo is updated by Vidur's own publish flow (HANDOVER.md, Vidur's row).
- Tulika AI has no releases (on hold).

### The code today
- **Footer:** `Vishwakarma-Site/contact.html` holds the footer that `tools/make-tool-pages.py` copies into the six
  tool pages. `index.html`, `thanks.html` and `404.html` carry their own copy. 404 uses absolute `/vishwakarma/`
  links.
- **"Get it" section:** each tool page has one, built by the generator.
- **The contact form:** `js/site.js` ("The contact form" section) checks the fields, sends by `fetch`, and falls back
  to a plain post that ends on `thanks.html`. The new form follows the same pattern.
- **No release workflows yet:** none of the five tool repos has one. EditKaro has one workflow, `windows-check.yml`;
  the others have none.

### The evidence
- The owner's message of 18 Dec 2026 (task.md).
- The release feeds above.

## The plan
1. **Kit, with the owner** (write him the clicks):
   - a free account and a confirmed sender;
   - a form "Vishwakarma releases" with double opt-in on;
   - six tags: `clipkaro`, `postkaro`, `editkaro`, `designkaro`, `vidur` and `tulika-ai`;
   - a v4 API key.

   The form ID and the tag IDs are public (they sit in the page's HTML), so they may go in the repo. The API key goes
   only into GitHub secrets.
2. **The form:** a `subscribe` component in the site.
   - Its parts: an email field, six tick boxes (Tulika's reads "Tulika AI, when it opens"), the button "Get release
     emails", and a line linking to the privacy page.
   - It is a plain HTML post to Kit's form address, so it works without JavaScript. `site.js` adds a `fetch` with
     an inline "Check your inbox to confirm" message.
   - Where it goes: the footer of every page (contact.html, then run the generator; the copies in index, thanks and
     404 by hand), and one line on each tool page under "Get it", with that tool ticked.
   - Its styles come from the site's tokens. Its fields are labelled and its tap targets are 44 px, like the contact
     form.
   - One commit.
3. **`privacy.html`:** a short page with the same header and footer. One commit.
4. **The sender**, in the site repo:
   - `.github/workflows/release-mail.yml` is a reusable workflow (`on: workflow_call`, plus `workflow_dispatch` for a
     test by hand). It runs `tools/release-mail.mjs` on Node 22, with no dependencies.
   - The script reads the release from the event (name, tag, notes, link, draft or pre-release). It skips drafts and
     pre-releases.
   - It maps the repo to its tool (name, Kit tag, the site page, and one "how to update" line that Step 0 takes from
     each tool's README).
   - It turns the notes' Markdown into simple HTML: headings, lists, links, bold and code. A small built-in
     converter is enough.
   - It builds the subject "<Tool> <version>: <release title>", then calls `POST /v4/broadcasts` with a subscriber
     filter on the tool's tag.
   - It never sends twice: it first looks at recent broadcasts and stops if one already has that subject.
   - It prints counts only, never an address.
   - The switch is the repo variable `RELEASE_MAIL`: `draft` (the default: a draft in Kit, the owner presses Send),
     `send`, or `off`.
   - One commit.
5. **Tests:** `node --test tools/release-mail.test.mjs` runs on made-up releases.
   - The Markdown to HTML conversion.
   - The subject.
   - The tag for each repo.
   - Drafts and pre-releases skipped.
   - The never-twice check, against a fake API.
   - A `--dry-run` flag that prints the email instead of calling Kit.
6. **Each tool repo:** a caller, `.github/workflows/release-mail.yml` (about 12 lines: `on: release: types:
   [published]`, then `uses:` the site repo's workflow at a pinned commit, with `secrets: inherit`).
   - Five commits, one per repo, each on the branch that repo's CLAUDE.md asks for.
   - Vidur's goes into its public repo through Vidur's own publish flow.
   - It runs from a tool's first release after the owner merges to `main` and adds the secret.
7. **Check and hand over:**
   - `dk check` and `dk shots` on every page.
   - A subscribe test on the live site, and a `workflow_dispatch` test in draft mode.
   - The owner's clicks in Kit and GitHub, written step by step.

## Tests
- Unit tests: `tools/release-mail.test.mjs` (above), only on made-up releases and a fake API.
- The real check:
  - Subscribe a test address on the live site, then confirm it.
  - Run the workflow by hand in `draft` mode and look at the draft in Kit: its title, notes, links and tag filter.
  - Send it to the test address once in `send` mode.
  - Click unsubscribe.
- The site: `dk check` and `dk shots` (with JavaScript off and motion off) on every page.

## Docs to update
- The site's README: a "Release emails" section on how it works, the switch, where the key lives, and how to stop it.
- Each tool repo: one line in its CHANGELOG with the next release.
- HQ: this task's Result, then the shared list. HANDOVER.md and the memory note `vishwakarma-hq.md`.

## Cost and risk
- **Money:** nothing. Kit is free up to 10,000 subscribers, and GitHub Actions is free for public repos.
- **Time:** one window, plus the owner's 15 minutes in Kit and GitHub.

What could go wrong:
- **A wrong email to every subscriber.** Draft mode comes first, and the never-twice check stops repeats.
- **The spam folder.** Kit sends a gmail sender "via" its own domain. A custom domain later helps more.
- **The key leaking.** It lives only in GitHub secrets, and the key scan runs before every push.
- **Kit changes its free plan.** The fallbacks are above. The subscriber list can be exported at any time.
- **A Vidur release goes out before its public repo has the caller file.** Then that release sends nothing, and
  nothing breaks.
- **Privacy.** Addresses live only in Kit, never in a repo, a log or this HQ.

## Changes while building
(Empty until building.)
