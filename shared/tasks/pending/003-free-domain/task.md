# SH-003: A free domain for Vishwakarma (for the website and the email sender)

- **Status:** approved; your clicks come first (see [steps.md](steps.md)), then EU.org's review, then one window for the site
- **Project:** shared. It touches the website (the `vishwakarma` repo from SH-001) and gives SH-002 its sender
  address.
- **Kind:** feature (setup)
- **Size:** small. About 20 minutes of your clicks, then EU.org's review (its page says "a few days"), then one short
  window for the site.
- **Asked:** 18 Dec 2026, a message in the chat
- **Approved:** 18 Dec 2026, "yes, approve SH-003, write the steps"
- **Spec:** [spec.md](spec.md)
- **Your steps:** [steps.md](steps.md)

## What you want
In your words (18 Dec 2026): "at.vishwakarma.com if it is free", and "I want it to be fully free. I don't want to pay
a single penny for that."

## Why not at.vishwakarma.com
`vishwakarma.com` belongs to someone else. It was registered in 1999, it is active until 2027, and `at.vishwakarma.com`
is already their live website. Only the owner of a domain can make names under it, so it cannot be ours.

## What I suggest (say yes, or change any line)
1. **Ask EU.org for `vishwakarma.eu.org`.** EU.org is a non-profit that gives domains for free. No card is needed.
   A person reviews each request; its page says this "can take a few days". On 18 Dec 2026 nobody held the name. If
   EU.org asks for a name one level down, we take the closest one it offers.
2. **Its address book (DNS) on Cloudflare's free plan.** It needs no card. EU.org wants working nameservers before
   you apply, but Cloudflare usually refuses a name that EU.org has not approved yet. So the request may use
   Hurricane Electric's free DNS (no card) as a stand-in, and the name moves to Cloudflare after the yes. (Changed
   18 Dec 2026, after approval: this is *how*, not *what*.)
3. **Email forwarding with Cloudflare Email Routing (free):** `releases@` and `hello@` the domain go to your Gmail.
   Kit needs this for SH-002. It forwards only; there is no inbox to look after.
4. **The website moves to `https://vishwakarma.eu.org/`.** GitHub Pages serves our own domain with a free lock
   (https), and the old `allthingsaman.github.io/vishwakarma` address sends visitors to the new one by itself.
5. **Until EU.org says yes,** the site goes online at `allthingsaman.github.io/vishwakarma/` as planned (SH-001).
   Only SH-002 waits.
6. **The second free choice:** if EU.org says no, or takes more than a month, ask is-a.dev for
   `vishwakarma.is-a.dev`. It is free for non-commercial software projects, but it gives less control over the
   address book. Before asking, the builder checks that Kit's records and the forward can work there.

## How it stays safe
- Two-factor login on Cloudflare, and on EU.org's and Hurricane Electric's accounts where they offer it.
- **The domain is verified in your GitHub account**, so no other GitHub user can point our name at their own site.
- The lock is forced on (https only), and only the records we need exist. DNSSEC is turned on if EU.org accepts it;
  it stops anyone faking our address book.
- No server and no inbox of ours: the website is plain files on GitHub, and mail is only forwarded.

## Done when
- `https://vishwakarma.eu.org/` opens the site with the lock, and the github.io address sends you there.
- An email to the `releases` address on the new domain arrives in your Gmail.
- The site's share links, sitemap and 404 page use the new address, and DesignKaro's `shots` on the new address give
  0 FAIL.
- It cost ₹0, and no card was added anywhere.

## The way back
Remove the domain in the repo's Pages settings and delete the `CNAME` file: the site is back at the github.io address.
The domain stays yours, unused.

## Not in this task
- **Any paid domain:** never (the ₹0 rule).
- **A mailbox on the domain:** only forwarding.
- **Release emails:** that is SH-002, which waits for this task.

## Result
(Filled when done.)
