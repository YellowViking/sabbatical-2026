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

**`agent-restart.sh` does these steps without hurting the other agents** (19 Dec 2026):

```sh
cd ~/.local/share/cdp-tools
./agent-restart.sh headed 'https://accounts.google.com/ServiceLogin?hl=en&continue=https%3A%2F%2Fgemini.google.com%2Fapp'   # the window comes forward: tell the user first
./agent-restart.sh wait 'gemini\.google\.com/app'     # until the tab has reached the page that follows the sign-in (prints host and path only)
./agent-restart.sh headless                            # back to normal
```

It waits for and holds all three `pwlock` slots while it restarts, so no other agent's run is cut off (their open tabs do close; tools open their own again). It carries the other sites' session cookies over, and closes Chrome with CDP `Browser.close` so the cookie store is written out. On 19 Dec Google asked the user for a passkey, then offered to save a selfie video (optional: "No thanks"), then went on to the page in `continue=`. The sign-in survived the restart to headless.

## The Google sign-in is shared, and a fast batch can cost it

The agent Chrome holds one Google sign-in. Booking and Agoda "Sign in with Google", Maps saved lists, AI Mode and the Gemini app all hang on it, for every agent, and only the user can restore it.

⚠️ **19 Dec 2026.** One agent put questions to the Gemini app from three tabs that reloaded the app for each question (8 loads a minute, 17 questions in 134 s). After two minutes Google showed its "unusual traffic" page (HTTP 429) on gemini.google.com, and in the same minute it **signed the browser out of the account**. Search kept answering signed out, so nothing looked broken, and the `SID` cookies were still there but no longer honoured. The user had to sign in again in a headed window.

- **Against a signed-in Google app, keep to one lane and a person's pace**, with no page reload per question. Tell the user before a batch and say what is at stake. This is the exception to "parallel by default".
- **To check the sign-in, load `https://myaccount.google.com/`.** Signed in, it stays there; signed out, it lands on `www.google.com/account/about/`. Cookies being present proves nothing.
- A captcha page on one Google app does not block the others: pass that page to the unblock script (`tpl/google-captcha-unblock.sh 'https://gemini.google.com/app?hl=en'`). Check the sign-in as well before you call the block gone.

## Gemini web app: a question about a file, on the user's Google plan

(User, 19 Dec 2026: "can we not use gemini app? (or just figure the web endpoint just like we've been using playwright for?)") The user's Google AI plan covers the Gemini app and no API, so a question a model must answer about a sound, picture, video or document can go through the app at no charge, a few at a time.

```sh
JOBS=jobs.json OUT=answers.jsonl node ~/.local/share/cdp-tools/pw.mjs tpl/gemini-app-ask.mjs     # jobs.json: [{id, q, file}, …]
Q='Describe what you hear.' FILE=/path/clip.wav node ~/.local/share/cdp-tools/pw.mjs tpl/gemini-app-ask.mjs
```

- **One temporary chat per question** in one background tab: nothing is left in the account's history and no question hears of another. The app is loaded once; later questions click "New chat" in the page. Answered ids in `OUT` are skipped, so a stopped run is taken up by running it again.
- **The pace is built in**, for every agent on the machine: one run at a time (`/tmp/gemini-app.lock`), about 45 s between questions (`PAUSE`, not under 30 s) and at most 40 in a rolling hour (`PERHOUR`). It idles most of the time, so it needs no `pwlock` slot. About 100 questions went through at that pace in three hours on 19 Dec (40 of them in the first 31 minutes), right after the sign-in was restored, with no block. When the hour's 40 are used up, the tool waits for the next slot if one frees within ten minutes and ends the run otherwise. The first refusal (a limit notice, the captcha page) ends the run and is never retried.
- **Nothing is replayed.** The upload is plain (a resumable `POST` to `push.clients6.google.com/upload/`, then `BardFrontendService/ProcessFile`), but the answer comes over a WebChannel session (`geminiweb-pa.clients6.google.com/v1/processSession`) with a binary payload and a per-session attestation header, so the page sends it.
- **A WAV goes into the picture-and-video file input.** The inputs' accept lists name no audio type; the app takes it all the same and files it as `audio/wav`. The model is shown the file's name, so name it neutrally.
- **About one answer in twenty says no sound was attached** ("no playable audio stream", "only a still image"). The tool writes that down as an error, not as an answer, and the next run asks again. Two running end the run.
- **How far its word goes** (model "Auto", tried on real ESC-50 recordings, six-way choice): 26 of 36 picks right. Dogs, footsteps, laughter, cocks, the sea and thunder 3 of 3, birds and rain 2 of 3; crickets, low insect buzzes, wind and pouring water 1 of 3 each. It hears nothing above 8 kHz when clips are sent at 16 kHz, so high crickets come across as hiss.
- **One answer is not a verdict on a short, sharp sound.** Asked twice about the same clip of footsteps it said footsteps, then a knock on a wooden door, then cart wheels; a hammer was a hammer and a drum. Ask such a clip three to five times (copies under other names) and report the count. A clip that holds a few sparse events and then silence reads as knocks whatever it is. When two versions are compared, make sure nothing else differs: on 19 Dec five renders were judged against each other whose random draw of sounds differed.
- **Measure its "looped / spliced / cut off" remarks before use.** Of seven checked, three held (a laugh repeated sample for sample, a hammer on an exact 2.9 s cycle, test claps at even spacing) and four did not (two "drop-outs / spliced": the background level did not move with the voices; "barks copy-pasted" and "laughs mechanically cycled": the bouts were 0.1 to 0.24 alike at their best fit, where the same samples give 1.00). "Cuts off at the end" was true each time, of the test clip and not of the sound: fade test clips out.
- `MODE=Pro` picks that entry of the model picker; `TEMP=0` keeps the chats in the history.

