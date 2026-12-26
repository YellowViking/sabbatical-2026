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
- For the La Irma change towards Liberia, the 15:00 ran on every Monday checked, and on every Tuesday checked on 19 Dec 2026 (with the 04:20).
- The engine sells the 07:45 to both `LAGARTO` and `SARDINAL` on every day under the Lagartos route name. A note from the operator on a third-party timetable site says the bus goes by Lagartos on Mon/Wed/Fri/Sun and by Sardinal on Tue/Thu/Sat, so the engine doesn't tell you which junction it meets the highway at.
- Its office and terminal are in the Centro Comercial Plaza Monteverde in Santa Elena (Mon–Sat 07:00–12:00 and 13:00–16:00), not at the Maps pin "Bus stop - Puntarenas & San José".
- Tool: `~/.local/share/cdp-tools/tpl/transmonteverde.sh <route> <city> <d/m/yyyy>`.

Bigfoot's shuttles in Nicaragua (Ometepe / Granada / León / Managua airport) are a Wix Bookings calendar: see [activities.md](activities.md#wix-bookings-calendars-bigfoot-hostel-león-shuttles-cerro-negro-el-hoyo).

## Tickets Bolivia (Bolivian long-distance buses, dated search by curl)

`ticketsbolivia.com` sells most long-distance buses in Bolivia, and some into Peru, Chile and Argentina, in USD. Its dated search is a plain form POST with no browser and no key: `POST https://www.ticketsbolivia.com/buses_paso1.php` with `journey=0`, `origen_0=<city id>`, `origen_0_autocomplete=<name>`, `destino_0=<city id>`, `destino_0_autocomplete=<name>`, `fecha_0=4 Feb 2027` (day, short month, year), `fecha_1=`, `cantidad=1`, `cantidadfilas=0` and a browser User-Agent. City ids are printed in the home page, in the `places = [{idciudad, ciudad, codigopais}]` lists (Uyuni 17, Potosí 9, Sucre 10). The answer is HTML. Each itinerary is a block: company, seat type (`Lie-flat bus` = cama, 3 seats a row; `Semi lie-flat bus` = semi-cama; `Normal bus`), price, `Direct Trip` or `1 Transfer`, then `DEPARTURE` and `ARRIVAL` with place, date and time. Tool: `tpl/ticketsbolivia.py` (`J='[["Uyuni","Sucre","2027-02-04"],…]'`; `CITIES=1` lists the ids).

- A pair with a change (Uyuni → Potosí → Sucre) is sold as one ticket with a fixed wait at the change. Search the two legs separately too: on 18 Dec 2026 the one-ticket pair waited 2 h in Potosí, and an earlier onward bus was on sale.
- Prices are converted at Bs 11 per US$. The counter is cheaper (a lead, not checked).
- The route pages (`/travel-by-bus/uyuni-sucre.php`) post to `buses_paso0.php`, which only auto-submits to `buses_paso1.php`. One of them had a typo in its text (9:30am for the 21:30 bus): trust the dated search.
- Uyuni → Sucre has no direct daytime bus: the three direct buses leave at 21:30–22:00 and arrive at 05:30–06:00.
- Other sellers were no help by `curl`: Busbud and Rome2Rio answer with a Cloudflare check, 12Go with nothing.

## Chile buses: recorrido.cl, turbus.cl and jac.cl

No single site sells every Chilean bus:

- **turbus.cl** sells Turbus's own buses and JAC's. **jac.cl** sells JAC's and Turbus's.
- **recorrido.cl** is a marketplace: JAC, TranSantin, Pullman Tur, Narbus, Jet Sur, Bus-Sur and others, but not Turbus. TranSantin uses it as its own sales channel.
- **kupos.cl** sells smaller companies (Buses Fernández, Puerto Natales → Punta Arenas airport).

