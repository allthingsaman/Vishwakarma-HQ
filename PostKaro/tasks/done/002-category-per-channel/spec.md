# Spec PK-002: A YouTube category for each channel

- **Written:** 19 Dec 2026
- **Research last checked:** 19 Dec 2026
- **Code:** the PostKaro repo, built on `develop` (at 0.19.1, `c670bbd`)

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
- YouTube's upload call takes the category as `snippet.categoryId`; Gaming is `20` and Entertainment is `24`
  ([videos.insert](https://developers.google.com/youtube/data/reference/rest/v3/videos/insert)).
  The list of categories a video may use comes from `videoCategories.list` with a region; PostKaro's short list
  (`CATEGORIES` in `web/app.js`) already has Gaming.
- The game's name that YouTube Studio shows under the Gaming category has no field in the API: nobody has found
  a supported way to set it
  ([a question on it](https://stackoverflow.com/questions/56410208/set-a-videos-game-using-youtube-data-api), and
  no field for it in [videos.update](https://developers.google.com/youtube/data/reference/rest/v3/videos/update)).
  This is why it stays out of the task.
- Changing a video that is already up costs 50 units of the 10,000 a day each Google project gets
  ([quota costs](https://developers.google.com/youtube/v3/determine_quota_cost)).
  A whole channel's old Shorts would take PostKaro's YouTube allowance for one or more days. YouTube Studio's bulk
  edit changes the category of many videos at once and costs nothing, so the old videos are left to him.
- Instagram and Facebook have no category for each post in their posting APIs, so the task is YouTube only.

### The code today
- `postkaro/settings.py:23`: one setting, `youtube_category` (default `'24'`, Entertainment).
- `postkaro/platforms/youtube.py:245`, `upload()`: every upload sends `categoryId` from that one setting, whatever
  the `account` (the channel) is. The worker passes the post's channel in (`postkaro/worker.py:114`).
- `postkaro/platforms/youtube.py:308`, `update()`: a new title or time for a video already uploaded keeps the
  video's own category from YouTube. That is right, and it stays.
- `web/app.js:1520`: `CATEGORIES`; `:1624`: the "YouTube category" row in `accountsPage()`; `:1686`: the settings
  sent on Save.
- `postkaro/server.py:741`: `settings.save(body)`. It merges a dict setting key by key, so a channel cannot be
  removed from a dict once it is saved; the plan stores "Same as default" as an empty string instead.
- A channel's `account_id` is its YouTube channel id, and it stays the same when the channel is disconnected and
  connected again. `accounts.extra` is replaced on every reconnect, so the category must not live there.

### The evidence
- His PostKaro has five YouTube channels connected, and every Short on his gaming channel went up as
  Entertainment (his database: `~/.local/share/postkaro/postkaro.db`, tables `accounts` and `posts`; read-only).

## The plan
1. **Setting** (`postkaro/settings.py`): add `'youtube_categories': {}` to `DEFAULTS`, a map from a channel's
   `account_id` to a category id; an empty string or a missing channel means "Same as default". Add a helper
   `youtube_category(s, account_id)` that gives the channel's category, else `youtube_category`, else `'24'`.
2. **Upload** (`postkaro/platforms/youtube.py`, `upload()`): use that helper with `account['account_id']`.
   Nothing else in the upload changes. Long videos go through the same call, so they follow too.
3. **Settings check** (`postkaro/server.py`, the settings endpoint): keep only string category ids made of digits
   (or empty) in `youtube_categories`, so a bad value never reaches YouTube.
4. **Page** (`web/app.js`, `accountsPage()`): the "YouTube category" row keeps its dropdown, now labelled
   "Default", and with two or more YouTube channels connected it lists each channel by name with its own dropdown,
   whose first choice is "Same as default (Entertainment)" (the default's name, kept up to date when the default
   changes). The description says: "Each channel can have its own; the others use the default." Save sends
   `youtube_categories` with every listed channel. With one channel, the row looks as it does today.
5. **His own setting**, after the tests pass and with nothing uploading: set his gaming channel to Gaming through
   the page on his running PostKaro (or the settings API), and leave the others on "Same as default".
6. Version **0.20.0** (a new setting); CHANGELOG, README and docs as below.

One commit for steps 1 to 4 with the tests, one for the docs and version.

## Tests
- Unit tests in `tests/test_postkaro.py` (made-up channel ids):
  - an upload to a channel set to `'20'` sends `categoryId` `'20'`; a channel missing from the map, or set to `''`,
    sends the default; with no default saved it sends `'24'` (stub `youtube._build` and `_creds` as the other
    YouTube tests do, around line 2092);
  - the settings endpoint keeps a good map, drops a value that is not digits, and an empty string stays "Same as
    default";
  - `update()` still keeps the category YouTube already has.
- The check in a browser: on a copy of PostKaro (its own home folder and port, never the running app), with two
  made-up YouTube channels, set one to Gaming, save, reload the page, and see it kept, on a laptop screen and a
  phone screen.

## Docs to update
- PostKaro's `README.md` (the settings list), `BE-SMART-USER.md` (one line: set the gaming channel to Gaming, and
  how to change old videos in YouTube Studio), `docs/how-it-works.md` (the setting and the helper), CHANGELOG.
- This task's Result, then move it to `done/` and update [the PostKaro page](../../../README.md).

## Cost and risk
- About an hour in a fresh window; no heavy jobs.
- Risk: a channel id saved for a channel he later disconnects stays in the settings. That is harmless: it is used
  again if he connects the channel again.
- Risk: a post that was already uploaded and is waiting for its time keeps the category it went up with. Today he
  has none waiting on YouTube; the Result should say so if there are some by then.

## Changes while building
- Step 0, 19 Dec 2026: nothing newer to use. YouTube's `videoCategories.list` for India (regionCode IN) was asked
  through the API: the categories a video can take are Film & Animation, Autos & Vehicles, Music, Pets & Animals,
  Sports, Travel & Events, Gaming, People & Blogs, Comedy, Entertainment, News & Politics, Howto & Style, Education
  and Science & Technology. There is no combined one (the owner asked about "Gaming and Entertainment"), and
  "Anime/Animation" is listed but cannot be given to a video.
- `PUT /api/settings` also refuses a default category that is not a number, so a bad default never reaches YouTube.
- The page's code is `catRow()` in `web/app.js`, with `.cats` in `web/style.css` (two columns, one on a phone).