## Parallel runs

(User, 14 Dec 2026: "we should always do parallel search on everything when possible".) `~/.local/share/cdp-tools/par.sh N VAR 'JOBS' TOOL.mjs [URL]` splits any one-page-per-query pw.mjs tool into N background tabs, one process each, under pwlock, and merges the JSON. New scripts open one tab per query (`ctx.newPage()` + `Promise.all`). Rate-limited sites get fewer lanes: Alaska ≤ 2, LifeMiles 2, Google Maps sequential. When several agents share Chrome, wrap every `pw.mjs` run in `~/.local/share/cdp-tools/pwlock.sh` (6 slots since 1 Jan 2027, waits up to 900 s).

## Speed: time every run, and wait for the answer

(User, 1 Jan 2027: "please benchmark for all tool calls and revise whenever it's taking a lot of time so that you can make it faster".) `pw.mjs` writes one line per run to `~/.local/share/cdp-tools/bench/pw-log.jsonl`: the wait for a slot, the connection, the run, and how much of the run was fixed sleeps.

- `node bench/pw-report.mjs [days]` ranks the tools. A long run with a high `idle%` is the next one to fix.
- `python3 bench/toolcalls.py <session.jsonl> [--since …]` times every tool call of a Claude Code session, the non-browser ones too. A call in a parallel batch can show its neighbour's time.
- `bench/ab.sh <folder with the old versions>` runs old and new on the same query and says whether the result is the same. Run it before committing a speed-up.

**What was slow on 1 Jan 2027, in order of gain:**

1. **Fixed sleeps: 64–90% of most tools' run time.** Write `await page.until(async () => <what you need>, maxMs)` (built into `pw.mjs`) instead of `waitForTimeout`. Check that the condition can come true: the Google booking-link tool waited for the word "Loading" to go, which is always in the page's hidden text, so each link took the full 15 s (now about 2 s).
2. **Rendering a page whose data is already in its HTML.** Open a light page on the same site (`/robots.txt`) and `fetch()` the real one. Alaska's award search: 11 s → 2.4 s. Google Flights: 3 s → 0.8 s for two searches. seats.aero refuses a fetch from its `robots.txt`, so it still opens the search page.
3. **Waiting for a browser slot:** up to 22 s with three slots. Six run well on the Mac (10 cores, 16 GB).

Speed never changes a site's limit: the same number of requests, the same lanes, and the pauses between requests stay (Alaska ≤ 2 lanes and about 25 searches in 20 minutes, Las Torres one tab, Copa a handful of pages a day).

## Scheduled jobs on the laptop

A launchd job that drives the browser can't trust its start time. The Mac is usually asleep at a fixed hour. launchd then fires the job in a dark wake that lasts about two seconds, macOS sleeps again, and the browser freezes mid-run. The award watch lost 4 of its 6 scheduled runs this way on 14–17 Dec 2026 (`TIMEOUT`, or "Execution context was destroyed" at the next wake), and nothing reported it. What works now (`~/.local/share/cdp-tools/award-watch/watch.py`, with tests):

- launchd ticks every 30 minutes and the script decides whether a run is due (one per slot, 08:15 and 20:15).
- A tick in a dark wake waits: `pmset -g systemstate` lists `Graphics` when the Mac is fully awake. In a dark wake it lists only `CPU Network` (seen live on 17 Dec 2026, lid closed, on battery); the script logs what it read each time it waits.
- The run holds `caffeinate -i -w <pid>`: on battery this Mac sleeps after one idle minute. It does not keep a lid-closed Mac awake: a sweep started under `caffeinate -i` with the lid shut ran only in two-second slices every 15 minutes (17 Dec 2026). Browser sweeps need the lid open.
- A run counts only when it got data. Otherwise the slot stays due, the next try backs off (30 → 240 min), and 24 hours without data sends a notification.
- **Daily report on everything unbooked** (`~/.local/share/trip-watch/daily.py`, launchd `com.buyuchen.trip-watch`): one run a morning reads all sites in parallel (about a minute), compares with the last earlier day, writes `latest.md` and sends one notification. A site that refuses is reported as not read and is left for the next tick. An item that could not be read is never reported as unchanged. Booked items go in `booked.txt`.
- To see what happened to a run, put `pmset -g log | grep -E ' (Sleep|Wake|DarkWake) '` next to the job's log times. `par.sh` leaves each lane's raw output in `/tmp/par.*/`.

## One tab per site

Keep one tab per site instead of a new tab per call: set `TAB=<url substring>` (e.g. `TAB=viator.com`). The first call opens the tab and leaves it open, and later calls reuse it. In the script, use `await page.ensure(url)`, which navigates only when the tab isn't already on that origin, then call the site's API with `fetch`. A repeat call then takes ~2 s instead of a full page load.

## Sites behind bot shields (Kasada, Akamai)

They spot DevTools-attached automation (Playwright turns on `Runtime`/`Network` in every tab). In order: (1) call the API from Node where the endpoint isn't shielded; (2) for a shielded call, send `fetch` from inside a page that loaded with **nothing attached** (`Target.createTarget {background:true}`, attach later, `Runtime.evaluate` without `Runtime.enable`), so the shield's own script adds its tokens; (3) read the finished page as a bare tab. Read the site's JS bundle to learn how each header is made instead of guessing from one captured request (user, 14 Dec 2026)
