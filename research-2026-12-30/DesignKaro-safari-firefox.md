# DesignKaro: testing on Safari, Firefox and iPhone for free

Research done 30 Dec 2026, about 19:05 to 19:10 IST. Nothing was installed or changed. No browser test was run.

Marks: [read] = I opened the page or the file. [search] = only seen in a search summary. [laptop] = checked on this laptop. [my view] = my own judgement.

## 5-line summary

1. Free and closest to an iPhone: GitHub's macOS runners. They are free for public repos and have real Safari 27.2 and iPhone Simulators (iOS 26.x). [read]
2. No free option I found clearly gives a real physical iPhone for automated checks. A friend's iPhone for 5 minutes is still the best final test. [my view]
3. On this laptop: WebKitWebDriver is already there, a cached Playwright Firefox 153 starts, and the cached Playwright WebKit lacks libraries on Fedora. [laptop]
4. A likely iPhone bug in the scroll-video engine: it "wakes" the video on `pointerdown` / `touchstart`, which do not count as a user tap for touch, and it never retries. [read + my view, not tested]
5. Video encoding already looks safe for iPhone: H.264, yuv420p, faststart, short keyframe gap. [read]

## What DesignKaro does today

- Browser checks use its own small Chrome DevTools Protocol client, `scripts/lib/browser.mjs`. No Playwright, no Puppeteer, no npm packages. Node 22+. [read]
- It finds only Chrome, Edge, Chromium or Brave. [read]
- "Phone" means Chrome with a small screen, touch emulation and an Android Pixel 8 user agent. [read]
- R23 finds a pinned stage that does not stick or never changes. R25 finds a video that cannot play, or autoplay without `muted` / `playsinline`. R27 finds a page that will not scroll. [read]
- Scroll-video engine (`assets/footage-scroll.js`): scroll position sets `video.currentTime`, one seek at a time, coarser steps on phones. If seeking does not work, it downloads the whole clip into memory. [read]
- Still-frames mode: draws WebP pictures on a canvas, loads them coarse to fine, 4 at a time. Canvas pixel ratio is capped at 2. [read]
- Videos are made with libx264, yuv420p, `+faststart`, keyframe every 8 frames (desktop) or 4 (phone). [read]
- Its local server listens on 127.0.0.1 only and supports byte ranges. So a phone on the same Wi-Fi cannot open it today. [read]
- Docs say: not yet tested on a real iPhone, Safari or Firefox. [read]

## Options

