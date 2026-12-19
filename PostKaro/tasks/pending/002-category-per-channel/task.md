# PK-002: A YouTube category for each channel

- **Status:** building
- **Project:** PostKaro
- **Kind:** feature
- **Size:** one window (small: about an hour of building)
- **Asked:** 19 Dec 2026, in a PostKaro window, while he looked at the Accounts page
- **Approved:** 19 Dec 2026, in the same PostKaro window: "yes, build it"
- **Spec:** [spec.md](spec.md)

## What you want
PostKaro posts to several YouTube channels, but it has one "YouTube category" for all of them, set to
Entertainment.
Each channel should get its own category:

- His gaming channel (Gaming Things) gets **Gaming**.
- ALL THINGS and Anime Things stay on **Entertainment**, which fits anything.
- Any other channel follows the default category, as today.

In his words: "gaming is the best category which defines it ... by default we cannot put any random category for
all three of my channel. Entertainment is, I think, good for all things and anime things, as anything can be
entertainment."

## Why
Every Short PostKaro has put on his gaming channel so far went up as Entertainment, because that is the one
category PostKaro has.
YouTube uses the category to describe the video, and Gaming is the true one for that channel.

## Done when
- On the Accounts page, the YouTube category setting keeps its default and adds one line per connected YouTube
  channel, each with its own category or "Same as default".
- A new clip uploaded to a channel set to Gaming goes up with YouTube's Gaming category; a clip for a channel left on
  "Same as default" goes up with the default, exactly as today.
- The same holds for long videos (from EditKaro), which use the same upload.
- In his own PostKaro, Gaming Things is set to Gaming and the others stay on Entertainment.
- PostKaro's tests pass, with a new test for the category each channel gets.

## The way back
Set every channel to "Same as default" on the Accounts page.
PostKaro then uses one category for all channels, exactly as in 0.19.1.

## Not in this task
- **Videos already on YouTube keep Entertainment.** PostKaro will not change live videos.
  He can change them all at once himself in YouTube Studio: Content, tick the videos, Edit, Category.
  That takes a minute, and it uses none of PostKaro's daily YouTube allowance.
- **The game's name** (the "Game title" box in YouTube Studio) cannot be set through YouTube's API, so PostKaro
  cannot fill it.
- **A category for one clip only** (for example a film clip on the gaming channel) is not part of this.
  It can be a later task if he needs it.
- Instagram and Facebook have no category for each post, so nothing changes there.

## Result
