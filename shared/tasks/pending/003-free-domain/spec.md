# Spec SH-003: A free domain for Vishwakarma

- **Written:** 18 Dec 2026
- **Research last checked:** 18 Dec 2026
- **Code:** the site repo `vishwakarma` (local folder `Vishwakarma-Site`), on `develop`. Most of the task is the
  owner's clicks at EU.org, Cloudflare and GitHub.

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.
**His rule: ₹0.** No card anywhere, no paid plan, no paid domain.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold. Above all:
   - **EU.org:** it is still free, it accepts this kind of site, and where a name may sit (its `top-policy.html`
     page; its register page says "Try to avoid registration directly under EU.org"). Also whether it takes a DNSSEC
     record.
   - **Cloudflare:** its free plan (DNS and Email Routing) needs no card.
   - **GitHub Pages:** its current addresses for a domain of your own, and how to verify a domain.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (18 Dec 2026)
- **`vishwakarma.com` is not available.** The registry's public record shows it registered on 1999-04-09, active and
  expiring 2027-04-09. `at.vishwakarma.com` already points to its owner's website.
- **EU.org:** "The main goal of EU.org is to provide free subdomain registration to users or non-profit organizations
  who cannot afford the fees demanded by some NICs."
  - Approval: "This step requires human intervention and can take a few days."
  - Before applying: "Configure your nameserver(s) with the domain you are going to request."
  - Rules: follow Internet standards, and no spam or phishing. Small commercial sites are accepted only "as a very
    last resort". Vishwakarma is free, open-source tools, so it fits.
  - On 18 Dec 2026, `vishwakarma.eu.org` had no nameservers, so nobody held it.
  - Sources: [nic.eu.org](https://nic.eu.org/), [policy](https://nic.eu.org/policy.html),
    [register](https://nic.eu.org/register.html).
- **is-a.dev (the second choice):**
  - Root names are "for hosting developer portfolios & non-commercial projects that are affiliated with software
    development".
  - Its record types include A, CNAME, MX and TXT. NS records are refused for new users (names held under 30 days).
  - GitHub Pages is supported.
  - On 18 Dec 2026, `vishwakarma.is-a.dev` was not taken (no file for it in the register).
  - Sources: [register](https://github.com/is-a-dev/register), [FAQ](https://docs.is-a.dev/faq/).
- **Kit needs the forward:** the sender address must receive Kit's confirmation email. Source:
  [Kit](https://help.kit.com/en/articles/2502505-why-do-i-need-my-own-domain-to-send-email).
- **GitHub Pages:**
  - It serves a domain of your own with a free certificate, and the github.io address of a project site moves to it.
  - Verifying the domain in the account stops other users from taking it over.
  - Sources: [custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site),
    [verify a domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages).
- **Cloudflare:** free DNS and free Email Routing (forwarding only). Source:
  [Email Routing](https://developers.cloudflare.com/email-routing/).

### The code today
- The site is built for the address `https://allthingsaman.github.io/vishwakarma/`:
  - `BASE` in `tools/make-tool-pages.py` (line 12);
  - the canonical and share links in each page (3 or 4 per page);
  - `sitemap.xml` (8 addresses) and `robots.txt` (1);
  - `404.html`, whose 25 links start with `/vishwakarma/`, because GitHub serves it from any folder.
- On our own domain the site sits at the root, so `404.html`'s links become `/` and everything else takes the new
  base.

## The plan
1. **Cloudflare, with the owner:**
   - a free account with two-factor login;
   - "Add a site" `vishwakarma.eu.org` on the free plan;
   - note its two nameservers.
2. **EU.org, with the owner:**
   - an account with two-factor login if offered;
   - request the domain with Cloudflare's two nameservers;
   - wait for the review;
   - if it names another place for the domain, take the closest name and tell him.
3. **When approved, the address book in Cloudflare** (every record "DNS only", grey cloud, so GitHub can issue its
   certificate):
   - GitHub Pages' four A records and four AAAA records for the root, and `www` as a CNAME to
     `allthingsaman.github.io`;
   - the TXT record from the account's "Verified domains" page (Settings, Pages);
   - a CAA record that allows Let's Encrypt only;
   - DNSSEC on, with its DS record given to EU.org if EU.org takes one.
4. **Email Routing:**
   - turn it on and add his Gmail as the destination (he clicks the check email);
   - rules `releases@` and `hello@` to that Gmail;
   - test both.
5. **The site** (one commit):
   - a `CNAME` file containing `vishwakarma.eu.org`;
   - `BASE` set to the new address;
   - the canonical and share links, `sitemap.xml` and `robots.txt` updated;
   - `404.html`'s `/vishwakarma/` links changed to `/`;
   - the tool pages run again.

   Push `develop`; he merges into `main`.
6. **GitHub Pages:** set the domain in the repo's Pages settings and tick "Enforce HTTPS" once the certificate is
   there.
7. **Check:**
   - `curl -I` on both addresses (the github.io one should redirect);
   - `dk shots` on the new address with `--returning`;
   - every link on every page.

## Tests
- `python3 tools/make-tool-pages.py`, then search the site for `allthingsaman.github.io/vishwakarma`: nothing is left.
- `dk check` and `dk shots` on the new address: 0 FAIL.
- An email from another account to `releases@` and to `hello@` the domain arrives in his Gmail.

## Docs to update
- The site's README (the address, and the 404 note).
- SH-001's task (the address it lives at now), HANDOVER.md, Vishwakarma-HQ's front page link, the memory note
  `vishwakarma-hq.md`.

## Cost and risk
- **Money:** ₹0.
- **Time:** about 20 minutes of his clicks, then EU.org's wait, then under an hour for the site.

What could go wrong:
- **EU.org's review takes long or says no.** The site keeps its github.io address meanwhile. Then try is-a.dev (task
  point 6).
- **A record is mistyped.** Everything is undone by removing the domain in the Pages settings.

## Changes while building
(Empty until building.)
