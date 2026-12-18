# SH-002: Release emails (subscribe on the website, get an email when a tool has a new release)

- **Status:** approved; it builds after SH-003, because Kit sends only from a domain of our own
- **Project:** all six. The form lives on the Vishwakarma website (the `vishwakarma` repo from SH-001). The sending is
  one small workflow in that same repo. It reads the tools' public release lists, so no tool repo changes. Tulika AI
  (on hold) gets a "tell me when it opens" box.
- **Kind:** feature
- **Size:** one window
- **Asked:** 18 Dec 2026, a message in the chat
- **Approved:** 18 Dec 2026, "yes, approve SH-002"
- **Choices:** 18 Dec 2026, "go with GitHub Pages and Kit"
- **Needs first:** [SH-003](../003-free-domain/task.md), the free domain
- **Spec:** [spec.md](spec.md) (version 2, 18 Dec 2026)

## What you want
In your words (18 Dec 2026):
- "I have some of the features like a subscribe button. So if anyone has subscribed us, if any of the product has a
  new release, they get email."
- "I want it to be fully free. I don't want to pay a single penny for that."
- "Make a plan which is safe. No one could breach our data and took our credential and env, and also the plan should
  be fully free because I don't want to invest anything initially in that."

## What was decided
1. **Kit's free plan keeps the list and sends the emails** (up to 10,000 subscribers, no limit on emails). It costs ₹0.
2. **One short form:** an email address, and a tick box for each tool. On Home every box is ticked; on a tool's page,
   that tool's box is ticked. Then one button, "Get release emails".
3. **A confirmation email first** (double opt-in), so nobody can sign someone else up. Every email has a one-click
   unsubscribe link.
4. **Where the form sits:** in the footer of every page, and as one line under "Get it" on each tool's page.
5. **The email goes out by itself** after you publish a release on GitHub, within about an hour. It carries the
   release's title and notes, how to update, and links to the tool's page and the release. It goes only to people
   who ticked that tool.
6. **A safe start:** at first, each email is made as a draft in Kit and you press Send. When you are happy, one switch
   makes it fully automatic. Another switch stops it.
7. **A short privacy page:** what is kept (the address and the ticked tools), what it is for (release emails only),
   that it is never shared or sold, and where it is kept (Kit).
8. **The sender address is on our own free domain** (from SH-003), for example `releases@` that domain, forwarded to
   your Gmail. Kit's help page says "Free addresses like @gmail.com … won't work".
9. **Nothing runs on Vidur's server.**

## How it stays safe
- **Vidur's server is not touched.** Nothing in this task runs there, and no port is opened there. Its logins and
  settings are out of reach of everything in this task.
- **The website has nothing to steal.** GitHub serves plain files: there is no server of ours, no database and no
  secret. Two IDs sit in the page by design: the contact form's key and Kit's form ID. They can only add a message or
  a sign-up; they can never read anything.
- **One secret, in one place.** The Kit key lives in a GitHub "environment" in the `vishwakarma` repo, which hands it
  only to the workflow running from `main`. It is in no file, no tool repo, no server and not on the laptop.
- **Only two things start the workflow:** its hourly clock and you, by hand. Pull requests from strangers can never
  start it, so they can never reach the key.
- **No outside code.** It uses no npm packages, and only GitHub's own checkout step, pinned to an exact version. Its
  GitHub token can read and nothing more (plus keeping its own clock switched on).
- **Addresses stay in Kit.** The workflow prints counts only, never an address.
- **Two-factor login** on GitHub, Kit and Cloudflare (free).
- **If the key ever leaks:** delete it in Kit and make a new one, which takes two minutes. The old key stops at once.

## What you will do (once, about 20 minutes, after SH-003)
- Make a free Kit account and turn on its two-factor login.
- Add the sender address and open Kit's confirmation email. It reaches your Gmail through the forward from SH-003.
- Verify the domain in Kit: copy Kit's records into Cloudflare (the builder writes each one).
- Make a Kit API key and paste it as the secret `KIT_API_KEY` in the `kit` environment of the `vishwakarma` repo
  (Settings, then Environments). The key never goes into any file.

## Done when
- A test address subscribes on the live site, gets the confirmation email, confirms, and appears in Kit with the tools
  it ticked.
- A test run of the workflow (by hand, from GitHub's Actions tab) makes a draft email in Kit. The draft has the right
  title, notes and links, and it is set to go only to that tool's subscribers. In send mode, it arrives in the test
  inbox, from our domain, not in spam.
- The unsubscribe link in that email works in one click.
- A second run sends nothing again, and releases from before the start date are never sent.
- A run from any branch other than `main` cannot get the key.
- The form works with JavaScript off (a plain form post to Kit).
- DesignKaro's `check` and `shots` give 0 FAIL on every page. The workflow's own tests pass, and the key scan before
  each push finds nothing.
- It costs ₹0: no card is added anywhere.

## The way back
- **Stop the emails:** set the repo variable `RELEASE_MAIL` to `off`, or turn the workflow off in the Actions tab.
- **Remove the form:** go back to the site commit before it. The subscribers stay in Kit. Export them before you ever
  close the account.

## Not in this task
- **Any paid domain or paid plan.** The ₹0 rule stands.
- **Anything on Vidur's server.**
- **A general newsletter:** this task sends releases only.
- **Telegram or WhatsApp announcements:** Vidur could do these later, as a VD task.
- **Tulika AI's release emails:** when Tulika has a public repo with releases, it is one more line in the workflow's
  list.

## Result
(Filled when done.)
