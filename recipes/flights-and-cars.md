# Recipes: flights (cash fares) and rental cars

Site-by-site recipes for [AGENTS.md](../AGENTS.md)'s **API first** rule: endpoint, payload, parsing, gotchas and the tool that runs it. Paths that start with `tpl/` are under `~/.local/share/cdp-tools/` (a private repo). Add a recipe as a new `## ` section, list it in the AGENTS.md index, and commit on `main`.

## Flight fares, any airline

Google Flights `FlightsFrontendService/GetShoppingResults` replayed from a google.com tab (leg at `inner[1][13][0]`; stops `1` = nonstop; currency comes from the `x-goog-ext-259736195-jspb` header)

## Flight fares, Oct 2026 change

Google Flights' BotGuard token is now bound to the request body: a *modified* `GetShoppingResults` replay returns `["wrb.fr",null,…,[13]]` (error 13). Don't work around it. Load one real search page per query instead: `https://www.google.com/travel/flights/search?tfs=<base64url protobuf>&curr=USD` (Info{3: FlightData{2:'YYYY-MM-DD', 13:{2:'FCO'}, 14:{2:'SEA'}}, 8:1, 9:1, 19:2}) and parse that page's own response. Tool: `~/.local/share/gf-batch/gf-pages.mjs` (`JOBS='[[o,d,date],…]'`, `HARD=` ms; about 8 s per query). The free-text `?q=Flights to…` URL now lands on the Explore page and runs no search. **14 Dec 2026: don't render or wait at all.** The search page's own HTML already holds the results (`AF_initDataCallback` `ds:1`, same layout as GetShoppingResults), while the later GetShoppingResults call now parses to nothing (gf-pages.mjs returned 0 flights). Use `~/.local/share/gf-batch/gf-ssr.mjs` (`JOBS=`, `CONC=4`): it `fetch`es the tfs= pages from a google.com tab in parallel and parses the HTML; 6 searches in 0.75 s

**`LEGS=1` (1 Jan 2027)** makes `gf-ssr.mjs` also return every leg (flight number, airports, times, aircraft), so a cheap fare can be matched with the flights an award uses.

**18 Dec 2026: a soft block looks like "no flights".** After about 150 `gf-ssr.mjs` searches in one session, every search came back as a normal-size page with `n=0` and no `/sorry/` page. The session had stopped resolving airports: the `tfs=` link loads the blank search form (date kept, airports dropped) and the form's own airport box answers "No matching locations found". It was still blocked 45 minutes later; how long it lasts is not known. Don't retry in a loop. Price on the airline's own site (Copa and Sky recipes) and use Kiwi to find routes and days: `J='[[o,d,start,end],…]' python3 gf-batch/kiwi-batch.py` (Kiwi's public GraphQL, a date range per route in one call, `RECHECK` = self-transfer; its prices ran 8–16 % above the airlines' own). `HAND=1` prices one cabin bag in (the default price has none). `FIRST=CM220 LIMIT=60` also lists every itinerary whose first flight is that one, which finds the cheapest through ticket that starts on a given flight. Kiwi has gaps: it lists no Copa fare to David, and its BoA price leaves out the taxes (the BoA recipe).

## A link to one exact flight, with every seller's price

`https://www.google.com/travel/flights/booking?tfs=<base64url protobuf>&curr=USD&hl=zh-CN` opens Google's booking page with the flights already chosen: the airline's own fares (bag, change and refund rules) and each agency's price. "Continue" lands on the airline's checkout with the same flights (tested 22 Dec 2026 on Korean Air and Delta, prices to the dollar). `hl=` sets the page's language, which suits a page for someone else.

- Tool: `tpl/gf-booking-link.mjs`. It exports `link(pax, [[from, to, "YYYY-MM-DD", "KE54"], …])`, and run through `pw.mjs` (`JOBS='[[label, pax, segments],…]' CONC=3`) it also lists the sellers. Each segment carries its own local departure date, zero-padded: `2027-1-6` opens the blank search form.
- **Read the sellers before quoting a connecting fare.** Kona → Honolulu → Seoul → Shanghai showed at $858 in the search, but only small agencies sold it; Korean Air's own price was $5,364. The search results give no hint of this.