**recorrido.cl has an API.** The search page `https://www.recorrido.cl/es/bus/<from>/<to>/DD-MM-YYYY` (city slugs: `santiago`, `pucon`, `puerto-varas`) creates a search on the server. Its id shows in the page's own requests to `/api/v2/es/bus_travels/<id>/directions/outbound/…`. With that id, `fetch` from the same tab: `…/bus_operators.json?page=1&per_page=50` (the operators that answered), then for each one `…/bus_operators/<op id>/search_results.json?page=1&per_page=100&bus_operator_ids[]=<op id>` → `search_results[].{bus_operator_name, departure_time, arrival_time, terminal_departure, terminal_arrival, available_seats, price, seat_klass_name, bookable}`. Tool: `tpl/recorrido-search.mjs` (`J='[["santiago","pucon","2027-02-10"],…]'`, about 20 s a search).

**turbus.cl, jac.cl and kupos.cl are read from the page.** All three are built on Kupos. The results page is `https://www.turbus.cl/es/pasajes-bus/santiago,-chile/puc%C3%B3n,-chile?date_onward=DD-MM-YYYY` (the same path on jac.cl; kupos.cl writes `puerto-natales,chile`). The API behind it, `GET prod-turbus.kupos.cl/api/v3/scheduled_services?origin_id=1646&destination_id=1953&travel_date=YYYY-MM-DD…` (city ids in `/api/uniq_cities`), answers with an encrypted blob (`{"token": …}`) that the page decodes. So this one falls back to the rendered cards: operator, departure, arrival, hours, and a price for each seat class. turbus.cl also prints a 15-day strip of cheapest prices. Tool: `tpl/kupos-buses.mjs` (`J='[["turbus","Santiago","Pucón","2027-02-10"],["jac","Santiago","Pucón","2027-02-10"]]'`, or `[label, full URL]` for kupos.cl).

- **The same JAC seat is priced differently on turbus.cl and jac.cl. Read both.** Santiago → Pucón, JAC 21:35 salón cama for 10 Feb 2027: CLP 45,300 on turbus.cl, CLP 89,900 on jac.cl and on recorrido.cl (read 18 Dec 2026). Neither site is always the cheaper one: for 14 Jan the 21:20 Premium was CLP 59,600 on jac.cl and CLP 68,500 on turbus.cl.
- Seat classes: semi cama (reclining seat), salón cama (wide sleeper seat, about 12 a bus), Premium 180° (lie-flat).
- A departure can leave the sale: the Turbus 10:00 Santiago → Pucón was not sold for 15 Jan 2027, though it was for 10 Feb. Re-read on the day of booking.
- turbus.cl's own note: a ticket can be changed free up to 4 h before departure.
- No airline sold Santiago → Pucón airport for January 2027 (Sky's fare API, JetSMART's destination list, LATAM, Kiwi). The night bus is the way in.

## Transvip (Chile: airport vans in Santiago, Antofagasta and Calama → San Pedro de Atacama)

`curl` works, with no key. The booking form at `reservas.transvip.cl/public/index.php/home/index/air` POSTs a plain form to `https://reservas.transvip.cl/public/calls/get_services_air.php`:

- `convenio=379`: the web channel's contract id, printed in the form page as `var contract_id`.
- `airport=cjc` (Calama; also `scl`, `anf`).
- `address_georeference=<lat>,<lng>`: the place in town. The form's address box only turns an address into these coordinates.
- `type_of_trip=Z` from the airport, `R` to it.
- `pickup_date=YYYY-MM-DD`, `pickup_hour=HH:MM`, the same two values as `dropoff_date` and `dropoff_hour`, `round_trip=N`, `pax=1`.

The JSON answer has `service[].{service_name, price, max_limit}` (Van Compartida = shared, Van Exclusiva = private), the pickup window (`pickup_lower_range_shared_hour` to `pickup_top_range_shared_hour`) and `shared_eta`, the seconds on the road. Tool: `tpl/transvip-quote.py` (`J='[["cjc","from","-22.9087,-68.1997","2027-02-10","20:30"]]'`).

