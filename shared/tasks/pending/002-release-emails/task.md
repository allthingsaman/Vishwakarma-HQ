# SH-002: Release emails (subscribe on the website, get an email when a tool has a new release)

- **Status:** approved; where the list and the site run is an open question (below)
- **Project:** all six. The form lives on the Vishwakarma website (the `vishwakarma` repo from SH-001). The sending is
  one small workflow, kept in that repo and called from each tool that publishes releases on GitHub: ClipKaro,
  PostKaro, EditKaro, DesignKaro and Vidur (its public repo). Tulika AI (on hold) gets a "tell me when it opens" box.
- **Kind:** feature
- **Size:** one window (the form, the privacy page and the sending workflow), then one short commit in each tool repo
- **Asked:** 18 Dec 2026, a message in the chat
- **Approved:** 18 Dec 2026, "yes, approve SH-002"
- **Spec:** [spec.md](spec.md)

## What you want
In your words (18 Dec 2026): "I have some of the features like a subscribe button. So if anyone has subscribed us,
if any of the product has a new release, they get email."

## What I suggest (say yes, or change any line)
1. **A free email service keeps the list and sends the emails:** Kit, on its free plan (up to 10,000 subscribers,
   no limit on emails). Nothing to pay. The spec says why, and what to use if its free plan changes.
2. **One short form:** an email address, and a tick box for each tool. On Home every box is ticked; on a tool's page,
   that tool's box is ticked. Then one button, "Get release emails".
3. **A confirmation email first** (double opt-in), so nobody can sign someone else up. Every email has a one-click
   unsubscribe link.
4. **Where the form sits:** in the footer of every page, and as one line under "Get it" on each tool's page.
5. **The email goes out by itself** when you publish a release on GitHub. It carries the release's title and notes,
   how to update, and links to the tool's page and the release. It goes only to people who ticked that tool.
6. **A safe start:** at first, the email is made as a draft in Kit and you press Send. When you are happy with how it
   looks, one switch makes it fully automatic. Another switch stops it.
7. **A short privacy page:** what is kept (the address and the ticked tools), what it is for (release emails only),
   that it is never shared or sold, and where it is kept (Kit).

## What you will do (once, about 15 minutes)
- Make a free Kit account and confirm your sender address. The builder writes every click for you.
- Make an API key in Kit. Paste it as a secret named `KIT_API_KEY` in the GitHub settings of the five tool repos
  (Settings, then Secrets and variables, then Actions). The key never goes into any file.
- Merge each repo's `develop` into `main` as usual. A tool's emails start with its first release after that.

## Open question (18 Dec 2026)
With his yes he asked whether the website and the whole email setup (the list and the sending) could run on the
same free server as Vidur, with a domain of its own. The options are in the chat of 18 Dec 2026. If he picks his
own server, the list moves from Kit to that server: that changes *what* is built, so the spec gets a new version
and his yes before building. Either way this task builds after SH-001 is online.

## Why
Five of the six tools publish releases on GitHub, some every few days. Someone who finds a tool on the website today
hears about the next version only by watching GitHub, and most creators do not use GitHub.

## Done when
- A test address subscribes on the live site. It gets the confirmation email, confirms, and appears in Kit with the
  tools it ticked.
- A test run of the workflow (by hand, from GitHub's Actions tab) makes a draft email in Kit. The draft has the right
  title, notes and links, and it is set to go only to that tool's subscribers. In send mode, it arrives in the test
  inbox.
- The unsubscribe link in that email works in one click.
- The form works with JavaScript off (a plain form post to Kit).
- DesignKaro's `check` and `shots` give 0 FAIL on every page.
- The workflow's own tests pass, and the key scan before each push finds nothing.

## The way back
- **Stop the emails:** set the repo variable `RELEASE_MAIL` to `off` in a tool's GitHub settings. Deleting the small
  workflow file also stops them.
- **Remove the form:** go back to the site commit before it. The subscribers stay in Kit. Export them before you ever
  close the account.

## Not in this task
- **A custom domain for the emails:** emails sent from your own domain land in the inbox more often, but a domain costs
  money. That is your call, later.
- **A general newsletter:** this task sends releases only.
- **Telegram or WhatsApp announcements:** Vidur could do these later, as a VD task.
- **Tulika AI's release emails:** when Tulika has releases, its repo gets the same small workflow.

## Result
(Filled when done.)