## Booking.com Flights (a cross-check of Google's fares)

One-way fares from `flights.booking.com` (1 Jan 2027). Plain curl gets an HTTP 429 page, so each search is one page load in the agent Chrome: open `https://flights.booking.com/flights/<O>.AIRPORT-<D>.AIRPORT/?type=ONEWAY&adults=1&cabinClass=ECONOMY&from=<O>.AIRPORT&to=<D>.AIRPORT&depart=YYYY-MM-DD&sort=CHEAPEST&selected_currency=USD&lang=en-us` and keep the answer of the page's own `GET /api/flights/?…` → `flightOffers[].{priceBreakdown.total, segments[0].legs[]}`. Tool: `tpl/bk-flights.mjs` (`J='[["SEA","SCL","2027-01-11"],…]'`, about 15 s a search; seven searches ran without a challenge).

- It is a reseller: on the seven routes compared on 1 Jan it matched Google within $5 or came out dearer (Vancouver → Santiago $344 against $343; an Air Canada ticket $453 against $437 on the airline's site). Its use is the odd mix of airlines Google doesn't sell as one ticket (Seattle → Santiago at $602 on Frontier + Arajet, 36 h).
- The bag field reads "0 cabin" even for fares that include a cabin bag. Take the bag rule from the airline or from `tpl/gf-booking-link.mjs` with `RAW=1`.

## Flight price calendar (cheapest day, ~2 months per route)

**Don't query one date at a time.** Load one real search page per route and click the departure field. The page then fetches `FlightsFrontendService/GetCalendarPicker` with ~60 days of one-way prices: `["YYYY-MM-DD",null,[[null,<USD>],…]]` per day. Read that response; don't replay it (BotGuard). Tool: `~/.local/share/gf-batch/gf-calendar.mjs` (`JOBS='[[o,d,"YYYY-MM-DD"],…]'`; ~15 s per route). Then use `gf-pages.mjs` on the chosen date to see the actual flights. On 24 Nov it found Salvador→Porto Alegre at $138 on 1 Jan against $400 on 2 Jan

## Copa fares and the free Panama Stopover

**Price the through ticket before any one-way out of Panama.** Copa charges far more out of its hub than through it. On 18 Dec 2026, for mid-February: Panama → Santiago nonstop $1,034; San José → Panama → Santiago $293; the same ticket with a 4-night stop in Panama $346–364; San José → Panama alone $288. To Lima: $244, or $297 with the stop. The stop is 1–6 nights, at no extra fare (only Panama's taxes are added), and has to be on the ticket when it is bought.

The booking page takes the whole search in its URL and prints a 7-day price strip: `https://shopping.copaair.com/?roundtrip=false&adults=1&children=0&infants=0&date1=YYYY-MM-DD&date2=null&promocode=&area1=SJO&area2=SCL&advanced_air_search=false&flexible_dates_v2=false`, plus `&stopOverOD=1&stopOverTime=N` for the stop. Behind it is `GET api.copaair.com/ibe/booking/plan?departureAirport1=…&stopOverOD=1&stopOverTime=N`. The site sits behind Incapsula: `curl` gets 401, the agent Chrome loads it. Keep the count low: on 18 Dec 2026, after about 30 page loads in three hours, the site began answering the agent Chrome with a DataDome captcha (`geo.captcha-delivery.com`). Stop there; a captcha goes to the user. Tool: `tpl/copa-strip.mjs` (`J='[[o,d,"YYYY-MM-DD",nights],…]'`, one tab, about 15–30 s a search). The strip gives only the cheapest price per day, and that price is often a flight at a bad hour: on 18 Dec 2026 every $275 Santiago → San José flight left between 01:17 and 05:32, and the one daytime flight (12:26 → 18:35) cost $347; southbound the $293 flights landed in Santiago between 00:24 and 05:59. So read the times before quoting a fare: `tpl/copa-list.mjs` (`U=<the search URL>`) lists every itinerary on the page with its flight numbers, times and price. Price the stop before ruling a ticket out on its hours: with a Panama Stopover the daytime flight can cost the same as the pre-dawn ones (10 Feb 2027: the 12:26 from Santiago was $329 with a 2- or a 6-night stop, against $347 with none). The onward flight is offered only N × 24 h or more after the landing, so a 17:11 arrival means an evening flight out. A ticket that starts or ends inside Panama may get no such price: Santiago → David was $1,017 and David → Santiago $1,140, with or without the stop. That is not a rule, though. From Santa Cruz (Bolivia), on 18 Dec 2026, a ticket to David priced at through-fare level: **$425.55 with a 2-night Panama Stopover** on Copa's own page (CM220 + CM28), against $665 for Santa Cruz → Panama City alone. So before buying a ticket that ends in Panama City, always price the ticket to David and to other onward cities (Bogotá was the cheapest, $301 on Kayak).

**The cheap onward city changes with the origin, and the fares move fast (18 Dec 2026, from Lima).** Lima → Panama City alone was $256 on 14 Dec and **$811.49** four days later. The David ticket that worked from Santa Cruz did not work from Lima: $792.89–863.69 with the 2-night stop. The through ticket **Lima → Panama City → San José with a 6-night Panama Stopover was $267.82** on Copa's own page (CM760 13:20 → 17:08, then CM460 six days later). So price several onward cities and several stop lengths from each origin, and say in the plan what happens to the onward flight (flown, or left unflown: the second is outside Copa's fare rules, so cabin bags only). An unflown onward flight still serves as the proof of onward travel that Panama asks for.

**Fewer page loads.** `tpl/copa-both.mjs` (`J='[["label","<search URL>"],…]'`) returns the 7-day strip and every itinerary from one load, in place of `copa-strip` + `copa-list`; it stops at the first captcha. `tpl/copa-full.mjs` (`U=<search URL> OUT=<path prefix outside the repo>`) saves the page text, a tab screenshot and the page's own `ibe/booking/plan` answer, which names the price of each fare brand.

**Survey with Kayak, confirm on Copa (18 Dec 2026).** Google Flights lists no Copa flights at all (Santa Cruz → Panama, San José → Panama and Panama → David all came back without Copa), and Kiwi misses many Copa routes (it has no David fare) and runs 10–16 % above. To see what Copa sells from a city, load Kayak filtered to Copa (`fs=airlines=CM`, the next recipe), one page per onward city, then confirm the chosen ticket on Copa's own page. An agency cannot build the stopover fare: Kayak's multi-city Santa Cruz → Panama + Panama → David two days later was $782, against the $425.55 above.

**Copa's rules pages and notices (check-in times, terminals).** `www.copaair.com` answers plain curl with 401, pages and PDFs alike. Read a page with `tpl/pagetext.mjs` in the agent Chrome, and fetch a PDF under `/assets/` from that tab with `tpl/tab-fetch.mjs` (`PAGE=<any Copa page> U=<the PDF> OUT=file`). The check-in table is on `https://www.copaair.com/en-us/travel-information/airports-information/` (19 Dec 2026: domestic flights, counter opens 1 hour and closes 45 minutes before departure, gate closes 10 minutes before). The same captcha budget applies as for the fare pages: a handful of loads a day.

## Kayak filtered to one airline (Copa; when Google Flights and Kiwi miss it)

Kayak carries airlines that Google Flights and Kiwi leave out. Load one results page per route and day: `https://www.kayak.com/flights/VVI-BOG/2027-02-10?sort=price_a&fs=airlines=CM`. `fs=airlines=<2-letter code>` keeps one airline; a multi-city search is `/flights/VVI-PTY/2027-02-10/PTY-DAV/2027-02-12`. Nothing is replayed: wait until the list stops growing, then read the result cards (`[data-resultid]`). Each card reads `11:45 am – 8:12 pm Copa Airlines 1 stop PTY 2h 52m layover … 9h 27m VVI - BOG 1 $301 Economy Basic`: departure and arrival, airline, stops and layover, duration, route, Kayak's bag icons (carry-on count, then checked count), price, fare brand. Tool: `tpl/kayak-flights.mjs` (`J='[["VVI","BOG","2027-02-10"],…]' AIRLINE=CM`; a job can also be `[label, full URL]`; 3 tabs at a time, about 30 s a page).

- Kayak prints times, not flight numbers. Match the times on the airline's own page; Kiwi and LifeMiles name the flights. The same Copa flight showed as 11:55 on the nonstop row and 11:45 on connecting rows, so read the time on the ticket.
- A Kayak price is an agency's price: a lead until the airline's own page confirms it.
- One page per onward city finds the cheapest through ticket on a given first flight. From Santa Cruz on 10 Feb 2027: Bogotá $301, Cali $340, Medellín $368, San José $375, David $426, Panama City itself $665. `gf-batch/kiwi-batch.py` with `FIRST=CM220` does the same on Kiwi for the routes it has.
- 39 pages in batches of four drew no captcha on 18 Dec 2026. On a captcha or bot page the tool stops and says so; a captcha goes to the user.

## BoA (Boliviana de Aviación) fares

BoA's own site prices in USD and needs no clicking, but the search can't be sent by `curl`. Two steps, both from the browser:

1. From a `www.boa.bo` tab, read the page's hidden `__RequestVerificationToken` input and `POST /api/Reserve/GetReserveComponent` (the home form's own call) with the header `RequestVerificationToken: <token>` and the JSON body `{language:'en', componentType:'AVA', behabiorCode:'TK', AvailabilityComponent:{from:'SRE', to:'VVI', paxDetails:[{seats:1, paxType:'ADT'}], departureDate:'YYYY-MM-DD', CFF:'2'}, ValidationTime:2000}`. The answer's `data` is a one-time URL on `ef.boa.bo:5097`.
2. Open that URL. The booking flow then calls `/Api/Availability/Upsell` and `/Api/Availability/Calendar` itself. Read those two answers with `page.on('response')`; called by hand they return "not a valid Base-64 string".

