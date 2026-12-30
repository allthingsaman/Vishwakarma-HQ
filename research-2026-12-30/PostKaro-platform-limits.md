# PostKaro: platform limits (researched 30 December 2026)

Marks: **[read]** = I read the code or opened the page. **[search]** = only a search result summary. **[my view]** = my own judgement.
Web pages were read through a fetch tool that summarises them. Check exact wording before building on a quote.

## 5-line summary

1. Instagram: no official meaning for 1363008 was found. One likely local cause of big files: the "lighter copy" is not light for long clips. [read + my view]
2. Facebook: Reels have a documented cap of 30 API posts in 24 hours. PostKaro does not count or warn for it. [read]
3. YouTube: 100 uploads a day per Google project is right. The per-channel cap is a separate, unpublished number. [read]
4. Links: Meta is limiting many Pages to 2 link posts a month. PostKaro puts a YouTube link in Facebook captions by default. This is the most urgent item. [read + search]
5. Login: Instagram's 60-day login needs a click on Reconnect before it ends (PostKaro shows the date). Live mode needs no review for your own accounts. [read]

## (a) Instagram error 1363008

### What PostKaro does today
- Uses the **resumable upload** to `rupload.facebook.com`. It does not give Meta a public video URL. [read] (`postkaro/platforms/meta.py`)
- Creates the container with `media_type=REELS`, `upload_type=resumable`. Sends the file in 4 MB pieces. [read]
- A clip over 20 MB goes as a copy: H.264, 2.5 to 5 Mbps, AAC 128k, `+faststart`, same frame rate, width at most 1080. The target is 16 MB. [read] (`postkaro/igcopy.py`)
- Retries after 1, 2, 5, 15, 30, 60 and 120 minutes. Each retry is a new upload. [read] (`postkaro/worker.py`)
- Checks the container `status_code` before `media_publish`. [read]
- Your own tests (in the code and `docs/connect-accounts.md`): failures end near 32 seconds. They are far worse at 1 pm, 5 pm and 10 pm IST. [read]

