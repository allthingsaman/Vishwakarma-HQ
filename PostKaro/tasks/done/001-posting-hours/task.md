# PK-001: Posting hours (no uploads at night)

- **Status:** done (19 Dec 2026)
- **Project:** PostKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 19 Dec 2026, in a PostKaro window
- **Approved:** 19 Dec 2026, in the same message: "let's build this feature"
- **Spec:** [spec.md](spec.md)

## What you want
A setting where the owner picks the hours of the day in which PostKaro may post, for example 9 AM to 9 PM.
When he spreads a video's clips over some days, the night does not count:

- "Spread over 3 days" with 9 AM to 9 PM means three stretches of 12 hours, so 36 hours in all, not 72.
- 6 clips over those 3 days go 6 hours apart: 2 clips a day, and none at night.
- Another owner may pick other hours, for example 7 AM to 9 PM, and the sums follow those hours.

In his words: "I don't want to upload at night because in India people sleep at night, so there is no audience to
watch that video at the launch time."

## Why
He wants to spread the clips of some videos over 3 or 5 days.
Today "Spread over" and "One every" count every hour of the day, so some clips go live in the middle of the night,
when his audience is asleep.

## Done when
- The Accounts page has a **Posting hours** setting: a switch, a start time and an end time.
- With it on (9:00 to 21:00), "Spread over 3 days" for 6 clips starting at 9:00 gives 9:00 and 15:00 on each of
  the three days.
- With it on, "One every 1 day" means once each posting day, and "hours" count only the hours inside the window.
- A start time at night, or pressing Schedule at night, moves the first clip to the next morning's start.
- The line under the choices on the video page shows the real first and last times before anything is pressed.
- Retry's "One every" and Resume's "Move them" keep their posts inside the posting hours too.
- PostKaro's tests pass, with new tests for all of the above.

## The way back
Switch **Posting hours** off on the Accounts page: every hour counts again, exactly as in 0.18.2.
It is off by default, so nothing changes until he switches it on.

## Not in this task
- **Catch up** and **"Post it when the computer is back on"** still send missed posts at any hour.
  They make up for a laptop that was off, and holding them for the morning would be a separate change.
- Times he types himself, and his usual times for "Plan for me", stay exactly as he typed them.
  PostKaro only stops making up times outside his posting hours.

## Result
Done on 19 Dec 2026 as **PostKaro 0.19.0**, commit `43c3edd` on PostKaro's `develop` branch (pushed to GitHub's
`develop`; the owner merges it into `main`).

- His example works exactly as asked: 6 clips over 3 days with 9:00 to 21:00 go at 9:00 and 15:00 on each day.
- All 133 tests pass, 10 of them new.
- The page's arithmetic matches the server's on 114 cases.
- It was checked in a headless browser on a copy of PostKaro (its own folder and port): the When line, Fill in
  times, and saving the setting on the Accounts page, on a laptop screen and a phone screen.
- His running PostKaro was restarted on 0.19.0 at 11:39 IST, with nothing uploading.
- **Posting hours is off until he switches it on** (Accounts, Posting defaults).

Different from the spec: the line under the choices says "one every day" (not "12 h") when the gap is whole
posting days, and the Resume and Retry window says the nights are skipped.

What to watch: his first real spread with the setting on.

### Follow-up: 0.19.1 (19 Dec 2026, his words in the same PostKaro window)
- He decided that **Catch up stays as it is**: "ketchup should not wait for morning. They can be go at any hours."
- He asked for a warning on times he picks himself: "you would show a warning that this time is out of your posting
  hours ... but that clip will go on their time chosen by the user."
- Done as **PostKaro 0.19.1**, commit `c670bbd` on PostKaro's `develop` branch (pushed).
- A time typed by hand outside the posting hours keeps its time. The page says "Outside your posting hours
  (09:00 to 21:00), but it goes at this time" under the clip's time box, and in Pick a new time for a missed post.
- The Schedule window names those clips once and marks their times in the list.
- All 133 tests pass. The warning's rule matches the posting-hours arithmetic on 2,472 cases.
- It was checked in a headless browser on a copy, on a laptop screen and a phone screen.