Parsing: `Upsell.AvailabilityPlusValuationsShortResult` is a JSON string. Inside it, `ResultAvailabilityPlusValuationsShort.vuelosYTarifas` has `Vuelos.ida.Item.vuelo[]` (one row per flight leg: `linea` + `num_vuelo`, `origen`, `hora_salida`, `destino`, `hora_llegada`; legs with the same `num_opcion` form one itinerary) and `Tarifas.TarifaPersoCombinabilityIdaVueltaShort[]` (one row per fare: `totalAmount` is the price with taxes, `totalTaxes` the taxes; `IVs.IV[].I` names the itineraries it applies to and `IDisponibility` the seats left, 9 at most; `FaI` points at `familyInformation`, the fare family). `Upsell.TariffRules` lists what each family includes. `Calendar.CalendarResult` is a 7-day strip of cheapest prices. Tool: `tpl/boa-fares.mjs` (`J='[["SRE","VVI","2027-02-09"],…]'`, one tab, about 25 s a search).

- **Kiwi's price for a BoA flight is BoA's fare before taxes.** Sucre → Santa Cruz was $68 on Kiwi and $79.50 on boa.bo ($68.00 + $11.50 of taxes) on 18 Dec 2026. Google Flights' booking page listed agencies at $56–62 for the same flight (not opened).
- The family sold on that domestic route was Flex: a personal item, a 7 kg cabin bag and 2 × 23 kg hold bags, so a backpack over 7 kg is checked free.
- A change of plane at Cochabamba more than doubles the price ($154–193 against $79.50 nonstop), so the nonstop's hour decides the day.
- Ecojet's site did not resolve on 18 Dec 2026, and Kiwi and Google Flights listed only BoA on Sucre → Santa Cruz.

