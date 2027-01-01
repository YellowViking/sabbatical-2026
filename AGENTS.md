# AGENTS.md

Main agent instructions for this repo live in [`.github/copilot-instructions.md`](.github/copilot-instructions.md) — read that first. This file adds rules that apply to **every** agent working here. The site-by-site recipes are in [`recipes/`](recipes/): find the file in the [recipe index](#recipe-index) and read only that one.

## Shared files change on `main`

`AGENTS.md`, `recipes/`, `skills/`, `tools/` and `.github/` are shared by every trip branch. Each branch used to edit its own copy, and by 17 Dec 2026 there were four different versions of this file, so a rule given in one trip's session was missing in the others. Now:

1. Change shared files on `main` (worktree `~/sabbatical-main`), commit and push.
2. Then merge `main` into the trip branch you are working on (`git merge origin/main`).
3. Trip content (`trips/<trip>/`) stays on its trip branch. It reaches `main` only when the user asks for the merge.

The scripts the recipes name under `~/.local/share/cdp-tools/` are in a private repo of their own, checked out in place (`YellowViking/cdp-tools`). Commit new and changed tools there. Never cite a script in `/tmp` from a recipe: seven recipes pointed at `/tmp` scripts that had vanished by December.

## API first — always (user rule, 7 Oct 2026)

**Every browser task starts from an API, not from clicks.** In order:
1. Look for the endpoint in the [recipe index](#recipe-index) and read that recipe file.
2. Otherwise use the site's own XHR/fetch, a public JSON/HTML endpoint you can `curl`, or a published file (PDF, image, JSON).
3. Drive the UI **only once**, to capture the request (then replay it), or when nothing structured exists. Say so when you fall back.

This applies even to one-off lookups. On 7 Oct, UI loops cost many turns: clicking each place into Maps lists when `maps-lists.js createitem` exists, scraping review panels, and typing into the poster-timetable form.

If you are about to load-and-scrape the **same kind of page more than ~3 times** (cities × dates, properties, review pages, fare calendars), **stop and refactor before looping**:

1. **Capture the request the page makes.** Open one real page with CDP `Network.enable` (or DevTools) and log the XHR/fetch that returns the data — URL, method, `postData`, and the non-cookie headers.
2. **Decode the payload** and find the fields that vary (origin, destination, date, filters, currency).
3. **Replay it in batch** with `fetch` from inside a tab on the same origin (so the user's session applies), with modest concurrency, instead of one page load per query.
4. **Write down the recipe** (endpoint, payload layout, parsing, gotchas) as a new `## ` section in the matching `recipes/<topic>.md`, add it to the index below, and commit both on `main`.

A page-per-query loop is the fallback, not the default: it took ~17 min for a 50-city fare sweep that the replayed API did in ~80 s.

### Recipe index

Each file holds one `## ` section per site or task (endpoint, payload, parsing, gotchas, tool). Tool paths that start with `tpl/` are under `~/.local/share/cdp-tools/`.

| File | Recipes |
|---|---|
| [`recipes/flights-and-cars.md`](recipes/flights-and-cars.md) | Google Flights fares (batch; read the Oct + Dec 2026 changes and the soft block; Kiwi as the fallback) · a link to one exact flight with every seller's price · Booking.com Flights · Flight price calendar · Copa fares + the free Panama Stopover (price several onward cities; one-load readers; rules pages and PDFs) · Kayak filtered to one airline (Copa) · BoA fares · Air Panama fares · LATAM fare brands + bag rule · Sky Airline fares · JetSMART fares + bag bundles · SANSA fares (Costa Rica domestic) · Ryanair fares from one airport · Alaska sales and standing deals · Rental cars · 4WD jeep rentals on Hawaiʻi Island (Hawaii Lifted's booking API, a Checkfront list, Turo listing rules) |
| [`recipes/awards.md`](recipes/awards.md) | Award calendars (Alaska, United, AA) · United awards (also Virgin Atlantic, Flying Blue, BA) · Alaska awards · Avianca LifeMiles awards · Aeroplan awards, direct API · Delta SkyMiles (LATAM's flights; page text, one at a time) · seats.aero |
| [`recipes/lodging.md`](recipes/lodging.md) | Workflow: index, price and rank beds · Booking search and property pages (desktop + mobile-only prices; every bed link of a set of guides on computer, phone and app; excluded taxes, and which Chilean hostels waive VAT) · **Booking mobile app API** (the app's own DML endpoint: paged city search at 100/page, room names, Mobile Rate, location scores, room list — a city in ~13 s) · Booking: every listing (narrow, don't paginate) · Booking reviews (worst first; every review searched locally) · Booking amenities · Agoda prices (**signed-in search + room table by direct fetch**, computer + phone profile, `agoda-grid.mjs`: the price to quote; the search is refused per session after a burst, so pace it; hotel ids by the by-id endpoint; **city search by API** — 100 properties/call, hostel + location filters, a city in ~0.7 s, then `getProperty` for room names and the **app price** — `showAppPrices`, 0.9× or 1.0×, A/B-rolled so retry; **signed-in vs anonymous prices differ** (23 of 38 Rio properties; 12 at −10 %, 7 more expensive signed in) and the Google Maps referral lands on the signed-in price, not a discount; the Android app uses the same endpoints — `searchapi.agoda.com` differs on 11 of 99 prices, no `appPrice` field in the dex; **local currency** via the body's `searchCriteria.currency` — the native round price, exact conversion, no FX markup, same ranking, `getProperty` ignores it) · Google Hotels sellers by API (use first) and whole-town lists · Google Hotels Dec 2026 changes (SiteMinder, Beds24, frozen-tab fix) · Hotel sellers from Google Maps · Hostelworld city availability, atmosphere scores, Mobile Deal prices and dated links; **the app price** via `application=android` (MOBILE + APPS promos, 28 of 63 Rio properties cheaper, 5–20 % off) and the app's own socialcues endpoints (batch other-guests, city booking-stats) · Who stays there (reviewer nationalities, languages, solo share; who has booked; beds left) · Chase Travel hotels · Airbnb + VRBO sweeps |
| [`recipes/lodging-direct.md`](recipes/lodging-direct.md) | Cloudbeds booking engines · Mews booking engines · Frontdesk Master booking engines · MEININGER own-site rates · Torres del Paine campsites + refugios · Hawaiʻi camping availability |
| [`recipes/google-maps.md`](recipes/google-maps.md) | Google `pb=` / `data=!…` params · Maps saved lists and ⭐ Starred by API · Google Maps place facts (and the panel by feature id: status, hours, `maps-place-panel.mjs`) · **Google Maps ratings in one batch** (every linked place against a rating floor, `maps-ratings.mjs`) · **Google Maps area list** (every attraction, beach or trail in a map window with rating and review count: what a plan misses) · Google Maps directions · Google Maps reviews (keyword reader by feature id) · Ask Maps |
| [`recipes/guide-content.md`](recipes/guide-content.md) | Place photos, contact sheets and stop maps · Day-route maps for a guide · Images in GitHub markdown · Google Maps photos by dish topic · Dish photos when Maps has no exact match · Restaurant menus · Restaumatic restaurant menus · Multitap tap lists, beers + prices · Happy hours and craft houses in a region (index twice, price on the own site incl. graphics, review cross-check) |
| [`recipes/ground-europe.md`](recipes/ground-europe.md) | Koleo (Polish rail) · PKP Intercity shop and ČD · Polish platform / track posters · IDOS (Czech + international trains) · ÖBB fares · LTG Link trains · Trenitalia · Italo fares · FlixBus · Lux Express · Ecolines · GNV ferries |
| [`recipes/ground-latam.md`](recipes/ground-latam.md) | Plataforma10 · Flecha Bus timetables + fares · COT buses · Colonia Express ferries · Brazil buses: Guanabara / Rápido Federal · Ilha Grande crossings · GuateGo and Roneey (Guatemala shuttles, cross-border vans) · Transmonteverde (Monteverde's public buses) · Tickets Bolivia (Bolivian buses, by curl) · Chile buses: recorrido.cl, turbus.cl, jac.cl · Transvip airport vans (Santiago, Calama → San Pedro de Atacama) · TransAraucanía (Temuco airport → Pucón vans) · redBus Peru (Peruvian buses, tourist buses to the Colca) · Tracopa (David ↔ San José timetable, by curl) · Aeroexpreso (Peru airport transfers, by curl) |
| [`recipes/activities.md`](recipes/activities.md) | AllTrails trails in a park/area, and a trail's dated reviews · Free walking tours · G Adventures tours + sale prices · FareHarbor tours (by curl) · Wix Bookings calendars (Bigfoot León shuttles and tours) · Viator · US national parks: alerts, closures, hours, trail notes · Hawaiʻi state trails and access roads (open or closed, notices, route files; by curl) · Tides · Hawaiʻi sea state (NWS surf forecast, PacIOOS wave model at one spot, lifeguard hazard ratings) · Weather normals (station gauges + hourly airport reports for when it rains) · Libby ebooks · Flora+ ticket engine (Monteverde reserve slots and prices, by curl) · Chile park passes: which days are on sale · Mauna Kea summit-road status, forecast and rules (by curl) · Kīlauea notices, episode history and a current frame of the live stream |
| [`recipes/money.md`](recipes/money.md) | Chase statement CSV · Chase recent transactions, pending included (`tpl/chase-tx.mjs`) · Bank of America card transactions, pending included (`tpl/boa-tx.mjs`; the user signs in each time) · Chase Offers · Imprint card transactions · Agoda past bookings · Hostelworld bookings · Google Shopping product panel · Amex Fine Hotels + Resorts / The Hotel Collection (Amex's own hotel list per country by curl; **Amex Travel's prices by its API once the user has signed in**: one call per city and stay returns every program hotel; two nights minimum; a tracker's rates only as a lead) |
| [`recipes/browser.md`](recipes/browser.md) | Agent Chrome on the Mac and the Windows PC · sign-ins · parallel runs (`par.sh`, `pwlock.sh`) · scheduled jobs on the laptop · one tab per site · Bot shields (Kasada, Akamai) · The shared Google sign-in (what cost it on 19 Dec 2026; `agent-restart.sh`) · Gemini web app (file questions on the user's Google plan, slow by design) |

### Guardrails

- **Detect silent throttling.** Batch endpoints may return HTTP 200 with *empty* results under load — indistinguishable from "no data". Retry empties slowly (≤2 workers, ~600–900 ms apart); only trust a gap once a retry finds nothing new.
- **Push for direct data fetch (user, 25 Nov 2026: "you should try to automate direct data fetch as much as possible").** When an API refuses a replay (403, an HTML block page), don't fall back to the UI straight away. Work down this list:
  1. Replay from a tab on the site with `credentials:'include'` and the page's exact non-cookie headers.
  2. Call the site's own client code.
  3. Let the page send its own requests and rewrite their payloads with Playwright `page.route` (the LifeMiles method).
  4. Drive the UI.
  Captchas and sign-ins still go to the user. Keep the pace polite.
- **Keep secrets out of the repo.** Captured session tokens, cookies and replay scripts that embed them stay outside this repo (under `~/.local/share/cdp-tools/`, where captured requests are git-ignored), never in commits.
- Keep concurrency polite (≈4 parallel, short delays) and stop on the first 429.

## Browser automation

- **Never take focus (user, 6 Dec 2026: "can you not shift focus when you use the browser so i can watch youtube full screen").** Work only in background tabs. Never call `/json/activate`, `Page.bringToFront` or `Target.activateTarget`, and don't switch tabs with the Playwright MCP. Where an older recipe says to bring a tab to the front, skip that step. `pw.mjs` and `bgtab.mjs` open background tabs for you.
- **A separate agent Chrome, never the everyday one** (user, 7 Dec 2026, on the Windows PC: "use a separate instance chrome so that it doesn't interfere with my current work"; 11 Dec 2026, on the Mac: "use a separate chrome instance so that it wont interfere with my main chrome"). `pw.mjs` attaches to the agent Chrome by default: on the Mac a headless real Chrome on :9333 (`agent-up.sh`), on the Windows PC the instance started by `skills/google-sheets-edit/cdp-up.ps1`. Attach to the everyday Chrome (`MAIN=1`, :9222) only when the user asks.
- **Sign in yourself where you can (user, 14 Dec 2026).** The agent Chrome holds the user's Google session, so Booking (Genius Level 3) and Agoda (coupons) sign in through "Sign in with Google" with no human step. Check before every price sweep: signed-out Booking prices missed Genius discounts on 32 of 96 route beds.
- **When the user has to sign in or solve a captcha (user, 14 Dec 2026: "if you need me to sign in on anything, bring it to the foreground and let me know"):** show a headed agent window, bring the sign-in tab forward, and tell the user which tabs. This is the one exception to the focus rule, so warn first.
- **Benchmark, then speed up (user, 1 Jan 2027: "please benchmark for all tool calls and revise whenever it's taking a lot of time so that you can make it faster").** Every `pw.mjs` run is timed. When a tool takes more than about 15 s, look at `node ~/.local/share/cdp-tools/bench/pw-report.mjs`, fix what is slow, and check with `bench/ab.sh` that the result is the same. Never save time by going over a site's limit ([how](recipes/browser.md#speed-time-every-run-and-wait-for-the-answer)).
- **Parallel by default (user, 14 Dec 2026: "we should always do parallel search on everything when possible").** Independent queries run at the same time. Rate-limited sites get fewer lanes: Alaska ≤ 2, LifeMiles 2, Google Maps sequential. A signed-in Google app (the Gemini app) gets one lane at a person's pace: a fast batch on 19 Dec 2026 got the agent Chrome signed out of Google ([recipes/browser.md](recipes/browser.md#the-google-sign-in-is-shared-and-a-fast-batch-can-cost-it)).

The set-up behind these rules (profiles and ports on each machine, `HEADED=1`, saving logins, `par.sh`, one tab per site, bot shields) is in [recipes/browser.md](recipes/browser.md).

**Which tool, in order:**

1. **A replayable API** (the recipe index), from a tab via `fetch`. Cheapest by far.
2. **Playwright over CDP, run from Bash:** `node ~/.local/share/cdp-tools/pw.mjs <script.mjs> [url]`. It attaches to the agent Chrome, opens its own background tab and runs `export default async (page) => result`. Use `getByRole` / `fill` / `click` locators, and print **only** the returned value; this is the default for UI forms. Example: `tpl/cd-search.mjs` (cd.cz search).
3. **The VS Code browser tools (`mcp__client__*`)** run in a separate browser that isn't logged in, and they append a full accessibility snapshot to every call (~10k+ tokens per action). Use them only for a quick look.
4. **Playwright MCP (`mcp__playwright__*`)** is the fallback when a scripted read fails on a site's widget (calendars, iframes, booking engines). **Finish the check yourself; never hand it back to the user** unless a login or captcha needs them. Example: Rynek 30's Previo engine (`booking.previo.app/index/step-1/?hotId=785771`): click the Departure field, then `a.ui-state-default` with the day, then Continue.
5. **Hand-built CDP action JSON (`cdp-act.mjs`)** is the last resort. Its quoting and selector fiddling wasted many turns on 6 Oct.

## Train tickets: buy from the operator, cheapest first

For every train leg, compare **each operator's own shop** (e.g. České dráhy `cd.cz`, ÖBB `oebbtickets.at`, PKP Intercity / Koleo, LTG Link, SŽ) and report the cheapest. IDOS and Trainline are timetables/resellers, not the source. On 6 Oct the same rj 251 Prague→Graz was **ČD 1,245 CZK (≈€51, confirmed on cd.cz) vs ÖBB €36.30**. bahn.de lists trains outside Germany but can't price them. Also ask Google ("train <A> to <B> <date>"): its "Transport websites" box names the first-party sellers.

## The traveller

- **The user is male.** Never suggest, price or list **female-only** dorms, rooms or hostels (e.g. "Female Dormitory", GIRLSTEL, Women's Only Hostel). Filter them out of every sweep, and when a hostel's only free beds are female-only, treat it as **sold out**.
- Travels solo: always search for **1 adult**.
- **Location floor: Booking location score ≥ 9.2** (user, 8 Dec 2026; 9.4+ preferred). A bed below 9.2 is not a pick, even when it's cheaper; list it only as a ⚠️ fallback. Where a property isn't on Booking, use Hostelworld's location rating (it runs high) and say so. The one exception is an airport night, where closeness to the terminal counts more.
- **An international crowd is a big plus (user, 19 Dec 2026: "popularity, meaning potentially more intl travelers is a huge plus since im not a spanish speaker").** Among the beds that pass the location floor and the review check, prefer the hostel that many foreign travellers use, and say how you know: the reviewers' nationalities and languages, the share of solo travellers and the number of recent reviews. Also read the stay itself (user, 19 Dec 2026: "hostelworld has whos' staying, you can use that as a measurement of popularity also how tight bookings are is lso a good indicator"): how many Hostelworld bookers are staying and where they are from, and how many dorm beds are left against the beds the hostel sells. A hostel down to its last beds weeks ahead is in demand, and it also has to be booked first. Measure it for every candidate ([recipes/lodging.md](recipes/lodging.md#who-stays-there-reviewer-nationalities-languages-solo-share)) and put the figures next to the price in the guide. A quiet place that mostly local families use ranks below a hostel with an English-speaking crowd, even when it is a little cheaper or scores a little higher. It does not override the location floor, bad reviews or the no-party rule.
- **Avoid taxis (user, 8 Dec 2026: "avoid taxi if possible").** Plan every arrival, departure and day trip on foot or by public transport: metro, city bus, minibus/colectivo, the hostel's own pickup, or a shared tourist shuttle where the user has OK'd one. Give the line, stop and fare. A taxi (or Uber) is the fallback only: a pre-dawn start with no transit, a road with no service, or a night arrival where walking isn't safe. Say why it's needed, and still name the public option if there is one. When vetting beds, a pick a walk or one bus from the bus terminal or airport beats one that needs a taxi.

## Private-room sweeps: read the room list, not the card

A search card (Booking, Chase, Agoda) shows only the property's **cheapest unit**. Hostels therefore look like €20 dorms, and their private twins never surface. On 7 Oct this hid Rynek 30's $80 private twin and VICE CITY's €54 twin. For private-room searches:
1. Include hostels (`ht_id=203`) and cheap aparthostels.
2. Fetch every candidate's room table (Booking `#hprt-table`; Chase `hotel/rooms/rates`).
3. Keep the cheapest room whose name has no dorm / bed in / bunk / women / female.
4. Rank on that price.

## Lodging prices: triple-check every city

Booking.com is not always the cheapest. In Białystok (6 Oct 2026), Chase Travel was €30 cheaper on the same property. For each city, before recommending a bed:

1. **Google Hotels first, as the index.** It lists Booking, Expedia, Hotels.com, Priceline, Agoda and the property's own site. Follow "Visit website" for direct rates. **Do this step; don't start from a Booking sweep (user, 3 Dec 2026: "why didn't you use google maps/hotel to index hostel selections?").** A Booking-only sweep misses properties that aren't on Booking, or that sit outside its price bands and score filter, and it misses cheaper own-site rates.
2. **Booking.com** (with Genius) is the source for review distribution and the location score, which are the quality filters. Price it twice, on the desktop site and with a phone profile: some properties carry a **mobile-only price** below the Genius one (user, 19 Dec 2026: "sometimes mobile app gives better discount"; Soley in Pucón $69 against $76). The Booking app gives that same price to the cent, so quote the app's figure. [How](recipes/lodging.md#bookingcom).
3. **Chase Travel** (while the $100 hotel credit lasts). Create the search with **1 adult**, because the UI defaults to 2.
4. **Expedia / Hotels.com / Priceline / Agoda** where Google omits them.
5. **Hostelworld**, for hostels, at all three of its prices: the desktop one, the **Mobile Deal** its mobile website gives (often 10% off dorm beds; user, 19 Dec 2026: "hostelworld how would check mobile pricing?") and the **app price**, which adds an app-only 5–20% at some hostels. One tool call reads all three. [How](recipes/lodging.md#hostelworld-ids--city-availability).

Two more rules for step 1, with their tool chain in [recipes/lodging.md](recipes/lodging.md#workflow-index-price-and-rank-beds):

- **Location = travel time to the stop's plan, not only the score.** Route every candidate bed to the plan's stops and compare total hours over the stay. In Rio, Vila Urca's 9.7 location score hid that it has no metro (14.6 h against Discovery's 11.3 h). Put the resulting map in the guide's *Where to sleep* section.
- **Neighbourhood first, then hostels near its stop** (user, 3 Dec 2026: "identify a neighbourhood … use transit stop / landmark or centre as guidance to search for hostels nearby").

**Every hostel price in a guide includes the mobile and app promotions (user, 19 Dec 2026: "make sure all hostel pricing include mobile/app promotions").** Say which price it is ("on a phone or in the app", "in its app") and keep the computer price beside it.

Report the cheapest channel per property. Match properties across channels by name.
