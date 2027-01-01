# Recipes: trains, buses and ferries in Europe

Site-by-site recipes for [AGENTS.md](../AGENTS.md)'s **API first** rule: endpoint, payload, parsing, gotchas and the tool that runs it. Paths that start with `tpl/` are under `~/.local/share/cdp-tools/` (a private repo). Add a recipe as a new `## ` section, list it in the AGENTS.md index, and commit on `main`.

## Polish rail, all carriers (PKP IC, Polregio, FlixBus)

Koleo API from a koleo.pl tab: `GET api.koleo.pl/v2/main/stations/by_slug/<slug>` → id; `POST api.koleo.pl/v2/main/eol_connections/search` body `{departure_after:"YYYY-MM-DDTHH:MM:SS", start_id, end_id, only_direct:false}`; then `GET …/eol_connections/<uuid>/price`. Headers `x-koleo-version: 2`, `x-koleo-client: Nuxt-…`, **`accept-eol-response-version: 2`** (400 without it); don't send credentials (CORS)

## PKP Intercity own shop (Polish + cross-border IC, e.g. Wrocław→Praha)

**API, from any `ebilet.intercity.pl` tab** (tool `~/.local/share/cdp-tools/tpl/pkp-price.js`, ~5 s per date). (1) `POST api-gateway.intercity.pl/server/public/endpoint/Pociagi {metoda:'wyszukajPolaczenia', dataWyjazdu:'YYYY-MM-DD 00:00:00', dataPrzyjazdu, stacjaWyjazdu:<e-IC id>, stacjaPrzyjazdu, …}` → `polaczenia[].pociagi[]`. (2) `POST …/endpoint/Sprzedaz {metoda:'sprawdzCene', odcinki:[{pociagNr, wyjazdData, stacjaOdKod:<EVA>, stacjaDoKod}], podrozni:[{…}], ofertaKod:1, biletTyp:4}` → `ceny[].cena` in grosze (filter `klasa:2`). Headers `app-version: 1.6.13`. Ids: Wrocław Gł. e-IC 248 / EVA 5100069; Praha hl.n. 5400014. curl from outside returns empty, so run it in the tab. UI fallback: `ebilet.intercity.pl/polaczenia-miedzynarodowe?dwyj=…&swyj=…&sprzy=…`. Koleo and ÖBB list the IC 261 Baltic Express but **don't price it**. **ČD (cd.cz)** has no clean API: the search creates a session GUID and `POST /en/spojeni-a-jizdenka/GetConnListPrice/` needs an anti-forgery token, so use the 20-s Playwright script `tpl/cd-search.mjs` (Station / Town → Date → Time → Search, then read `article` text). Prices in `price.price` are hundredths of CZK

## Polish platform / track (peron / tor)

PKP PLK **Portal Pasażera poster timetable**: `portalpasazera.pl/Plakaty` → type the station, then ArrowDown+Enter (`GET /Wyszukiwarka/WyszukajStacje?wprowadzonyTekst=` gives the id; Wrocław Gł. 60103) → pick the *Odjazd · Szczegółowy* row whose validity covers the date → `button.pdf-options-menu` → `li.li-download-f button` (Playwright download; bring the tab to the front first). It downloads `GET /Plakaty/PobierzPlakat?id=…&aft=…`. In the `pdftotext` output, each entry starts `<time> <peron>` with the `<tor>` on the next line. Check the footnotes (`~ 31 VIII-24 X / 17 IX`) for the run dates. The live station board can still change on the day

## Czech + international trains (incl. Poland→Czechia)

**IDOS** results page `idos.cz/en/vlakyautobusy/spojeni/vysledky/?date=DD.MM.YYYY&time=HH:MM&f=<from>&fc=100003&t=<to>&tc=100003` (e.g. `f=Wroclaw Glowny`, `t=Praha hl.n.`). Read the text after ~6 s; shows trains, operators and the ČD price in CZK. Accept the cookie banner (`Souhlasím`) once. **Koleo missed the direct IC 261 Baltic Express Wrocław→Praha.** Always cross-check international legs on IDOS. ⚠️ **Search every main station of a city, not just the central one**: the direct Prague→Graz railjet (rj 251 Vindobona, 10:36) leaves from **Praha-Holešovice** and is invisible from `Praha hl.n.` (IDOS then offers a Leo Express feeder to Pardubice instead). The bare city name `Praha` is 'ambiguous' and returns nothing

## ÖBB fares (Austria + trains into/through it; often cheapest for railjets)

Headless from any `shop.oebbtickets.at` tab: `GET /api/domain/v4/init?userId=anonym-<uuid>&step=1` (header `Channel: inet`) → `accessToken`, `sessionId`; send them as `AccessToken` / `SessionId` headers. Stations: `GET /api/hafas/v1/stations?count=5&name=<name>` → pass the whole object as `from`/`to`. `POST /api/hafas/v4/timetable` `{datetimeDeparture:'YYYY-MM-DDTHH:MM:00.000', passengers:[{type:'ADULT',id:1,…}], from, to, count:5, filter:{…}}` → `connections[]`. `GET /api/offer/v1/prices?connectionIds[]=<id>…` → `offers[].price` (€, cheapest fare, usually Sparschiene). Script: `~/.local/share/cdp-tools/obb/obb-leg.mjs` (`QL='[[from,to,datetime],…]'`). The UI date fields are segmented and auto-advance, so avoid typing into them