## Air Panama fares (Panama City's Albrook airport to David and other domestic airports)

Air Panama flies inside Panama from Albrook (Marcos A. Gelabert, code `PAC`), not from Tocumen. Its booking engine is Zenith (TTInteractive) at `fo-latam.ttinteractive.com/Zenith/FrontOffice/airpanama/en-GB`, behind DataDome: `curl` gets a captcha page, the agent Chrome loads it with no challenge. The search is a GET of the page's own `vueApp.urls.SearchFlightsAction` (it carries a per-session `__cnv` token) plus `&json=<search criteria>`. The criteria that vary are `OriginDestinations:[{DataIdOrigin, DataIdDestination, DateTime:'YYYY-MM-DDT00:00:00'}]`, `TravelerTypes:[{DataId:<adult>, TravelerCount:1}]`, `TripType:'oneWay'` and `ExtendedSearchDayCount` (± days); the rest is copied from the page's `vueApp.searchModel`. Airport DataIds come from `/Zenith/FrontOffice//airportsJson.ashx?idC=4136&c=en-GB` (PAC 10422, DAV 6721). The flights and every brand's price come back as HTML in `FlexibleFlightStaticAjax/FlexibleFlightListLoadSelectedDays`: per flight a `Flight information` block (times, `7P 670`, aircraft), then one panel per brand (BASSIC, PLUS, PREMIER) with its rules and price. Tool: `tpl/airpanama-fares.mjs` (`O=PAC D=DAV DATE=YYYY-MM-DD`, one tab, two page loads, about 25 s).

