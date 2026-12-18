# SH-003: your clicks to get `vishwakarma.eu.org`

Written 18 Dec 2026, for the owner. About 20 minutes now, then a wait for EU.org's yes.

**Three rules for every screen below:**
- Never add a card, and pick only the free plan. If a screen asks for money or a card, stop and tell Claude.
- Use your Gmail and a new, strong password for each account, kept in your password manager.
- Never paste a password, a two-factor code or a backup code into a chat with Claude.

## Part A: Cloudflare (5 minutes)
1. Open `dash.cloudflare.com/sign-up`. Sign up with your Gmail, then click the link in the email Cloudflare sends.
2. Turn on two-factor login: click the person icon (top right), then **My Profile**, then **Authentication**, then
   **Two-Factor Authentication**. Use an authenticator app, and keep the backup codes off this laptop (on paper, or in
   your password manager).
3. On the home page, click **Add a domain** (it may say "Add a site" or "Onboard a domain"). Type `vishwakarma.eu.org`,
   choose to enter the DNS records yourself, and pick the **Free** plan.
4. Now one of two things happens:
   - **Cloudflare goes on** and shows two nameservers ending in `.ns.cloudflare.com`. Write both down and skip Part B.
   - **Cloudflare says the name "is not a registered domain".** This is expected: EU.org has not said yes yet. Go to
     Part B. Your Cloudflare account is still needed later, so keep it.

## Part B: Hurricane Electric's free DNS (only if Cloudflare said no; 10 minutes)
This stands in for Cloudflare until EU.org says yes; afterwards the name moves to Cloudflare and this part is deleted.
1. Open `dns.he.net` and click **Register** (a free account). It asks for a username, your email and your name; no card.
2. Click the link in its email, then log in.
3. In the left menu, click **Add a new domain**, type `vishwakarma.eu.org`, and click **Add Domain!**
   - A warning that the domain is not delegated yet is normal.
   - If it refuses the name outright, stop and tell Claude.
4. Your nameservers are `ns1.he.net`, `ns2.he.net`, `ns3.he.net`, `ns4.he.net` and `ns5.he.net`.

## Part C: EU.org (10 minutes)
1. Open `nic.eu.org` and click **Create an account** (the link may say "Sign up" or "New account").
   - Give your real name and address: EU.org asks for real contact details.
   - If it offers to keep your details out of the public record ("private"), tick it.
   - Click the link in its email. It gives you a contact ID that ends in `-FREE`; note it.
2. Log in and click **New domain**.
   - Domain name: `vishwakarma.eu.org`
   - Holder: your own name (the contact ID from step 1).
   - Name servers: the two from Part A, or the five from Part B. Leave the IP address boxes empty.
3. Click **Submit**. EU.org checks the nameservers at once:
   - If it ends with a line like "No error, storing for validation", it worked. Note the request number it shows.
   - If it shows errors, take a screenshot and show it to Claude. Nothing is lost; you can try again.
4. Now wait for EU.org's email. Its page says the review "can take a few days"; sometimes it takes weeks.

## What to tell Claude
- Which DNS host you used (Cloudflare or Hurricane Electric) and the nameservers.
- The request number from EU.org.
- Later: EU.org's "accepted" email, or any email that asks for a different name.

## After EU.org says yes (Claude guides you then, about 15 minutes)
1. If Part B was used: add the site in Cloudflare, put Cloudflare's two nameservers in the domain at EU.org, and
   delete the domain at Hurricane Electric once Cloudflare says "Active".
2. The address book in Cloudflare: GitHub Pages' addresses, GitHub's check record and the safety records.
3. Email Routing: `releases` and `hello` on the domain forward to your Gmail.
4. The website moves to `https://vishwakarma.eu.org/` (one short window, and one setting in GitHub).

**Meanwhile:** the website can go online at its github.io address (SH-001) whenever you create the `vishwakarma` repo.
Nothing here waits for that, and nothing there waits for this.