- Calama airport → San Pedro de Atacama on 18 Dec 2026: shared van CLP 17,900, private van CLP 120,000, pickup 20:15–20:45 for a 20:30 request, about 1 h 50 to town. The price was the same for January and February dates, so there is no gain in booking early.
- The form offers airport pickups for San Pedro every 15 min from 07:00 to 22:45. A landing after about 22:00 is marginal.
- Once that day the Mac could not resolve `reservas.transvip.cl` for a few minutes while `nslookup` answered. Retry before blaming the site.

## TransAraucanía (Temuco airport vans to Temuco, Villarrica and Pucón)

The booking form on `transaraucania.cl` reads its fares from an open API. `curl https://reservas-server.transaraucania.cl/api/place` → `data[].{name, city, price, active}`: the fare zones, in CLP per person (18 Dec 2026: Temuco 9,000, Villarrica 13,000, Pucón 16,000). `…/api/promotion` lists three cheaper pickup points in Temuco (CLP 8,000). No tool: it is one `curl`.

- **From the airport** there is no timetable. The vans are "synchronised with each flight's arrival" (the airport's transport page), take about 1 h 30 to Pucón, and must be booked in the form at least 24 h ahead (*Desde: Aeropuerto*, *Hacia: Pucón*).
- **To the airport the form offers fixed departures** (22 Dec 2026): from Pucón 05:00, 06:30, 08:30, 10:00, 12:00, 15:00, 17:00 and 18:30, every day; from Villarrica 40 min later (05:40 … 19:10). They are hard-coded in the site's script, not in the API: `curl` the home page, then its `static/js/main.*.chunk.js`, and read the two lists beside `"toAirport"`. The form's note: the Pucón times are measured from Hotel Enjoy, and the company e-mails the final pick-up time.
- The company's services page still says the Pucón run goes "con un mínimo de pasajeros", so a van for one passenger is not certain; the form itself accepts one passenger.
- The fallback without a taxi: the van to Temuco (CLP 9,000), then JAC Temuco → Pucón every 15–30 min (2 h 20, CLP 7,900).

## redBus Peru (Peruvian long-distance and tourist buses, dated search)

`redbus.pe` sells most Peruvian bus companies in soles, including the tourist buses that Tickets Bolivia and the operators' own sites miss (Puno → Chivay, the Colca). The search page is `https://www.redbus.pe/search?fromCityName=Puno&fromCityId=195735&toCityName=Chivay&toCityId=197476&onward=18-Feb-2027&opId=0&busType=Any` (date as `DD-Mon-YYYY`; the city ids are in that URL once you pick the cities in the form: Puno 195735, Arequipa 195106, Chivay 197476, Cabanaconde 290256). Behind it the page sends `POST /rpw/api/searchResults?fromCity=<id>&toCity=<id>&DOJ=<date>&limit=60&offset=0&meta=true&…` with a JSON body and a few custom headers. A bare `curl` is refused, so replay it from a tab on the site: open one real search page, keep that request's body and non-cookie headers, and `fetch` the same URL for each other route and date. The answer's `data.inventories[]` holds one bus each: `travelsName`, `busType`, `departureTime`, `arrivalTime`, `journeyDurationMin`, `fareList` (soles, one value per seat class), `availableSeats` / `totalSeats`, and the boarding and drop-off points (`standardBpName`, `standardDpName`). Tool: `tpl/redbus-pe.mjs` (`J='[[fromId,"From",toId,"To","18-Feb-2027"],…]' ./pwlock.sh node pw.mjs tpl/redbus-pe.mjs`; one page load, then about a second per route; `RAW=1` adds the full records).

- **Sale windows differ by company (19 Dec 2026):** the tourist buses and vans load 60 days ahead (Nativa Express), Peru Baby Lama about 30 days, Andalucía about 4 weeks, Trasandino about 2 weeks. A date near a window's edge lists only some operators, and an empty answer for a far date means "not loaded", not "no bus".
- **Date not on sale yet: build a reference timetable (user rule, 19 Dec 2026: "you can use timetable 1 month earlier as reference note it down").** Read the same weekday about four weeks earlier, and the two or three same weekdays before that, in one `redbus-pe.mjs` run. Write the times in the stop's guide with the reading date, say which earlier weekdays agree, and note the trip day on which the real date should open so it gets read again. The same rule holds for any seller with a short sale window (Tickets Bolivia, Transmonteverde, the Chilean bus sites).
- **Low season:** the Puno → Chivay tourist buses (Peru Baby Lama S/100, Nativa Express S/140, both ≈ 06:00 → 12:30) run "subject to availability" from January to March. A listing is not a promise: confirm with the operator a week ahead.
- **Compare with Tickets Bolivia before buying a Peruvian leg there.** Puno → Arequipa on Transzela was $21 on Tickets Bolivia against S/35–50 (≈ $10–14) on redBus.
- Operator ratings are in `totalRatings` (of 5) with `numberOfReviews`; several cheap operators on Puno → Arequipa score under 2.5.
- **Some operators load redBus only about a week ahead, and their own shops do the same (19 Dec 2026).** Transzela's own shop opens a dated search at `https://www.transzela.com.pe/ventasweb?data=<base64 of "3|4|YYYY-MM-DD">` (3 = Puno, 4 = Arequipa); it is a JavaScript app, so read it in a tab (`tpl/pagetext.mjs`), and a date beyond its window answers "No hay salidas disponibles". Cruz del Sur's own shop sells two months ahead: `https://viaje.cruzdelsur.com.pe/search/puno/arequipa/18-Feb-27/p/A1/departures`. Civa's shop gave an automated tab the same empty answer for a route it certainly runs: an empty answer there means nothing.

## Tracopa (David ↔ San José, Costa Rica: the timetable by curl)

Tracopa runs the one through bus a day between David (Panama) and San José, and sells it only at its windows. Its timetable for a date reads without a browser: `POST https://www.tracopacr.com/Rutas_Horarios/Horarios` with `fecha=YYYY-MM-DD&origen=703&destino=720` (David 703, San José 720, Paso Canoas 708: the `<option>` values of the form on `/Rutas_Horarios`). The answer is a small HTML table: `HORA · ORIGEN · DESTINO · VIA · TIPO` (2 Mar 2027: `08:30:00 DAVID SAN JOSE Costanera DIRECTO`). Tool: `tpl/tracopa.sh YYYY-MM-DD [origin id] [destination id]`. It gives times only: no fare and no seat count. The fare ($21 from David) and the window's hours (from 07:00) are on Tracopa's route page.

## Aeroexpreso (Peru airport transfers: Arequipa, Cusco, Juliaca and others; by curl)

`aeroexpreso.com.pe` sells pre-booked airport transfers in Arequipa, Cusco, Jauja, Juliaca, Piura, Tacna, Talara and Tumbes, and a shuttle at Huaraz (Anta). Google Maps lists it as a transit "bus" from its GTFS feed, with a fare that is the per-person price of a full car. Its own search answers without a browser:

`GET https://www.aeroexpreso.com.pe/wp-admin/admin-ajax.php?action=icc_buscador_buscar&desde=<id>&hacia=<id>&fecha=YYYY-MM-DD&pax=1`

- The answer is a JSON list of departures: `hora_salida`, `hora_llegada`, `embarques` (each pickup point with its time; one is the free hotel pickup), `vuelos` (the flight each departure is timed for) and `precio` (`clase`, `vehiculo`, `precio_venta` in soles **per passenger**, `precio_usd`).
- **Always query with the real passenger count.** Arequipa → airport on 23 Feb 2027 was S/54 for 1, S/27 each for 2 and S/16 each for 4: Google's "S/16" is the 4-passenger price.
- The ids are in `window.ICCB_D.DATOS` on `/en/booking/` (`ciudades`, `origenes`, `destinos`, `paradas`): Arequipa 232, Arequipa airport 234.
- Seats are sold only on the site, not at the airport. Used 18 Dec 2026.