- **The cabin limit is 6 kg** (43 × 34 × 16.5 cm), so a travel backpack is a paid checked bag. On Basic the first piece (18 kg) is $25 + 7 % tax = $26.75: Basic $70.34 + bag = $97.09, still $30 below Plus ($127.12, bag included) on 18 Dec 2026.
- Inside a brand's rules the engine quotes fees ("$35 per unit", "$5.00 per additional kilogram"). The fare is the amount printed in two parts (`$ 70 .34`).
- The published timetable page lists flights that are not on sale on a given day (its 13:30 was missing on a Friday). Trust the engine.
- Not read: the checkout (where the bag is added, any airport tax). Albrook's air terminal is about 3.9 km from Albrook Metro, across the runway.

## LATAM fare brands (Basic / Light / Full) + bag rule

Google Flights shows only the cheapest fare and often says "1 free carry-on" when LATAM's **Basic** (South America) includes only an under-seat bag. Load LATAM's own results page `latamairlines.com/py/es/ofertas-vuelos?origin=ASU&destination=MVD&outbound=YYYY-MM-DDT12%3A00%3A00.000Z&inbound=null&adt=1&chd=0&inf=0&trip=OW&cabin=Economy&redemption=false&sort=RECOMMENDED` (any country path works; prices in USD) and read its own `GET /bff/air-offers/v2/offers/search` response with `page.on('response')`: `content[].summary.{flightCode, origin.departure, destination.arrival, stopOvers, brands[].{brandText, price.amount, seatsRemaining.count}}`. Light (+$25 on ASU→MVD, 4 Dec) adds the 12 kg cabin bag. Tool: `~/.local/share/cdp-tools/tpl/latam-fares.mjs` (`J='[["ASU","MVD","2026-12-23"]]'`, ~20 s per search)

Seen on 18 Dec 2026:

