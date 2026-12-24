# Spec SH-002: Release emails (version 2)

- **Written:** 18 Dec 2026. Version 2 the same day, after his choices: GitHub Pages and Kit, ₹0, safe.
- **Research last checked:** 18 Dec 2026
- **Code:** the site repo `vishwakarma` (local folder `Vishwakarma-Site`), on `develop`. It holds the form, the privacy
  page and the sending workflow. No tool repo changes.
- **Needs first:** [SH-003](../003-free-domain/task.md). The sender address must be on our own domain.

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.
**His rules for this task:** it costs ₹0 (no card anywhere, no paid plan, no paid domain), and nothing runs on
Vidur's server.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today. Above all:
   - **Kit's free plan:**
     - the subscriber limit;
     - that the v4 API, `POST /v4/broadcasts` and listing broadcasts are open on the free plan;
     - double opt-in, and tags chosen by tick boxes in a plain HTML form;
     - the form's post address.
   - **GitHub Actions:**
     - an environment's secret is handed only to a job that names the environment, from the branches the environment
       allows;
     - scheduled workflows in a public repo stop after 60 days without activity. Check whether a run that calls the
       "enable workflow" API resets that clock.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (18 Dec 2026)
**Kit needs a domain of our own to send from.** Its help page "Why do I need my own domain to send email?" says: "to
email your subscribers, you need an address on a domain you own" and "Free addresses like @gmail.com, @yahoo.com, or
@hotmail.com won't work". The address must receive one confirmation email; a forward to Gmail is fine ("Make sure the
forward works before you add the address in Kit"). Domain verification adds records such as `cka._domainkey.<domain>`
and one DMARC record, copied from Kit's "Verify your sending domain" screen.
Sources: [own domain](https://help.kit.com/en/articles/2502505-why-do-i-need-my-own-domain-to-send-email),
[verify your domain](https://help.kit.com/en/articles/2502558-verify-your-domain-to-optimize-your-deliverability).
SH-003 gets that domain for free.

**Turning a feed of releases into emails by itself (RSS to email) is paid everywhere checked.** So a small GitHub
workflow does the sending through Kit's API.

**The free plans** (from review sites; Step 0 checks the official pages):

| Service | Free subscribers | Free emails | RSS to email | API on the free plan |
|---|---|---|---|---|
| Kit (the pick) | up to 10,000 | no limit on broadcasts | paid | likely yes (v4) |
| Brevo | 100,000 contacts | 300 a day | n/a | yes |
| EmailOctopus | 2,500 | 10,000 a month | not found | not found |
| MailerLite | 250 | about 2,500 a month | paid | n/a |
| Buttondown | 100 | n/a | paid | unclear |

Sources:
- [Kit free plan](https://markrelay.com/research/site.kit.com-pricing-free-newsletter)
- [RSS is paid on Kit](https://www.builtbyfoundry.io/blog/kit-review-2026-is-the-free-plan-really-free)
- [Create a broadcast (v4)](https://developers.kit.com/api-reference/broadcasts/create-a-broadcast)
- [Brevo free plan](https://help.brevo.com/hc/en-us/articles/208580669)
- [GitHub: scheduled workflows stop after 60 days without activity](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)

**Which tools publish releases** (each repo's public list, checked 18 Dec 2026):
- ClipKaro, PostKaro, EditKaro and DesignKaro publish from their own repos.
- Vidur publishes from its public repo `Advisor-Vidur`.
- Tulika AI has none yet (on hold).

### The code today
- **Footer:** `Vishwakarma-Site/contact.html` holds the footer that `tools/make-tool-pages.py` copies into the six
  tool pages. `index.html`, `thanks.html` and `404.html` carry their own copy.
- **"Get it" section:** each tool page has one, built by the generator.
- **The contact form:** `js/site.js` ("The contact form" section) checks the fields, sends by `fetch`, and falls back
  to a plain post that ends on `thanks.html`. The new form follows the same pattern.

## The plan
1. **Kit, with the owner** (write him every click):
   - a free account with two-factor login;
   - the sender `releases@<domain>`, confirmed through the forward;
   - the domain verified (its records go into Cloudflare);
   - a form "Vishwakarma releases" with double opt-in on, and its spam protection on;
   - six tags: `clipkaro`, `postkaro`, `editkaro`, `designkaro`, `vidur` and `tulika-ai`;
   - a v4 API key.

   The form ID and the tag IDs are public (they sit in the page), so they may go in the repo. The key goes only into
   the `kit` environment.
2. **The form:** a `subscribe` component in the site.
   - Its parts: an email field, six tick boxes (Tulika's reads "Tulika AI, when it opens"), the button "Get release
     emails", and a line linking to the privacy page.
   - It is a plain HTML post to Kit's form address, so it works without JavaScript. `site.js` adds a `fetch` with an
     inline "Check your inbox to confirm" message.
   - Where it goes: the footer of every page (contact.html, then run the generator; by hand in index, thanks and
     404), and one line on each tool page under "Get it", with that tool ticked.
   - One commit.
3. **`privacy.html`:** a short page with the same header and footer. One commit.
4. **The sender**, all in the site repo:
   - `.github/workflows/release-mail.yml`:
     - **Starts:** `schedule` (hourly, at a minute off the hour) and `workflow_dispatch` (with a `dry_run` choice).
       Never on `pull_request` or `pull_request_target`.
     - **Runs:** one job with `environment: kit`. The environment allows only the `main` branch.
     - **Permissions:** `contents: read`, plus `actions: write` only if Step 0 shows that re-enabling keeps the
       hourly clock alive.
     - **Steps:** GitHub's checkout pinned to a full commit, then `node tools/release-mail.mjs`. Node comes with the
       runner, so there is no setup step and no npm install.
   - `tools/release-mail.mjs` (Node 22, no dependencies):
     - Reads the newest releases of the five repos from GitHub's API, with the job's read-only token.
     - Skips drafts and pre-releases, and anything published before the repo variable `RELEASE_MAIL_SINCE` (the day
       it goes live), so old releases are never mailed.
     - Maps each repo to its tool: the name, the Kit tag, the site page, and one "how to update" line that Step 0 takes
       from each tool's README.
     - Turns the notes' Markdown into simple HTML (headings, lists, links, bold, code) with a small built-in converter.
     - Builds the subject "<Tool> <version>: <release title>".
   - **It never sends twice:** each broadcast carries the marker `release:<repo>@<tag>` in its internal description,
     and the script lists recent broadcasts first and skips a release already there. There is no state file.
   - **The switch:** the repo variable `RELEASE_MAIL` is `draft` (the default: a draft in Kit, the owner presses
     Send), `send`, or `off`.
   - **It prints only counts and release names**, never an address and never the key.
   - One commit.
5. **Tests:** `node --test tools/release-mail.test.mjs` runs on made-up releases and a fake Kit API.
   - The Markdown conversion and the subject.
   - The tag for each repo.
   - Drafts, pre-releases and releases before the start date are skipped.
   - The never-twice marker.
   - `off` sends nothing, and `--dry-run` prints the email instead of calling Kit.
6. **Check and hand over:**
   - `dk check` and `dk shots` on every page.
   - A subscribe test on the live site, a `workflow_dispatch` test in draft mode, and one send to a test address.
   - The owner's clicks in Kit and GitHub, written step by step.

## How it stays safe
| What could go wrong | What stops it |
|---|---|
| Someone breaks into Vidur's server through this | Nothing of this task runs there and no port opens there |
| Someone steals data from the website | The site is plain files on GitHub, with no database and no secret |
| The Kit key leaks from a repo | It is in no file; it is held only in the `kit` environment and handed only to `main` |
| A stranger's pull request runs code with the key | The workflow never starts on pull requests |
| A package or outside action is swapped for a bad one | There are no packages; GitHub's checkout is pinned to a commit |
| Subscribers' addresses leak through logs | The script prints counts only |
| A bot signs up other people | Double opt-in: nobody gets release emails without clicking the confirmation |
| A wrong email reaches everyone | Draft mode first, the never-twice marker, and the start date |
| An account is taken over | Two-factor login on GitHub, Kit and Cloudflare |
| The key leaks anyway | Delete it in Kit, make a new one, and paste it into the environment (two minutes) |

## Docs to update
- The site's README: a "Release emails" section on how it works, the two variables, where the key lives, how to stop
  it, and how to turn the hourly clock back on if GitHub ever pauses it.
- HQ: this task's Result, then the shared list, HANDOVER.md and the memory note `vishwakarma-hq.md`.

## Cost and risk
- **Money:** ₹0. Kit is free up to 10,000 subscribers, GitHub Actions is free for public repos, and the domain comes
  free from SH-003.
- **Time:** one window, plus the owner's 20 minutes in Kit and GitHub.

What could go wrong:
- **Kit changes its free plan.** Use Brevo (its free plan has an API), and export the list from Kit.
- **GitHub pauses the hourly clock after 60 quiet days.** Keep it alive as Step 0 finds. Otherwise GitHub shows a
  notice, and the owner turns it back on with one click (the README says how).
- **A release waits up to an hour** before its email goes out. That is fine for release news.

## Changes while building
(Empty until building.)
