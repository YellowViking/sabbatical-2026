# Recipes: flights (cash fares) and rental cars

Site-by-site recipes for [AGENTS.md](../AGENTS.md)'s **API first** rule: endpoint, payload, parsing, gotchas and the tool that runs it. Paths that start with `tpl/` are under `~/.local/share/cdp-tools/` (a private repo). Add a recipe as a new `## ` section, list it in the AGENTS.md index, and commit on `main`.

## Flight fares, any airline

Google Flights `FlightsFrontendService/GetShoppingResults` replayed from a google.com tab (leg at `inner[1][13][0]`; stops `1` = nonstop; currency comes from the `x-goog-ext-259736195-jspb` header)

## Flight fares, Oct 2026 change

Google Flights' BotGuard token is now bound to the request body: a *modified* `GetShoppingResults` replay returns `["wrb.fr",null,…,[13]]` (error 13). Don't work around it. Load one real search page per query instead: `https://www.google.com/travel/flights/search?tfs=<base64url protobuf>&curr=USD` (Info{3: FlightData{2:'YYYY-MM-DD', 13:{2:'FCO'}, 14:{2:'SEA'}}, 8:1, 9:1, 19:2}) and parse that page's own response. Tool: `~/.local/share/gf-batch/gf-pages.mjs` (`JOBS='[[o,d,date],…]'`, `HARD=` ms; about 8 s per query). The free-text `?q=Flights to…` URL now lands on the Explore page and runs no search. **14 Dec 2026: don't render or wait at all.** The search page's own HTML already holds the results (`AF_initDataCallback` `ds:1`, same layout as GetShoppingResults), while the later GetShoppingResults call now parses to nothing (gf-pages.mjs returned 0 flights). Use `~/.local/share/gf-batch/gf-ssr.mjs` (`JOBS=`, `CONC=4`): it `fetch`es the tfs= pages from a google.com tab in parallel and parses the HTML; 6 searches in 0.75 s

**18 Dec 2026: a soft block looks like "no flights".** After about 150 `gf-ssr.mjs` searches in one session, every search came back as a normal-size page with `n=0` and no `/sorry/` page. The session had stopped resolving airports: the `tfs=` link loads the blank search form (date kept, airports dropped) and the form's own airport box answers "No matching locations found". It was still blocked 45 minutes later; how long it lasts is not known. Don't retry in a loop. Price on the airline's own site (Copa and Sky recipes) and use Kiwi to find routes and days: `J='[[o,d,start,end],…]' python3 gf-batch/kiwi-batch.py` (Kiwi's public GraphQL, a date range per route in one call, `RECHECK` = self-transfer; its prices ran 8–16 % above the airlines' own).

## Flight price calendar (cheapest day, ~2 months per route)

**Don't query one date at a time.** Load one real search page per route and click the departure field. The page then fetches `FlightsFrontendService/GetCalendarPicker` with ~60 days of one-way prices: `["YYYY-MM-DD",null,[[null,<USD>],…]]` per day. Read that response; don't replay it (BotGuard). Tool: `~/.local/share/gf-batch/gf-calendar.mjs` (`JOBS='[[o,d,"YYYY-MM-DD"],…]'`; ~15 s per route). Then use `gf-pages.mjs` on the chosen date to see the actual flights. On 24 Nov it found Salvador→Porto Alegre at $138 on 1 Jan against $400 on 2 Jan

## Copa fares and the free Panama Stopover