- **"Access Denied" after a quick burst.** Several searches in a row were answered with an HTML "Access Denied" page in place of the JSON. Each one answered when retried slowly, one at a time. The tool now reports a refused search, waits 25 s, retries it once, and pauses 8 s between searches (`PAUSE=`, `RETRYWAIT=`). Keep LATAM to one tab; don't run parallel lanes. On 1 Jan 2027 it refused after about 8 searches in 5 minutes, and a retry after 25 s was refused too: leave it for half an hour. `STOP=1` ends the run at the first refusal.
- **The country path sets the currency.** `/cl/es/` prices Chilean domestic flights in CLP (Santiago → Temuco, 10 Feb 2027: Basic CLP 40,990, Light CLP 66,277); `/py/es/` prices in USD. Pick it with `CC=cl` (default `py`).
- **It also changes the price: read both before you quote a fare (1 Jan 2027).** Same flights, same minute, Light fare: Santiago → Puerto Natales CLP 102,647 (≈ $100) on `/cl/` against $128.90 on `/py/`; Punta Arenas → Puerto Montt ≈ $131 against $149; Temuco → Calama the other way round, ≈ $138 against $129.80. Compare a fare with an older reading only when both came from the same site.
- A route or date LATAM does not sell comes back as `n: 0`, or as `no offers response` with the page's text. Read that text before calling it a block.

## Sky Airline fares (Chile, Peru)

Sky's sale page takes the search in its URL: `https://initial-sale.skyairline.com/es/chile?origin=SCL&destination=ZCO&departureDate=YYYY-MM-DD&arrivalDate=YYYY-MM-DD&flightType=OW&ADT=1` (also the link to give the user). The page POSTs `api.skyairline.com/farequoting/v1/search/flight?stage=IS` with an API key in the header `ocp-apim-subscription-key`, plus `homemarket` and `channel`. Take those headers from the page's own request at run time, then replay the POST from the same tab with a new body for each search: `{cabinClass:'Economy', pointOfSale:'CL', searchType:'BRANDED', itineraryParts:[{origin:{code:'SCL'}, destination:{code:'ZCO'}, departureDate:{date:'YYYY-MM-DD'}}], passengers:{ADT:1, CHD:0, INF:0, PET:0}}`. The answer's `itineraryParts[0][]` holds one row per itinerary: `segments[].{flight.flightNumber, origin, departure, destination, arrival}`, `connectionInformations[].duration`, `seatsRemaining.count` and `fares[].{brandId, total.amount}` in CLP. Brands: `ZO` Zero (under-seat bag only), `LT` Light (adds the cabin bag), then `ED`, `PL`, `MF`. Tool: `tpl/sky-fares.mjs` (`J='[["SCL","ZCO","2027-02-10"],…]'`; about 15 s for the first search, 2 s for each one after).

- A route Sky does not fly answers with no itineraries (Santiago → Pucón airport, January 2027). That is "no route", not a block.
- Light was CLP 20,000–21,000 above Zero on Santiago → Temuco (10 Feb 2027: Zero 40,990–45,990, Light 60,990–66,990). Compare Light with LATAM's Light and with JetSMART + its LIGHT bundle.
- A Sky ticket with a change in Santiago holds the connection. On Punta Arenas → Calama (27 Jan 2027) two separate tickets saved only $15–19.

## JetSMART fares and bag bundles

Load `https://booking.jetsmart.com/Flight/InternalSelect?o1=SCL&d1=ZCO&dd1=YYYY-MM-DD&ADT=1&CHD=0&INF=0&r=false&s=true&mon=true&cur=CLP&culture=es-CL`. It stores the search in the session and lands on `/V2/Flight`. Then `fetch` from that tab:

- `GET /api/Flight/FlightPageData?withTax=true&isMobile=false` → `Outbound.Flights[].{FlightNumber, DepartureTime, ArrivalTime, BaseNormalPrice, BaseDcPrice, SellKey, Legs[]}`. `BaseNormalPrice` is the price to pay, with taxes; `BaseDcPrice` needs the paid discount club.
- `GET /api/Flight/SearchBundles?sellKey=<that flight's SellKey, only its spaces encoded>&withTax=false` → `NormalBundles[].{DisplayName, BundleSSRs, UnFormattedPriceDifference}`: what each bundle adds and costs on top. The codes in `BundleSSRs` are named in `FlightPageData.BundleSsrSettings`.

Tool: `tpl/jetsmart-fares.mjs` (`J='[["SCL","ZCO","2027-02-10"],…]' BUNDLES=1`, about 15 s a search).