## LTG Link trains (Lithuania, incl. Vilnius–Poland)

read `bilietas.ltglink.lt/journeys?oStop=<id>&dStop=<id>&oDate=YYYY-MM-DD&fareClasses=BONUS_SCHEME_GROUP.ADULT%2C1` after ~6 s. Stop ids are in `cms.ltglink.turnit.com/api/turnit/search?locale=en` (`Stops.Countries[].Cities[].BusStops[]`): Vilnius 17, Kaunas 16, Suwałki 251, Białystok 246, Augustów 244

## Italian trains (Trenitalia: Frecce, IC, regionals, incl. rail-replacement buses)

`curl --compressed` works from outside: `GET https://www.lefrecce.it/Channels.Website.BFF.WEB/website/locations/search?name=<name>&limit=5` → id (Firenze S. M. Novella 830006421, Roma Termini 830008409, Venezia S. Lucia 830002593, La Spezia C.le 830006000, Bologna C.le 830005043, Napoli C.le 830009218); `POST …/website/ticket/solutions` `{departureLocationId, arrivalLocationId, departureTime:'YYYY-MM-DDTHH:MM:00.000', adults:1, children:0, criteria:{frecceOnly:false, regionalOnly:false, noChanges:false, order:'DEPARTURE_DATE', limit:8, offset:0}, advancedSearchRequest:{bestFare:false}}` → `solutions[].solution` (duration, nodes, price.amount). The response is gzip-compressed, so you need `--compressed`. Tool: `~/.local/share/cdp-tools/tpl/trenitalia-legs.py '[[from,to,dt],…]'`. If curl fails (DNS exit 6, seen 27 Oct), run the same calls with `fetch` from a lefrecce.it tab (`~/.local/share/cdp-tools/tpl/trenitalia-browser.mjs`, which resolves station names in the page).

## Italo fares

Its own results page loads from a GET URL: `biglietti.italotreno.com/en/booking/ricerca-treni?osc=<code>&dsc=<code>&jt=single&od=DD/MM/YYYY&adt=1&yng=0&chd=0&snr=0&inf=0&pet=0&lang=en&startSearch=true`. Read the train list (`HH:MM - HH:MM … from NN.NN € in Smart`) plus a 30-day 'Tickets from' calendar. Station codes come from `www.italotreno.com/api/getStations` (SMN Florence, RMT Roma Termini, NAC Napoli Centrale). Tool: `~/.local/share/cdp-tools/tpl/italo-search.mjs` (`J='[["SMN","RMT","02/11/2026"]]'`). Google's train panel shows Italo in US$ about 0.89× higher, so always quote Italo's own euro price

## Buses

FlixBus `global.api.flixbus.com/search/autocomplete/cities` + `/search/service/v4/search` (plain curl; it covers the US and Canada too: Seattle `e449edce-f86a-4ddd-8d24-fc2af4ef5f6e` → Vancouver `f48483bc-4b4b-4908-ac6e-9a91ce4b5fdf`)

## Lux Express (Baltics)

results page `luxexpress.eu/en/tickets/search?departDate=YYYY-MM-DD&currency=CURRENCY.EUR&fromBusStopId=<id>&toBusStopId=<id>&adult=1` — read its text after ~5 s. Stop ids come from public GraphQL `POST luxexpress.eu/graphql {busStops(busStopName:"Riga"){BusStopId BusStopName}}` (Riga Coach Station 18859, Vilnius 18862). Its GraphQL `search` fails when scripted (v1 returns `ErrorResponse`, v2 fails to resolve) — use the page

## Ecolines

results page `ecolines.net/en-LV/tickets/search?mode=purchase&trip=oneway&direction=outbound&origin=<id>&destination=<id>&departure=YYYY-MM-DD&pax[1]=1` (Riga bus station 1, Vilnius 6). Stop ids are in the route page's Inertia `data-page` JSON (`props.offer.origin_stop_id`)

## GNV ferries (official fares)

From any gnv.it tab: `GET /middleware/api/v4/sailing/departures-calendar?lang=en&routeCode=<IP>&departureDate=YYYY-MM-DD&travelingCoreCode=SGL&agencyCode=G950&priceAllOffers=true` → `schedules[].departureDateTime` + `bestPrices[]` (`POL` seat, `LET` bed in a shared cabin, `CAB` cabin, `SUI` suite; `priceOffer` = current fare, `price` = standard). Route codes come from `/middleware/api/v4/entities/routes?lang=en` (Naples→Palermo `IP`, →Termini Imerese `IR`). The UI page is `gnv.it/en/departures-calendar?type=outward&routeCode=IP`. Tool: `~/.local/share/cdp-tools/tpl/gnv-sailings.mjs`. Ferryhopper deep links redirect to its homepage
