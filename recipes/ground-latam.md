# Recipes: buses and boats in Latin America

Site-by-site recipes for [AGENTS.md](../AGENTS.md)'s **API first** rule: endpoint, payload, parsing, gotchas and the tool that runs it. Paths that start with `tpl/` are under `~/.local/share/cdp-tools/` (a private repo). Add a recipe as a new `## ` section, list it in the AGENTS.md index, and commit on `main`.

## Plataforma10 (Argentine long-distance buses, all companies)

Stop ids by `curl`: `GET https://p10-stops-api-net.prd.plataforma10.com/stops/stops/search?term=<name>&idCountry=1` → `items[].{id,nameSeo}` (Retiro 10, Córdoba 19, Salta 321, Resistencia 350, Formosa 372, Asunción 65). Results: load `https://www.plataforma10.com.ar/servicios/buscar-pasajes/<nameSeo>/<nameSeo>/<id>/<id>/DD-MM-YYYY/_/1/0/0` in the browser and read the text after ~12 s (`N servicios encontrados`, then `HH:MMhs <from> <duration> … HH:MMhs <to> Semicama … desde ARS n`; a ±2-day price strip sits above). It sells only what its partners run: Asunción → Resistencia shows only changes at Corrientes (10–12 h), not the direct buses via Clorinda

## Flecha Bus (Argentina) timetables + fares

curl gets a Cloudflare 403, so load the results page in the browser (pw.mjs): `flechabus.com.ar/on/demandware.store/Sites-FlechaBus-Site/es_AR/Servicio-Search?origin=<id>&destination=<id>&firstDate=YYYY-MM-DD&date=YYYY-MM-DD&returnDate=&type=1&direction=0&adults=1&children=0&babies=0&seguroMenor=0`, then read the text after ~8 s (`SALE hh:mm … LLEGA hh:mm … $29.000`). Stop ids are in the homepage's `window.paradasBuscador` (`{id, txt}`): Salta Terminal 1342, Cafayate (CFY) 11437, Pueblo Nuevo Cafayate 243759. The same URL is the one-click link for a guide

## COT buses (Uruguay)

