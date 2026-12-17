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