**Price the through ticket before any one-way out of Panama.** Copa charges far more out of its hub than through it. On 18 Dec 2026, for mid-February: Panama → Santiago nonstop $1,034; San José → Panama → Santiago $293; the same ticket with a 4-night stop in Panama $346–364; San José → Panama alone $288. To Lima: $244, or $297 with the stop. The stop is 1–6 nights, at no extra fare (only Panama's taxes are added), and has to be on the ticket when it is bought.

The booking page takes the whole search in its URL and prints a 7-day price strip: `https://shopping.copaair.com/?roundtrip=false&adults=1&children=0&infants=0&date1=YYYY-MM-DD&date2=null&promocode=&area1=SJO&area2=SCL&advanced_air_search=false&flexible_dates_v2=false`, plus `&stopOverOD=1&stopOverTime=N` for the stop. Behind it is `GET api.copaair.com/ibe/booking/plan?departureAirport1=…&stopOverOD=1&stopOverTime=N`. The site sits behind Incapsula: `curl` gets 401, the agent Chrome loads it. Tool: `tpl/copa-strip.mjs` (`J='[[o,d,"YYYY-MM-DD",nights],…]'`, one tab, about 15–30 s a search). The strip gives only the cheapest price per day, and that price is often a flight at a bad hour: on 18 Dec 2026 every $275 Santiago → San José flight left between 01:17 and 05:32, and the one daytime flight (12:26 → 18:35) cost $347; southbound the $293 flights landed in Santiago between 00:24 and 05:59. So read the times before quoting a fare: `tpl/copa-list.mjs` (`U=<the search URL>`) lists every itinerary on the page with its flight numbers, times and price.

## LATAM fare brands (Basic / Light / Full) + bag rule

Google Flights shows only the cheapest fare and often says "1 free carry-on" when LATAM's **Basic** (South America) includes only an under-seat bag. Load LATAM's own results page `latamairlines.com/py/es/ofertas-vuelos?origin=ASU&destination=MVD&outbound=YYYY-MM-DDT12%3A00%3A00.000Z&inbound=null&adt=1&chd=0&inf=0&trip=OW&cabin=Economy&redemption=false&sort=RECOMMENDED` (any country path works; prices in USD) and read its own `GET /bff/air-offers/v2/offers/search` response with `page.on('response')`: `content[].summary.{flightCode, origin.departure, destination.arrival, stopOvers, brands[].{brandText, price.amount, seatsRemaining.count}}`. Light (+$25 on ASU→MVD, 4 Dec) adds the 12 kg cabin bag. Tool: `~/.local/share/cdp-tools/tpl/latam-fares.mjs` (`J='[["ASU","MVD","2026-12-23"]]'`, ~20 s per search)

## Ryanair fares from one airport

`services-api.ryanair.com/farfnd/v4/oneWayFares` — one call, every route

## Alaska sales and standing deals

Sales and Atmos Members Day award deals are announced on the newsroom: `curl https://news.alaskaair.com/` and grep for sale / Members Day. Members Day is a short award sale with a fixed destination list (Dec 2026: 6 long-haul cities, Dec 2–5). The deals page's fare list is a public JSON feed: `curl 'https://www.alaskaair.com/retaincontent/retrostack/api/flight-deals?airportCode=SEA'` → `deals[].{to.code, to.region, fareClass, price, points, travelStartDate}`. It holds the lowest 7-day round trip per route and cabin within 180 days, so it is **not a sale** (6 Dec: GUA Saver $603 round trip in late January). **Hawaiian-branded offers** (e.g. the Hawaiʻi Double Points promo, 9 Dec 2026) live on `hawaiianairlines.com/content/deals-and-offers/<slug>`: that page renders blank in a background tab, but a plain `curl` of it holds the full terms in its embedded JSON (`"classname":"body-2xs fineprint"` text nodes)

## Rental cars (any airport; peak weeks)

Kayak results page, one per search: `kayak.com/cars/<PU>[/<DO>]/YYYY-MM-DD-HHh/YYYY-MM-DD-HHh?sort=price_a`. Read the cards with `~/.local/share/cdp-tools/tpl/cars/kayak-cards.mjs` (`J='[[key,url],…]' HARD=400000`): price, rental company (logo alt `Car agency: X`), pick-up type, cancellation terms. `kayak-deal.mjs` opens a deal to show the broker's terms. **At peak times, price one-way splits between the island's airports:** Big Island at Christmas 2026 was $2,642 for one KOA car, but KOA → ITO + ITO → KOA (swapped on a Hilo day) came to $1,354 (Car Rental 8, a broker that names the company only after booking) or $2,129 (Hertz). Costco Travel's form works by script (`costco-search.mjs`; pick suggestions with ArrowDown+Enter, times like `01:00 PM`; its noon label differs); Discount Hawaii's hub API is `GET hub.discountusacarrental.com/api/search/?location=…&pickup_date_time=…` (`dh-search.mjs`); Turo: `POST turo.com/api/v2/search` (`turo.mjs`; `avgDailyPrice` is before fees). All three were dearer than Kayak that week