### What the platform's docs say
- [Error codes](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/error-codes/): **1363008 is not listed.** 2207001 = server error, try again. 2207053 = unknown upload error, make a new container. 2207020 = expired, make a new container. 2207032 = create failed, re-create. 2207051 = action looks like spam. 2207042 = daily limit. Page has no date. [read]
- [IG User Media](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media), examples on v27.0: MP4 or MOV, moov at the front, **no edit lists**, H.264 or HEVC, closed GOP, 4:2:0, 23 to 60 fps, video at most 25 Mbps, AAC at most 48 kHz, at most 300 MB, 3 s to 15 min. No page date. [read]
- [Content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/): resumable upload needs Facebook Login (PostKaro uses it). Container lives 24 hours. Poll status once a minute, up to 5 minutes. 100 API posts in 24 hours. [read]
- v27.0 is the latest Graph API, from 4 November 2026 ([changelog](https://developers.facebook.com/docs/graph-api/changelog/)). PostKaro is already on it. [read]
- One other developer's GitHub note links 1363008 to FILE_NOT_FOUND, with a dead staging URL. It is not an official meaning. ([issue](https://github.com/extrafox/agentic-studio-tools/issues/16); the page gave 404 when opened) [search]

### What would likely help (ranked)
1. **Make the copy small for long clips too.** The 2.5 Mbps floor wins over the 16 MB target after about 49 seconds. A 90 s clip becomes about 30 MB. A 180 s clip becomes about 59 MB. Your tests say 56 MB always failed. [read for the code; my view for the sizes]
   - Idea: lower the floor to about 1.2 to 1.5 Mbps for long clips, or scale them to 720x1280.
   - First test: take one long clip that failed. Make a 16 MB copy by hand. Look at it on a phone. Post that one clip.
2. **Do not upload at busy hours.** The container lives 24 hours. PostKaro already uploads up to 23 hours early. Make it prefer a quiet window (your data: 8 to 10 am IST) and publish later. [my view]
   - First test: count first-try failures by upload hour in the PostKaro log.
3. **Try HEVC for the copy.** The spec allows it. It may give the same look at fewer bytes. [my view]
   - First test: one clip, H.264 copy against HEVC copy, same hour. Needs a phone check.
4. **Add `-use_editlist 0` and `-ar 48000` to the copy.** The spec says no edit lists. This is spec cleanup. It is not a proven fix for 1363008. [my view]
   - First test: run `ffprobe -v trace` on one copy and look for `elst`.
5. **Handle other subcodes better.** [read code; my view]
   - 2207051 comes with code 4. PostKaro treats code 4 as "busy" and retries after 1, 5 and 15 minutes. It should wait, like the spam guard.
   - 2207001 and 2207032 come with code -1. PostKaro does not retry code -1 unless Meta marks it "transient". It should retry them.
   - 2207020 (code -2) should start a new upload.
   - First test: a unit test that feeds `_err` each of these.

### Could not check
- The official meaning of 1363008.
- Whether a lower bitrate hurts the look after Instagram's own re-encode.
- Your current failure rate. I did not read your database or logs.

## (b) Facebook limits and the spam guard

### What PostKaro does today
- Code 368 or "limit how often" makes the account wait 1 hour, then try again. [read] (`postkaro/platforms/meta.py`, `postkaro/worker.py`)
- Warns before a batch passes Instagram's 100 or YouTube's 100. **There is no Facebook number.** [read] (`postkaro/server.py`)
- Scheduled Facebook Reels are uploaded at once, however far ahead. A big batch goes up in one burst. [read] (`worker.py`, `meta.py`)

### What the platform's docs say
- [Reels publishing](https://developers.facebook.com/docs/video-api/guides/reels-publishing), v27.0 examples, no date: **"30 API-published posts within a 24-hour moving period"**, on `POST /{page_id}/video_reels`. Meta says apps should enforce it too. [read]
- [Rate limiting](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/): codes 4, 32 and 613 are throttles. A usage header gives `estimated_time_to_regain_access` in minutes. 368 is not mentioned there. [read]
- [Page integrity](https://developers.facebook.com/documentation/pages-api/integrity-webhook): `GET /{page_id}/page_status` with a Page token shows restrictions such as `page_publish`, with an `expiration_time`. It needs the `pages_manage_metadata` permission. The page spells the path two ways (`page_status`, `pages_status`). No date. [read]
- No official length for a 368 block was found. [search]

### What would likely help (ranked)
1. **Count Facebook Reels in a rolling 24 hours. Stop at 25 to 30.** Hold the rest as "waiting". Warn in "Spread over". [my view]
   - First test: from the PostKaro database, count the most Reels sent in any 24 hours before past pauses.
2. **Space the uploads.** Do not send a whole batch at once. For example, one every 10 to 20 minutes. [my view]
   - First test: the next batch of 10 with a gap. See if the guard fires.
3. **Back off longer each time.** 1 hour, then 3, then 6, then 24. Trying every hour may keep the block alive. [my view]
4. **Read `page_status` when 368 comes.** Show the real end time. [my view]
   - First test: one hand call in Graph API Explorer. Confirm your Page answers and what permission it needs.
5. Treat code 32 and 4 as a wait, not a quick retry. [my view]

### Could not check
- What exactly triggers Meta's spam guard. Meta does not publish it.
- Whether a Reel scheduled for later counts on upload day or publish day.
- Whether `page_status` shows a 368 pause at all.

## (c) YouTube daily upload limit

### What PostKaro does today
- `uploadLimitExceeded`: waits 3 hours, then tries again. A refused try still costs 1 of 100. [read] (`postkaro/platforms/youtube.py`)
- `quotaExceeded`: waits until 00:05 US Pacific. [read]
- Scheduled videos upload at once with `publishAt`, however far ahead. So a big batch hits the channel cap in one go. [read] (`youtube.py`, `worker.py`)

### What the platform's docs say
- [Quota costs](https://developers.google.com/youtube/v3/determine_quota_cost): `videos.insert` has its own bucket. Cost 1. 100 calls a day per project. No page date. [read]
- [Revision history](https://developers.google.com/youtube/v3/revision_history), Data API v3: [read]
  - 4 December 2025: upload cost cut from about 1600 units to about 100.
  - 1 June 2026: uploads got their own bucket.
  - 2 November 2026: uploads from unverified API projects are no longer locked to private.
- [YouTube Help 57407](https://support.google.com/youtube/answer/57407): each channel has a daily upload limit, counting web, mobile and API together. No number. [read]
- [YouTube Help 9890437](https://support.google.com/youtube/answer/9890437): "advanced features" may give higher daily limits. You get them by channel history, or at once with ID or video verification. After a hit, wait 24 hours. No numbers. [read]
- `uploadLimitExceeded` was not in the part of the [errors page](https://developers.google.com/youtube/v3/docs/errors) I read. `quotaExceeded` is there as HTTP 403. [read]

### What would likely help (ranked)
1. **Turn on advanced features for each channel.** Free. It is done by you in YouTube Studio, Settings, Channel, Feature eligibility. [read + my view]
   - First test: open that screen and see if it is already on.
2. **Learn each channel's real number.** When the limit hits, record how many went up in the last 24 hours. Next time, stop one short. [my view]
   - First test: count that from the database for past hits.
3. **Upload only that many per day, nearest posting time first.** Uploading days ahead still works with `publishAt`. [my view]
4. **Count phone and web uploads too.** They share the channel cap. So keep a small margin. [my view]

### Could not check
- The per-channel number for any channel. YouTube does not publish it. Do not trust blog figures.
- Whether verified or old channels get a set higher number.

## (d) Links in Facebook captions

### What PostKaro does today
- Adds "Full video at <channel> channel: <YouTube link>" to **Facebook captions**. It is **on by default** (`facebook_full_video_line: True`). [read] (`postkaro/kit.py`, `postkaro/settings.py`)
- Instagram gets the channel and title only, no link. [read]
- No "first comment" feature exists. [read]
- It already has the `pages_manage_engagement` permission. [read] (`meta.py`)

### What the platform's docs say
- Meta Help Center text, read only through a [third-party copy](https://nonograph.com/about-links-in-organic-facebook-page-posts-and-comments-10-20-2026) dated 20 October 2026: by default a Page can have links in **2 organic posts or comments a month**. It resets on the 1st. [read, but not on Meta's site]
- **Comments by your Page count too.** Extra links in comments on a post that already has a link do not count. Links to Facebook, Instagram, WhatsApp and Threads do not count. YouTube links are not exempt. [read, same copy]
- "May not apply to all Pages." Paid Meta One plans raise the number. The test started in December 2025 and grew in September 2026. [search]
- The copy does not mention Reels or captions. One blog says Reels count. [search]
- [Comments API](https://developers.facebook.com/docs/graph-api/reference/object/comments), v27.0: `POST /{object-id}/comments` with `message`, a Page token and `pages_manage_engagement`. No date. [read]

### What would likely help (ranked)
1. **Check your Page now.** Look in Meta Business Suite for any "link limit" notice. [my view]
2. **If the Page is limited, switch off the Facebook link line.** Use the Instagram style: channel name and title, no link. It is a one-setting change. [my view]
   - First test: turn it off for a week. Compare reach with the week before.
3. **Do not build "link as first comment" for this.** A first comment with a link uses the same allowance. It only helps reach if Meta treats comments more gently, and nothing I found shows that for limited Pages. [read + my view]
4. If the Page is not limited, test a few Reels with and without the link, and compare. [my view]

### Could not check
- Meta's own Help Center page.
- Whether a plain-text link in a Reel caption counts, or cuts reach.
- Whether your Page is in the test.

## (e) Instagram login and Live mode

### What PostKaro does today
- Uses Facebook Login. It keeps a long-lived **user** token for Instagram and **Page** tokens for Facebook. [read] (`meta.py`)
- Within 15 days of the end, it tries `fb_exchange_token` again. It warns at 7 days and 1 day. [read]
- The end date shown is the earlier of token expiry and data access expiry. [read]
- The login link sends `auth_type=rerequest`. [read]

### What the platform's docs say
- [Long-lived tokens](https://developers.facebook.com/docs/facebook-login/guides/access-tokens/get-long-lived/): user token about 60 days. Page token has no expiry date. An expired token cannot be exchanged. No page date. [read]
- [Data access expiry](https://developers.facebook.com/docs/facebook-login/auth-vs-data): 90 days. **Code cannot renew it.** You must approve again. On the web the parameter is `auth_type=reauthorize`. [read]
- [Instagram Login route](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/business-login): 60-day tokens that code **can** refresh (`GET https://graph.instagram.com/refresh_access_token`, `grant_type=ig_refresh_token`), if older than 24 hours and not expired. [read]
- But resumable upload is listed only for the Facebook Login route. So moving would lose the current upload method. [read]
- [Instagram Platform overview](https://developers.facebook.com/docs/instagram-platform/overview/): the Facebook Login route accepts a "User **or Page** access token". For your own accounts, Standard Access is enough. No App Review. No Business Verification. [read]
- [Access levels](https://developers.facebook.com/docs/graph-api/overview/access-levels): the same, for people with a role on the app. [read]

### What would likely help (ranked)
1. **Put a reminder about ten days before the login ends. Click Reconnect.** It takes a minute. No code needed. [my view]
2. **Test publishing Instagram with the Page token.** The Page token has no expiry date. If it works, the 60-day problem may go away. The 90-day data access rule may still apply. [my view]
   - First test: call `debug_token` on the Page token and read `expires_at` and `data_access_expires_at`. Then one test upload.
3. **Check `rerequest` against `reauthorize`.** `rerequest` may not restart the 90-day clock. [my view]
   - First test: after the next Reconnect, see if the data access date moved forward.
4. Do not move to Instagram Login now. [my view]

### Live mode
- Nothing found says your own-use app needs review in Live mode. [read, from the two access pages]
- `docs/connect-accounts.md` says you must switch to Development to reconnect if the redirect URL is refused. Try Reconnect in Live mode early, not on the last day. [read + my view]

### Could not check
- Whether the Page token works with the resumable upload.
- Whether Reconnect to `http://localhost` works while the app is Live.