| Option | What it really tests | How close to a real iPhone | Cost | Effort | Limits | Link |
|---|---|---|---|---|---|---|
| GitHub Actions macOS + `safaridriver` | Real desktop Safari 27.2 on macOS 26 [read] | Medium. Same engine family, not touch, not iOS rules [my view] | ₹0 on public repos [read]. $0.062/min otherwise [read] | Medium | Runs after a push. No headless mode [search] | [runner image](https://github.com/actions/runner-images/blob/main/images/macos/macos-26-arm64-Readme.md), [billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) |
| Same runner + iOS Simulator | Real iOS Safari in Apple's simulator (iOS 26.2, 26.4, 26.5 installed) [read] | High for layout and video rules. Low for speed and memory [my view] | ₹0 on public repos [my view from the two GitHub pages] | Medium to high | Simulator start can be flaky [search]. No iOS 27 runtime listed on this image [read] | same |
| Revyl free plan | Safari in Apple's iOS Simulator, streamed to your browser. Vendor claims 1,200 min a month, no card [read] | Like the simulator | ₹0 [read, vendor claim] | Low | Not a physical phone. I do not know this company [my view] | [page](https://revyl.com/compare/test-website-on-iphone/) |
| BrowserStack open-source plan | Live and Automate, "unlimited" for open-source projects [read] | Real devices likely, but the page does not say [read] | ₹0 if accepted | Apply and wait | Card and eligibility not stated [read] | [page](https://www.browserstack.com/open-source) |
| TestMu AI (LambdaTest) free | 5 sessions of 2 minutes a month [read] | Unclear: the page says both that real devices are and are not in the free plan [read] | ₹0 | Low | Very short | [pricing](https://www.testmuai.com/pricing/) |
| TestingBot free | 100 minutes, no card [read] | Real iOS in the free plan is not stated [read] | ₹0 | Low | Trial lasts 28 days [read] | [pricing](https://testingbot.com/pricing) |
| System `WebKitWebDriver` + GNOME Web | WebKitGTK 2.54.2 on Linux [laptop] | Low to medium. Good for CSS and JS. Not for video or iOS rules [my view] | ₹0 | Low to medium. Plain W3C WebDriver over HTTP, so no npm needed [my view] | No MiniBrowser package found, so it must drive GNOME Web. No headless mode [search]. Not tried | [manpage](https://manpages.ubuntu.com/manpages/jammy/man1/WebKitWebDriver.1.html) |
| Playwright WebKit (container or CI) | A newer WebKit build, not Safari [read] | Low to medium. Codecs differ by OS; Playwright says use macOS for video [read] | ₹0 | Medium. Needs an npm package in the test tool only | Fedora is not on the supported list [read]. Cached build here lacks ICU 74 and libjpeg.so.8 (checked the WPE one) [laptop]. Podman is there [laptop] | [docs](https://playwright.dev/docs/browsers) |
| Firefox over WebDriver BiDi | Real Firefox engine | Not about iPhone | ₹0 | Medium. New small client next to the Chrome one [my view] | Firefox removed CDP in 141, so today's client cannot drive it [read] | [note](https://fxdx.dev/deprecating-cdp-support-in-firefox-embracing-the-future-with-webdriver-bidi/) |
| Friend's iPhone | The real thing | Full | ₹0 | Very low | By hand, not repeatable. Needs a hosted page or a LAN server [my view] | - |

Apple's own tools without a Mac: I found none. Xcode Simulator needs macOS. [search]

## My suggestion

New work needs a task in Vishwakarma-HQ and your yes.

1. **Borrow an iPhone once.** Best truth for the least work. [my view]
   First step: put a `dk footage demo` page (video and `--frames`) on a free static link, and write a 6-line checklist: first frame shows, first swipe moves video, same in Low Power Mode, no jump when the address bar moves, fast flick, 2 minutes without a reload.
2. **A macOS job on GitHub Actions for the engine.** Real Safari first, iOS Simulator second. [my view]
   First step: one workflow that opens the demo page with `safaridriver`, scrolls, reads `FootageScroll.instances[0].state()` and saves screenshots. Node's built-in `fetch` is enough, so no npm packages. Check first that the DesignKaro repo is public (the README clone link suggests so [laptop]).
3. **Firefox and WebKitGTK smoke checks on this laptop.** Cheap guard for CSS and JS breaks. It does not prove anything about iPhone video. [my view]
   First step: try one `WebKitWebDriver` session with GNOME Web that loads an example site and lists console or layout problems.

## iPhone pitfalls a check could catch by code

1. **Wrong wake-up event (in our engine now).** `onGesture` listens to `pointerdown` and `touchstart`, sets `primed = true` at once, and ignores a rejected `play()` (lines 414-425, 493-494). [read] For touch, the activation events are `pointerup` and `touchend`; `pointerdown` counts only for a mouse ([MDN](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/User_activation)). [read] WebKit names `touchend`, `click`, `dblclick`, `keydown` ([WebKit](https://webkit.org/blog/6784/new-video-policies-for-ios/), an old post). [read] Muted video may play without a tap [read], so it matters mostly when autoplay is blocked, such as Low Power Mode. [search + my view] Likely fix: also listen to `touchend` and `click`, and set `primed` only after `play()` works. Check in Chrome by code: make the first `play()` reject, tap again, expect a second try. It is not known whether the end of a scroll swipe counts on iOS.
2. **`<video>` without `muted` + `playsinline`.** iPhone goes full screen or refuses to play. [read] R25 and I8 cover most of it; extend to videos that a script plays without `autoplay`. [my view]
3. **`play()` with no `.catch`.** It returns a promise that can be rejected. [read] A static rule can flag it. [my view]
4. **Seeking without waiting.** iPhone Safari can drop a seek that arrives before the last one ends. [search] Engine already waits (`!v.seeking`). [read] A rule can flag other scroll code that sets `currentTime` without this.
5. **No frames until first play.** One developer reports iPhone ignores `preload="auto"`. [search] Engine keeps the poster until a `seeked` event. [read] A check: block `play()` and confirm the poster still shows, never a blank box.
6. **Bad scrub encoding.** Long keyframe gaps make seeking slow ([article](https://muffinman.io/blog/scrubbing-videos-using-javascript/)). [search] Use `ffprobe` on hand-made clips: H.264, yuv420p, faststart, keyframe gap 8 or less. [my view]
7. **Server without byte ranges.** A check on the live URL for a `206` answer. [my view] The engine then loads the whole clip into memory. [read]
8. **Too much decoded picture memory in frames mode.** 600 frames at 720x1280 would be about 2 GB if all stayed decoded. [my view, simple sum: 3.7 MB each] Every loaded frame is kept as an image and decoded once. [read] Safari may drop and redo decodes; real behaviour is unknown. A check can compute width x height x 4 x frames loaded at once and warn.
9. **Canvas memory.** Older iOS had a total canvas limit (about 224 to 384 MB). [search] The engine removes canvases on unload but does not set width and height to 0 first. [read] Adding that is cheap. [my view]
10. **`100vh` jumps.** Already covered by rule L5 and by `svh` in the engine. [read]
11. **Codecs.** AV1 on iPhone needs hardware support (newer phones). [search] Warn if AV1 or WebM is the only source. [my view]

## Could not check

- Nothing was run on any Safari, Firefox or iPhone. Item 1 above is from reading code and docs.
- Whether Playwright's cached Firefox accepts WebDriver BiDi directly, without Playwright.
- Whether `WebKitWebDriver` really drives GNOME Web 49.9 here.
- Real free-plan terms after sign-up at Revyl, BrowserStack, TestMu AI and TestingBot (card asked or not, real iPhone or not).
- Whether `safaridriver` can drive the iOS Simulator on the current runner image without extra setup (only one project's report). [search]
- Current iOS autoplay rules in an official 2026 Apple page; Low Power Mode behaviour is from third-party reports. [search]