- **The headline fare has only an under-seat bag** ("Bolso o mochila pequeña", 10 kg). The cabin bag ("Equipaje de mano") comes with the LIGHT bundle, priced per segment and per passenger on top of the fare: + CLP 17,000 on Santiago → Temuco for 10 Feb 2027 (fare CLP 28,122), + CLP 21,400–23,300 on the January flights read on 18 Dec 2026. Whether tax is added to the bundle at checkout was not read.
- `SearchBundles` without `&withTax=false` answers "Internal server error". The page's own "Tarifa desde" price is before taxes.
- The page's destination list shows where JetSMART does not fly (no Pucón, no Punta Arenas).

## SANSA fares (Costa Rica domestic; also Managua and Bocas del Toro)

SANSA's site (`flysansa.com`) is an AeroCRS booking engine behind Incapsula: `curl` gets a block page for the results path, the agent Chrome loads it. The whole search is in the path, which is also the link to give the user: `https://www.flysansa.com/flight-results/<FROM>-<TO>/<YYYY-MM-DD>/NA/1/0/0` (`NA` = no return date, then adults / children / infants). The flights are rendered into the page, one block per flight (times, "Non stop" or "Via Liberia", `FLIGHT RZ1114`, `PRICE FROM $ 107`), under a two-week "Price from" strip. `GET /controllers/general/destinations.php` from the same tab lists the airports. Tool: `tpl/sansa-fares.mjs` (`J='[["SJO","FON","2027-02-17"],…]'`, `DEST=1` adds the destination list; one page load a search).

- Airports on 18 Dec 2026: San José (SJO), Liberia, La Fortuna (FON), Tamarindo, Nosara, Cóbano, Quepos, Drake Bay, Puerto Jiménez, Golfito, Limón, Tortuguero, plus Managua and Bocas del Toro. Kiwi and Google Flights list none of these flights.
- Fares are flat: San José → La Fortuna was "from $107" on every day of a two-week strip in February 2027, and still $107 on two of six flights four days ahead in Christmas week (the others $137). So a SANSA flight can be decided a few days ahead.
- A route it does not fly returns no flights and an empty strip (Liberia → Managua, La Fortuna → Liberia). San José → Managua was one flight a day, 07:00 → 08:20, $219.
- Not read: the checkout (taxes, the bag allowance). The price is the page's "price from".

## Ryanair fares from one airport

`services-api.ryanair.com/farfnd/v4/oneWayFares` — one call, every route

## Alaska sales and standing deals

Sales and Atmos Members Day award deals are announced on the newsroom: `curl https://news.alaskaair.com/` and grep for sale / Members Day. Members Day is a short award sale with a fixed destination list (Dec 2026: 6 long-haul cities, Dec 2–5). The deals page's fare list is a public JSON feed: `curl 'https://www.alaskaair.com/retaincontent/retrostack/api/flight-deals?airportCode=SEA'` → `deals[].{to.code, to.region, fareClass, price, points, travelStartDate}`. It holds the lowest 7-day round trip per route and cabin within 180 days, so it is **not a sale** (6 Dec: GUA Saver $603 round trip in late January). **Hawaiian-branded offers** (e.g. the Hawaiʻi Double Points promo, 9 Dec 2026) live on `hawaiianairlines.com/content/deals-and-offers/<slug>`: that page renders blank in a background tab, but a plain `curl` of it holds the full terms in its embedded JSON (`"classname":"body-2xs fineprint"` text nodes)

## Rental cars (any airport; peak weeks)