`curl` works: `GET https://api.cot.com.uy/api/v1/trip-search/shifts?originId=<id>&destinationId=<id>&departDate=YYYY-MM-DD&passengers=1` → `data.shifts[].{departureAt,arrivalAt,seatsAvailable}` + `data.priceEstimate` (UYU). Ids: `GET …/catalog/origins`, `…/catalog/destinations?origin=<id>` (Montevideo Tres Cruces 101, Colonia Terminal 145). **Web sales open only ~2 weeks ahead**: later dates return `faultString` "No podemos ofrecer asientos por la web" (that isn't "no service"). `…/trip-search/route-schedule` gives an empty `services` list for those dates too

## Colonia Express ferries (Colonia / Montevideo ↔ Buenos Aires)

`curl` works, no browser: `POST https://book.coloniaexpress.com/api/booking/departures/search` with headers `content-type: application/json`, **`x-country: URY`** (400 "country code is required" without it) and body `{routes:[{route:'CYRBUE',departureDate:'YYYY-MM-DD'}],passengerTypes:['A'],vehicles:[],searchMode:'Regular'}`. Route codes: `CYRBUE` Colonia → Buenos Aires, `BUECYR` back, `MONBUE` Montevideo → Buenos Aires bus + ferry through-ticket. The response is a list: `departureTime`, `arrivalTime`, `bestPrice` (UYU), `categories[].{name,isBookable,price}`. 4 Dec 2026: it runs on Christmas Day (08:30, 10:00, 16:15, 18:00, 20:15)

## Brazil buses: Guanabara / Rápido Federal (north-east, Bahia)

`curl 'https://viajeguanabara.com.br/api/search/services/?departure_date=YYYY-MM-DD&origin=SALVADOR%20-%20BA&destination=LENCOIS%20-%20BA&passengers=1'` returns departures, seat types and fares (BRL) with no browser. Other operators via ClickBus/Busbud; buying online may need a Brazilian CPF, so check before relying on it. Salvador's long-distance buses leave from the new Águas Claras terminal

## Ilha Grande crossings (all boats, all piers)

`travessiailhagrande.com` (a reseller) lists every timetable on one page: Conceição de Jacareí (Cais Porto Real) → Abraão 09:30 / 12:30 / 14:00 / 17:00 (20 min); Angra Cais de Santa Luzia → Abraão 07:30 … 18:30 (35 min); Mangaratiba state ferry 08:00. `curl` it and strip the HTML. Porto Real's own fares are at `portorealilhagrande.com.br/travessias-flex-boat` (R$ 65 one way). Costa Verde buses: `costaverdetransportes.com.br/linhas-horarios`. ClickBus result URLs for this route 307-redirect to `/onibus` (Nov 2026), so don't rely on them

## GuateGo and Roneey (Guatemala shuttles; vans to Honduras, El Salvador, Nicaragua)

**GuateGo** sells most tourist shuttles and some coaches in Guatemala and across its borders. Its search is a plain form POST, no key: `https://guatego.com/api/data/controllers/trips/search.php` with `session-key=NULL&type=one&from=<id>&to=<id>&date_start=<unix time of the day, UTC>&tickets=1&sort-by=1&lang=en&request-type=SEARCH-ONE` and the headers `X-Requested-With: XMLHttpRequest`, `Referer: https://guatego.com/strip.php`. It returns `routes[]` with `name`, `class` (S shuttle, C coach, P private, B tour), `departure_time`, `arrival_time`, `price` in USD. Place ids come from `…/autocomplete/origins.php?request-type=SEARCH&session-key=NULL&search=<name>` (Antigua 4, Guatemala City 1, airport 3, Copán Ruinas 110, León 292; more in the tool's header). Tool: `tpl/guatego-search.py` (`J='[[label,fromId,toId,"YYYY-MM-DD"],…]'`). An empty list means GuateGo sells nothing on that pair, not that nothing runs. The link to give the user is `https://guatego.com/strip.php?from=<name>&fromId=<id>&to=<name>&toId=<id>&type=one&tickets=1&datestart=YYYY-MM-DD`.

**Roneey Shuttle** (the cross-border vans: Antigua ↔ El Tunco ↔ León, Lago de Yojoa → León, Antigua → Honduras) is not on any API. Each route is a `curl`-able page, `https://roneeyshuttle.com/p_page.php?idp=<country>&idc=<from>&idr=<route>&idcd=<to>&idlang=EN&p=p_page.php`; take the link from the home page's route list. The page gives the running days, departure time, hours, fare, the border fees and the next seven departures.

Seen on 18 Dec 2026: every shuttle from Antigua into Honduras leaves between 01:30 and 04:00. The daytime way to Copán is Litegua's coach from Guatemala City to the El Florido border (08:45, 12:00, 15:00; about 5 h), which GuateGo lists.

## Transmonteverde (Monteverde's public buses to Puntarenas, Las Juntas / La Irma, Lagarto)

The company's own booking engine at `transmonteverde.com` shows which departures run on a given date. It keeps the search in a server session, so replay it with `curl` and a cookie jar, in this order (18 Dec 2026):

1. `GET /` and `GET /Home/GetAvailableRoutes/?conn=TransMonteverdeEntities_Monteverde`.
2. `GET /Model/SetCities/?OriginCity=Monteverde&BoardingCity=01&DestinationCity=<CITY>&Route=<NN>&Connection=TransMonteverdeEntities_Monteverde` → `true`.
3. `GET /Model/SaveDate/?Date=<d/m/yyyy>` → `true`.
4. `GET /Home/GetItinerarios/?conn=TransMonteverdeEntities_Monteverde` → HTML with the day's departures.

- Route and city codes are the values in the search form's selects. Seen: route `02` with `LAS JUNTAS`, `LA IRMA` or `PUNTARENAS` (the 04:20 and 15:00 via Las Juntas), route `03` `PUNTARENAS` (via Guacimal), route `04` `LAGARTO` (the 07:45).
- It sells only about six weeks ahead. For a later trip day, ask for the same weekday inside the window and say so in the guide.
- For the La Irma change towards Liberia, the 15:00 ran on every Monday checked.
- Tool: `~/.local/share/cdp-tools/tpl/transmonteverde.sh <route> <city> <d/m/yyyy>`.

Bigfoot's shuttles in Nicaragua (Ometepe / Granada / León / Managua airport) are a Wix Bookings calendar: see [activities.md](activities.md#wix-bookings-calendars-bigfoot-hostel-león-shuttles-cerro-negro-el-hoyo).