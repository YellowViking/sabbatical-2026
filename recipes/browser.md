# Recipes: browser set-up

How the agent browser is set up on each machine, and how to run things in it. The rules themselves (never take focus, separate agent Chrome, parallel by default, sign-ins) are in [AGENTS.md](../AGENTS.md#browser-automation).

## Background tabs: how the tools keep focus away

`pw.mjs` opens its tab with `Target.createTarget {background:true}` plus focus emulation (`Emulation.setFocusEmulationEnabled`, `Page.setWebLifecycleState active`). Clicks, rAF and lazy-rendered cards work there. Inside pw.mjs scripts, `ctx.newPage()` also opens in the background and `page.bringToFront()` does nothing. Raw-CDP scripts open tabs with `~/.local/share/cdp-tools/bgtab.mjs` (`newTab`, `keepAlive`).

## Agent Chrome on the Windows PC

(User, 7 Dec 2026: "use a separate instance chrome so that it doesn't interfere with my current work".) Start or reuse it with `powershell -File skills/google-sheets-edit/cdp-up.ps1` (add `-Url <url>` to open a page). It runs beside the user's Chrome with its own profile in `%LOCALAPPDATA%\sabbatical-chrome-cdp`, which stays signed in to Google and the booking sites between runs, so there's no new login each time. The port it picked (9223 when the everyday Chrome holds 9222) is in that folder's `agent-port.txt`. On this PC, `pw.mjs` attaches only to that instance, opens background tabs and minimises the window (`NOMIN=1` keeps it visible, e.g. when the user has to sign in or solve a captcha). Don't attach to the everyday Chrome, even if its remote debugging is on.

## Agent Chrome on the Mac

(User, 11 Dec 2026: "use a separate chrome instance so that it wont interfere with my main chrome" … "make sure you can load my chrome profile weve been using".)

- `~/.local/share/cdp-tools/agent-up.sh` starts or reuses a second, **headless** instance of the real Google Chrome on :9333, on a copy of the everyday Default profile (`~/.local/share/cdp-tools/agent-chrome-real`; caches, history and open tabs are left out). Logins (Google, booking sites) carry over.
- `pw.mjs` uses it by default. `MAIN=1` attaches to the everyday Chrome on :9222, and only when the user asks.
- It must be the real Chrome binary: the cookies are encrypted with Chrome's Keychain key, so Playwright's Chrome for Testing (`CFT=1`) starts signed out.
- It must be headless: a headed launch came to the front even through `open -g`.
- `RESYNC=1` re-copies the profile to pick up newer logins. ⚠️ On 14 Dec 2026 a resync did **not** carry logins: the agent Chrome deleted all 10,013 copied cookies at start-up. When that happens, sign in inside the agent window instead (next two sections).

## Signing in without the user (Booking, Agoda)

(User, 14 Dec 2026.) The agent Chrome holds the user's Google session, so Booking (Genius Level 3) and Agoda (coupons) sign in through "Sign in with Google" with no human step: `tpl/booking-signin-google.mjs`, `tpl/agoda-signin-google.mjs`. Check before every price sweep; signed-out Booking prices missed Genius discounts on 32 of 96 route beds. Then read prices with `tpl/bk-rooms2.mjs` (room table with the Genius discount and each room's tax rule) and `tpl/agoda-rooms-batch.mjs` (`J='[[label,hid,ci,co],…]'`, room-grid per property in parallel tabs). LifeMiles uses the user's Google login; automating that OAuth is OK.

## Sign-ins and captchas that need the user

(User, 14 Dec 2026: "if you need me to sign in on anything, bring it to the foreground and let me know".) Stop the headless agent Chrome, relaunch it with `HEADED=1 agent-up.sh`, open the sign-in pages with `/json/new?<url>`, bring the first forward with `/json/activate/<id>`, and tell the user which tabs. Warn the user first, because a headed window takes focus. Afterwards minimise the window (CDP `Browser.setWindowBounds {windowState:'minimized'}`) or restart it headless. Save and restore logins around any restart with `MODE=save|load FILE=~/.local/share/cdp-tools/secrets/<name>.json DOM='<regex>' node ~/.local/share/cdp-tools/ckio.mjs` (values never printed).

## Parallel runs

(User, 14 Dec 2026: "we should always do parallel search on everything when possible".) `~/.local/share/cdp-tools/par.sh N VAR 'JOBS' TOOL.mjs [URL]` splits any one-page-per-query pw.mjs tool into N background tabs, one process each, under pwlock, and merges the JSON. New scripts open one tab per query (`ctx.newPage()` + `Promise.all`). Rate-limited sites get fewer lanes: Alaska ≤ 2, LifeMiles 2, Google Maps sequential. When several agents share Chrome, wrap every `pw.mjs` run in `~/.local/share/cdp-tools/pwlock.sh` (3 slots, waits up to 900 s).

## Scheduled jobs on the laptop

A launchd job that drives the browser can't trust its start time. The Mac is usually asleep at a fixed hour. launchd then fires the job in a dark wake that lasts about two seconds, macOS sleeps again, and the browser freezes mid-run. The award watch lost 4 of its 6 scheduled runs this way on 14–17 Dec 2026 (`TIMEOUT`, or "Execution context was destroyed" at the next wake), and nothing reported it. What works now (`~/.local/share/cdp-tools/award-watch/watch.py`, with tests):

- launchd ticks every 30 minutes and the script decides whether a run is due (one per slot, 08:15 and 20:15).
- A tick in a dark wake waits: `pmset -g systemstate` lists `Graphics` when the Mac is fully awake. In a dark wake it lists only `CPU Network` (seen live on 17 Dec 2026, lid closed, on battery); the script logs what it read each time it waits.
- The run holds `caffeinate -i -w <pid>`: on battery this Mac sleeps after one idle minute. It does not keep a lid-closed Mac awake: a sweep started under `caffeinate -i` with the lid shut ran only in two-second slices every 15 minutes (17 Dec 2026). Browser sweeps need the lid open.
- A run counts only when it got data. Otherwise the slot stays due, the next try backs off (30 → 240 min), and 24 hours without data sends a notification.
- To see what happened to a run, put `pmset -g log | grep -E ' (Sleep|Wake|DarkWake) '` next to the job's log times. `par.sh` leaves each lane's raw output in `/tmp/par.*/`.

## One tab per site

Keep one tab per site instead of a new tab per call: set `TAB=<url substring>` (e.g. `TAB=viator.com`). The first call opens the tab and leaves it open, and later calls reuse it. In the script, use `await page.ensure(url)`, which navigates only when the tab isn't already on that origin, then call the site's API with `fetch`. A repeat call then takes ~2 s instead of a full page load.

## Sites behind bot shields (Kasada, Akamai)

They spot DevTools-attached automation (Playwright turns on `Runtime`/`Network` in every tab). In order: (1) call the API from Node where the endpoint isn't shielded; (2) for a shielded call, send `fetch` from inside a page that loaded with **nothing attached** (`Target.createTarget {background:true}`, attach later, `Runtime.evaluate` without `Runtime.enable`), so the shield's own script adds its tokens; (3) read the finished page as a bare tab. Read the site's JS bundle to learn how each header is made instead of guessing from one captured request (user, 14 Dec 2026)
