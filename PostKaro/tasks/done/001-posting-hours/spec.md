# Spec PK-001: Posting hours (no uploads at night)

- **Written:** 19 Dec 2026
- **Research last checked:** 19 Dec 2026
- **Code:** the PostKaro repo, built on `develop` (made from `main` at 0.18.2)

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked":
   libraries, models, APIs, the platforms' own changes.
2. Check that the facts below still hold: versions, limits, prices, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
- No library is needed: this is date arithmetic with Python's own `zoneinfo`, which PostKaro already uses.
- The name: schedulers use names like "time slots", "posting schedule" or "quiet hours" (quiet hours are the
  hours *not* to send). "Posting hours" says the same thing the positive way, like a shop's opening hours, in plain
  words. Looked at 19 Dec 2026 in the help pages of a few schedulers (not named here).
- When Indian audiences watch: guides from 2026 agree that evenings are the peak, about 7 PM to 9 PM for Reels and
  7 PM to 10 PM for Shorts on weekdays, with a smaller peak around midday
  ([one guide](https://www.wscubetech.com/blog/best-time-to-post-on-youtube/),
  [another](https://www.wscubetech.com/blog/instagram-post-time/)). They are general guides, not the owner's own
  numbers. An end at 9 PM cuts off the last part of that peak; the owner can pick 10 PM or later.

### The code today
- `postkaro/planner.py`, `spread()`: "Spread over" divides the minutes evenly between the clips, and "One every"
  uses the gap as it is. Both count every minute of the day.
- `postkaro/server.py`, `spread()`: the API `POST /api/batch/{id}/spread` takes `{minutes}` or `{every}`, both in
  minutes; the page turns "days" into 1,440 minutes.
- `postkaro/hold.py`: `every_times()` (Retry's "One every") and `new_times()` (Resume's "Move them", which keeps
  the old gaps) also count every minute.
- `planner.day_times()`: "Plan for me" adds extra times 3 hours after the last usual time, up to 23:00.
- `web/app.js`: `whenRow()`, `whenGap()`, `afterLast()` and `whenSays()` draw the When row and say what will
  happen; `sendOn()` draws the Resume and Retry window; `accountsPage()` has the settings.

### The evidence
His message of 19 Dec 2026 (in the chat): clips spread over days go live at night, when nobody in India watches.

## The plan
1. **The setting** (`settings.py`): `posting_hours: {on: false, from: "09:00", to: "21:00"}`. The server refuses
   a time that is not HH:MM, and the same start and end. An end before the start means the hours run past
   midnight (for example 10:00 to 01:00).
2. **Posting time** (`planner.py`): `hours(s)` gives the window as (start minute of the day, length) or None.
   `advance(t, minutes, hours)` moves forward by that many minutes of posting time: a time outside the window first
   moves to the next start, and the clock stops at night. The window's end belongs to the night, so a clip that
   would land exactly at 21:00 goes at 9:00 the next day. `between(a, b, hours)` counts the posting minutes from a
   to b. The window is worked out on the local clock of the owner's time zone.
3. **Spread over and One every**: `spread()` takes `hours`. Each clip's time is `advance(start or now, gap × k)`.
   Without a start, the first clip goes when Schedule is pressed only if that is inside the window; otherwise it
   gets the next start. A "day" is one window: the API takes `{days}` and `{every_days}` as well, and turns them
   into days × the window's length (1,440 minutes with the setting off). The answer's `first` is the first clip's
   real time.
4. **Retry and Resume**: `every_times()` uses the same steps. "Move them" keeps the posting-time gaps between
   the posts (`between`), so a moved series stays inside the window.
5. **Plan for me**: its extra times (3 hours apart) stop at the window's end. The usual times stay as typed.
6. **The page**: the Accounts page gets a "Posting hours" row (a switch, from and to). The same arithmetic in
   `app.js` on the page's local times, so the When line, "After my last post", and the Resume and Retry window show
   the real first and last times. The When line says the night is skipped and names the hours.
7. **Version 0.19.0**, the README's settings table, `BE-SMART-USER.md` and `docs/how-it-works.md`.

## Tests
- Unit tests in `tests/test_postkaro.py` (made-up times only):
  6 clips over 3 days from 9:00 with 9:00 to 21:00 give 9:00 and 15:00 on three days; "One every 1 day";
  a start at night and Schedule at night move to the morning; a window past midnight; `between` against
  `advance`; the setting off gives the old times; Retry and Resume keep inside the window; "Plan for me" stops
  its extra times at the end; the API's `{days}` and `{every_days}`; the settings check.
- The page: a headless browser on a copy of the app (another home folder and port), with the setting on, to see
  the When line and the Accounts row.

## Docs to update
`README.md` (settings table), `BE-SMART-USER.md` (when to use it), `docs/how-it-works.md` (the planner),
`postkaro/__init__.py` (0.19.0).

## Cost and risk
- About one window. No heavy jobs.
- Risk: the page's preview and the server disagree. Both use the same rule (start of window inside, end outside),
  and the server's times are the ones saved; the toast after "Fill in times" shows the server's.
- Risk: summer time in other time zones. The window follows the local clock; a window that spans the change hour
  is off by one hour on that one day. India has no summer time.

## Changes while building
- Step 0 was done the same day the spec was written (19 Dec 2026): nothing newer was needed, because this is plain
  date arithmetic.
- The line under the When choices says "one every day" (or "every 2 days") when the gap is whole posting days, and
  "one every 6 h of posting hours, 2 a day" otherwise. The first try showed "one every 12 h of posting hours" for
  "One every 1 day", which read wrong.
- The Resume and Retry window says "Nights skipped: only 09:00 to 21:00." under its choices.
- The Accounts row keeps From and To on one line on a phone.