Kayak results page, one per search: `kayak.com/cars/<PU>[/<DO>]/YYYY-MM-DD-HHh/YYYY-MM-DD-HHh?sort=price_a`. Read the cards with `~/.local/share/cdp-tools/tpl/cars/kayak-cards.mjs` (`J='[[key,url],…]' HARD=400000`): price, rental company (logo alt `Car agency: X`), pick-up type, cancellation terms. `kayak-deal.mjs` opens a deal to show the broker's terms. **At peak times, price one-way splits between the island's airports:** Big Island at Christmas 2026 was $2,642 for one KOA car, but KOA → ITO + ITO → KOA (swapped on a Hilo day) came to $1,354 (Car Rental 8, a broker that names the company only after booking) or $2,129 (Hertz). Costco Travel's form works by script (`costco-search.mjs`; pick suggestions with ArrowDown+Enter, times like `01:00 PM`; its noon label differs); Discount Hawaii's hub API is `GET hub.discountusacarrental.com/api/search/?location=…&pickup_date_time=…` (`dh-search.mjs`); Turo: `POST turo.com/api/v2/search` (`turo.mjs`; `avgDailyPrice` is before fees). All three were dearer than Kayak that week

## 4WD jeep rentals on Hawaiʻi Island (the Mauna Kea summit road)

The big agencies' contracts ban unpaved roads, and the summit road needs 4WD with low range. Two companies in Kailua-Kona allow it, both on Hulikoa Drive by the airport; Hilo has none (Dec 2026).

**Hawaii Lifted Jeep Rentals** runs its own WordPress booking plugin: `POST https://www.hawaiiliftedjeeprentals.com/wp-admin/admin-ajax.php` with `action` and the `nonce` from `var HLJR` in the booking page. curl gets 403 even with the nonce, so call it from a tab on the page: `tpl/cars/hawaii-lifted.mjs` (`SPECS='["2027-01-05,06:30,2027-01-05,21:30"]'` lists every class with price and stock; add `CLS=71 SETS='{"none":[],"liability":[81]}' COUPON=…` for checkout totals). The calls are read-only.

- Actions: `hljr_get_dates_config` (locations, opening hours, class names), `hljr_validate_dates` (classes, prices, stock), `hljr_get_charges` (extras and cover), `hljr_calculate_price` (the total). Arrays go as `additional_charges[]`.
- The season of the **pick-up date** sets the day rate: $600–800 a day from 22 Dec to 3 Jan, $210–350 from 4 Jan. Price the days on both sides of a holiday.
- No minimum rental. A rental of up to 26 hours still counts as one day.
- The total adds a $7.50-a-day rental tax, a 3% card fee, a 1.5% service fee, a $3.57 insurance check and 4.712% tax: $280 becomes $318.64. Cover is extra unless the renter proves a personal policy with comprehensive and collision (liability $37.99 a day, id 81; CDW $59.99, id 80).
- The live campaign code is in the booking page as `window.hljrcCodes` (ALOHA15, 15% off, in Dec 2026). A booking made with a code can't be refunded. The charges call also returns codes that belong to named groups and people: don't use those.
- Dated link (it fills the form; checked): `/book-jeep/?pick_up_location=2&return_location=2&pick_up_date=YYYY-MM-DD&return_date=YYYY-MM-DD&pick_up_time=HH:MM&return_time=HH:MM&coupon_code=…`. Location 2 is Kona, 5 is Līhuʻe.
- Its contract allows "state or county-maintained" roads at the renter's risk, names the Mauna Kea summit as allowed, and gives no cover at Green Sand Beach or Makalawena.

**Big Island Jeep Rental** sells through Checkfront: `https://bigislandjeeprental.checkfront.com/reserve/?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`. curl gets 403 on the inventory call, so read the page with `tpl/cars/checkfront-list.mjs` (`J='[[key,url],…]'`). **The list is not proof that a short rental can be booked:** it showed single days as available at $133.50–148.50, but "Book Now" answered "A minimum of 3 Days required". Shorter rentals are by text only. Clicking "Book Now" on a valid range holds the Jeep for 15 minutes, so don't click it to read a price. Drivers must be 25; a full refund runs to 48 hours before.

**Turo:** `tpl/cars/turo.mjs` runs the search (`makes=Jeep` in the URL), and `tpl/cars/turo-listing.mjs` reads one listing's price and "Rules of the road". All 34 Jeeps in Kona (5 hosts) carried "No off-roading" and none named Mauna Kea, so a Turo Jeep needs the host's written permission. The detail API returns `description` and `guidelines` as null to a signed-out session.

