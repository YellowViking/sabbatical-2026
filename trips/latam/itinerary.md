# Latin America itinerary, route v7 (Day 1 → 92)

**Status:** draft for review. **Nothing is booked.**
- **Trip days, not dates (27 Nov).** **Day 1 = Thu 10 Dec 2026**, arrival in Santiago at 09:15 (`start` in [schedule.json](schedule.json)); Day 0 is the flight there. Every guide, table and map counts trip days ("Day 39", "Day 39 → 43" = arrive → leave), so the plan can be shared and shifted without rewriting it. Only fixed-calendar facts (Christmas, Carnaval, holidays), check dates and the dates inside booking links stay as real dates.
- **To move things:** change `start` (whole trip) or a stay's `nights` in schedule.json and run `python3 tools/latam/reschedule.py --apply`. It renumbers later trip days, recomputes holiday tags, moves every booking-link date and redraws both maps; then re-check the weekday-only services it lists.
- Beds, buses, ferries and flights were checked live on **24 Nov 2026** for the exact dates and 1 adult, in **USD**; the Iguaçu → Córdoba → Quebrada part again on **4 Dec**, and the new Chile part (Day 1 → 10) on **6 Dec**.
- ✅ = read on the operator's or property's own site. ≈ = estimate or an aggregator/AI summary.
- **Route v7 (6 Dec):** the trip now flies into **Santiago** (Alaska award SEA → SCL on Wednesday, Day 0; lands Day 1 09:15) and spends Day 1 → 10 in Chile, with the Torres del Paine W trek. From Iguaçu on it is v5 with the same calendar dates (day numbers 2 lower). The Rio–São Paulo corridor became an alternative. Why: [route-v7.md](route-v7.md).

Route and reasoning: [route-v7.md](route-v7.md) (v7 changes) and [route-v5-brainstorm.md](route-v5-brainstorm.md). Map: [interactive route map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-tdp/trips/latam/latam-route-draft.svg) (click a stop for its guide) · [alternatives map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-tdp/trips/latam/latam-alternatives-map.svg).

[![Route map: Santiago → Torres del Paine → Iguaçu → Paraguay → Uruguay → the Andes → Central America, 32 numbered stops](latam-route-draft.svg)](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-tdp/trips/latam/latam-route-draft.svg)

<sub>🖱️ Click the map to open the interactive version, where each stop opens its guide.</sub>

## At a glance

| Dates | Stop (nights) | Dorm pick: total, channel | Private alt (location first) | Getting there | Guide |
|---|---|---|---|---|---|
| Day 1 → 2 | **Santiago** (1) | Hostal Forestal, mixed dorm (location 9.4, stove kitchen, breakfast with Genius; 🚶 6 min from Metro Baquedano), $15, Booking | backup TQCaleta Downtown (curtains), $14 | ✈ Alaska award lands SCL 09:15; Centropuerto bus + Metro L1, ≈ 46 min, ≈ $3 | [→](guides/santiago.md) |
| Day 2 | ✈ | — | — | ✅ LATAM LA67 Santiago 09:26 → Puerto Natales 13:59 via Puerto Montt, $150 on LATAM Chile's site (US site $196); 23 kg bag ≈ $16.50 | [→](guides/torres-del-paine.md) |
| Day 2 → 3 | **Puerto Natales** (1) | Puma House, 6-bed mixed dorm (location 9.3, stove kitchen, keeps the city bag free while you trek), $20.37, own site | backup Hostal Lili-Patagonico's, $25.18 + fee, Hostelworld | shared minibus from the airport, CLP 4,000 | [→](guides/torres-del-paine.md) |
| Day 3 → 6 | **Torres del Paine W trek** (3, own tent; east → west) | ⚠️ Camping Central own-tent pitch $90 (**1 left**, 6 Dec), Las Torres + Paine Grande pitch 2 × $13, Vertice; gear rental ≈ $172 (Natales Outdoor) | Central rented tent $290 if the pitch goes | ✅ Bus-Sur 07:15 → Laguna Amarga (CLP 18,000); park pass CLP 48,500; out: Pehoé boat 17:00 + Bus-Sur 19:35 → Natales 21:40 | [→](guides/torres-del-paine.md) |
| Day 6 → 7 | **Puerto Natales** (1) | Puma House again, $20.37 (check-in closes 22:00: give your ≈ 21:40 arrival) | backup Erratic Rock, $19 (check-in to 23:00) | | [→](guides/torres-del-paine.md) |
| Day 7 | ✈ | — | — | ✅ LATAM LA252 Puerto Natales 10:24 → Santiago 13:29 nonstop, $213 | [→](guides/torres-del-paine.md) |
| Day 7 → 10 | **Santiago** (3): Valparaíso (Day 8), Cajón del Maipo waterfall hike (Day 9) | Hostal Forestal again, $45, Booking ($60 for both stays) | backup Merced 88 (location 9.5), $46.67 | Pullman to Valparaíso CLP 4,040 (Thu); bus 72 to El Toyo for the Doble Cascada | [→](guides/santiago.md) |
| Day 10 | ✈ | — | — | Transvip shared van from the hostel ≈ 03:00, CLP 9,900; ✅ JetSMART Santiago 05:49 → Foz do Iguaçu 08:50 nonstop, $127 + cabin bag | [→](guides/foz-do-iguacu.md) |
| Day 10 → 12 | **Foz do Iguaçu** (2) | El Shaddai Hostel e Pousada, 6-bed dorm (Hostelworld location 9.6, 96% from 1,587 reviews; not on Booking; breakfast, stove kitchen, pool; 🚶 10 min from the TTU), $32 + fee, Hostelworld | El Shaddai private room, $89 | Bus 120 from the airport straight to the park (Brazilian side Day 10, Argentine side Day 11). Falls: Brazil side R$131, Argentina side ARS 60,000 | [→](guides/foz-do-iguacu.md) |
| Day 12 → 14 | **Asunción** (2), Paraguay (back on the route 4 Dec) | Hostel Chaton, mixed dorm (location 9.5), $18, Booking | Casa Fulgencio studio, $61 | ✅ Expresso Nordeste Foz 08:00 → Asunción 15:00 via Ciudad del Este, R$ 127.99 (≈ $21.48; 2 seats left at this fare) | [→](guides/asuncion.md) |
| Day 14 | ✈ | — | — | ✅ LATAM LA1322 Asunción 11:50 → Montevideo 13:30, nonstop, **$210.80 in the Light fare** (includes the cabin bag; Basic $185.80 is under-seat only) | [→](guides/asuncion.md) |
| Day 14 → 17 | **Montevideo** (3), 🎄 Christmas | MedioMundo Hostel, 6-bed dorm (location 9.4, curtains), $63, Booking | Circus Hotel double, $137 | Carrasco airport → bus 701 + 199, ≈ 1 h | [→](guides/montevideo.md) |
| Day 17 | Colonia stopover → ferry → night bus (Saturday) | — | — | COT 09:30 → Colonia 12:20, UYU 609; ✅ Colonia Express 18:00 → Buenos Aires 19:15, UYU 2,143; bus 20 to Retiro; Balut 21:30 → Córdoba 07:00, cama ≈ $38 | [→](guides/colonia.md) |
| Day 18 → 27 | **Córdoba** (1 + 4, 🎆 New Year) + **Los Gigantes refugio** (2) + **Cerro Champaquí** (2) | Aldea Hostel (location 9.1, curtains), $13 + $55 (5 nights incl. New Year's Eve and Day), Booking; Club Andino refugio Day 19 → 21 (price on request); Champaquí: Valle del Tabaquillo refuge Day 25 → 26 (WhatsApp) + Hostel La Resolana, Villa Alpina, Day 26 → 27, $22 | | ✅ Balut from Retiro arrives 07:00 Day 18. Sarmiento bus to Los Gigantes Mon/Wed only (Day 19 / Day 21); free Condorito day trip Day 24 by COATA (Day 22 backup); Champaquí: Lep to Villa General Belgrano + remís (⚠️ no 07:00 Lep on Sunday Day 25) | [→](guides/cordoba.md) |
| Day 27 → 28 | night bus + Aconquija bus | — | — | ✅ Córdoba → Tucumán overnight: El Práctico 19:50 ($27), Andesmar 20:15 ($42) or Flecha cama 20:30 ($55); Aconquija 06:00 → Cafayate 12:31 via Tafí | [→](guides/cafayate.md) |
| Day 28 → 31 | **Cafayate** (3; +1 on 4 Dec, Day 30 doubles as the rain buffer) | Hostel Alelí private room, shared bath (location 9.8; $2.20 more than a dorm bed; the host gives lifts from the bus), $43, Booking | La Montaña B&B, $129 | | [→](guides/cafayate.md) |
| Day 31 → 33 | **Salta** (2) | Casa Puka (Hostelworld location 99, atmosphere 100, curtains), $22.88 + fee, Hostelworld | La Cara Oculta B&B, $76 | ✅ Flecha Bus 11:30 → 15:20 (Saturday), ARS 29,000 | [→](guides/salta.md) |
| Day 33 → 39 | **Tilcara** (3) + **Iruya** (2) + **Purmamarca** (1) (+3 nights on 4 Dec; Day 35 is the rain buffer) | Posada Suyay, Tilcara, single room (location 9.6), $78 + Hospedaje Ale, Iruya (private; no dorms) $74 + MiskyPacha double $31 (no dorm in these villages passes on reviews), Booking | Casa Atelier, Tilcara, $106 | ✅ Salta 08:05 → Jujuy, then Evelia to Tilcara; Humahuaca → Iruya 08:20 (≈ 3 h, gravel road; can wash out in January); Iruya with a daypack, the big bag in the Humahuaca terminal | [→](guides/quebrada-de-humahuaca.md) |
| Day 39 | over the Andes | — | — | ✅ **Andesmar Purmamarca 03:40 → San Pedro 11:30**, ARS 120,000 ≈ $73 (38 seats, 4 Dec) | [→](guides/san-pedro-de-atacama.md) |
| Day 39 → 43 | **San Pedro de Atacama** (4; +1 on 27 Nov) | Two picks, book on price nearer the date: Hostal Lackuntur (location 9.4, quiet, kitchen), $73, Booking · or Backpackers San Pedro (social, Hostelworld atmosphere 97), ≈ $84, Hostelworld (4 nights) | Hostal Ayni, $180 (4 nights) | Cerro Toco Day 42, Vulcano CLP 85,000 ≈ $83 (Day 41 is the weather buffer) | [→](guides/san-pedro-de-atacama.md) |
| Day 43 → 45 | **Jeep tour to Uyuni** (2) | Estrella del Sur, $260–280 + Bs 210–250 park/border fees (cash) | backup World White Travel $275 | Incahuasi often skipped in January (flooding); mirror effect likely | [→](guides/uyuni-jeep-tour.md) |
| Day 45 → 47 | **Potosí** (2; 2nd night added 26 Nov, LP pick: mine + mint) | Los Faroles (private; no decent dorm), $57, Booking | Colonial, ≈ $120 | Uyuni → Potosí 15:00–18:30, $11–15 | [→](guides/potosi.md) |
| Day 47 → 50 | **Sucre** (3) | Villa Oropeza (curtains, 2 kitchens), $17, Agoda | Los Balcones, $50 | Potosí → Sucre 13:00/14:00, $7–8 | [→](guides/sucre.md) |
| Day 50 | ✈ | — | — | ✅ BoA via Cochabamba 09:05 → 11:25, $49 (no nonstop) | [→](guides/la-paz.md) |
| Day 50 → 53 | **La Paz** (3) | Raven La Paz, Sopocachi (location 9.4, curtains, kitchen), $35, Booking | Hotel Sagarnaga, $60 | Death Road ≈ $85; Pico Austria ≈ $80–115 | [→](guides/la-paz.md) |
| Day 53 → 54 | **Isla del Sol** (1; the Copacabana night went to Potosí) | Inti Wasi Lodge, $18, Booking | Hostal Inti Wayra, $26 | La Paz → Copacabana 07:30, $7; boat 13:30; back Mon for the **18:00** Puno bus (or the 10:30 boat + 13:30 bus) | [→](guides/copacabana-isla-del-sol.md) |
| Day 54 → 55 | **Puno** (1) | Kantaya Hostel (location 9.5 on HW; curtains per one review), $10.50, Hostelworld | | ✅ Titicaca Bolivia Bus 18:00 → ≈ 21:00, $9 (13:30 if you skip the ridge walk) | [→](guides/puno.md) |
| Day 55 → 57 | **Chivay** (1) + **Sangalle oasis** (1) | Samay Lodge $12 + Paraíso Las Palmeras $32, Booking | | ✅ 4M Express Puno 06:15 → Chivay ~12:30, $54; boleto turístico S/70 | [→](guides/colca-canyon.md) |
| Day 57 → 59 | **Arequipa** (2) | Lonko Hostel (location 9.5, rooftop terrace, social), $21, Booking | Los Andes B&B, $47 | Climb out of the canyon 05:00, 09:30 bus from Cabanaconde, S/35 | [→](guides/arequipa.md) |
| Day 59 | ✈ ✈ (**3 open options**) | — | — | **A:** Sky 06:50 + Copa CM760 13:20, $326 cash (two tickets, 4 h 45 gap). **B:** Lima night + Copa 10:30 on 17,500 United miles. **C:** overland via Huacachina + Paracas, award from Lima on Day 63 (+3 days) | [→](guides/panama-city.md) |
| Day 59 → 62 | **Panama City** (1 + 1, around San Blas) | El Machico (curtains, big kitchen; keeps the pack), $19 + $19, Booking | | Tocumen → city by Metro, $0.85 | [→](guides/panama-city.md) |
| Day 60 → 61 | **San Blas** (1, island tour; added 27 Nov) | Panama San Blas Tours, **Isla Perro Chico** private room (shared bath), meals + boat trip, $192.85 + ≈ $25 cash fees | | 🚙 4×4 pickup 05:20 at El Machico → back ≈ 12:00 next day | [→](guides/san-blas.md) |
| Day 62 → 65 | **Boquete** (3, Carnaval) | ONDA Boquete (location 9.7, curtains), $99.76 Agoda ($112 Booking) | | ✈ Air Panama 7P670 Albrook 07:15 → David on Carnaval Tuesday (Mon–Sat service), $67 (24 Nov) | [→](guides/boquete.md) |
| Day 65 → 69 | **San Gerardo de Rivas** (3, +1 on 27 Nov) + **Chirripó** (Base Crestones, Day 67 → 68) ⚠️ SINAC showed **0 permits** for every February night on 27 Nov: watch for cancellations. **No permit → [Bocas del Toro](guides/bocas-del-toro.md) instead** (Day 65 is Filthy Friday) | Casa Colibri Chirripó (location 9.8; ⚠️ curtains unverified, the only dorm), $127 (3 nights around the Crestones night), Booking | | ✅ Tracopa Paso Canoas 08:00 → San Isidro; ✅ 14:30 bus → San Gerardo | [→](guides/san-gerardo-de-rivas.md) |
| ↳ Plan B: Day 65 → 68 | **Bocas del Toro** (3; only if no Chirripó permit by **Day 52**; Filthy Friday on Day 65), then Uvita from Day 68 (+1 night, Karandi $12) | Bambuda Bocas Town (location 9.2, curtains; no guest kitchen, live music), ≈ $147 incl. tax, Booking; Spanish by the Sea $53.46 (the booking you hold, free cancellation) fails on reviews: 16% below 7, cockroach complaints in 2026 | | 🚐 Hello Travel Boquete 08:00 → Bocas ≈ 12:30, $30 · out Day 68: 06:00 boat → David → Paso Canoas → ✅ Tracopa 13:20 → Uvita 16:30 | [→](guides/bocas-del-toro.md) |
| Day 69 → 71 | **Uvita** (2) | Karandi Hostel, 4-bed dorm (location 9.0, 3% below 7, big outdoor kitchen), $24, Booking; private option Ballena Oasis studio $55; curtains option Yuli $90 | | | [→](guides/uvita.md) |
| Day 71 → 73 | **Monteverde** (2) | OutBox Inn (location 9.7, curtains, kitchen), $43, Booking | Cowboy Hostel double, $66 | Buses via Quepos and Puntarenas | [→](guides/monteverde.md) |
| Day 73 → 76 | **La Fortuna** (3) | Alpha Arenal (location 9.4, curtains, kitchen), $27, Booking | | Jeep-boat-jeep | [→](guides/la-fortuna.md) |
| Day 76 → 78 | **Liberia / Rincón de la Vieja** (2) | Hostel Pura Vida (location 9.5, curtains), $28, Booking | | | [→](guides/rincon-de-la-vieja.md) |
| Day 78 → 80 | **San Juan del Sur** (2) | ⚠️ No dorm passes (location or reviews): Lobolira, whole 1-bedroom cabin (location 9.6), $44, Booking | | CR exit $8 + Nicaragua entry ≈ $12–14 ($10 stamp + border charges), cash | [→](guides/san-juan-del-sur.md) |
| Day 80 → 83 | **Ometepe** (3) | Casa Caimana, private double (location 9.0, family guesthouse, garden), $26, Booking; backup Hospedaje Central $45 (A/C) | | Ferry from San Jorge | [→](guides/ometepe.md) |
| Day 83 → 85 | **Granada** (1) + **Laguna de Apoyo** (1, new 26 Nov) | De Boca en Boca (location 9.8, curtains) $14 + Coco Bay, 10-bed dorm with breakfast (location 9.6; its daily shuttle from Granada carries the bag) $14, Booking | | Masaya volcano at night on Day 83 ($10 + ≈ $5 ride up) | [→](guides/granada.md) |
| Day 85 → 88 | **León** (3) | Casa Lula León Hostal, mixed dorm (location 9.7, 9.3 from 349 reviews; Poco a Poco dropped: bed bugs reported Aug + Oct 2026), $33, Booking | | Telica closed; El Hoyo overnight instead | [→](guides/leon.md) |
| Day 88 → 91 | **Estelí** (3) + **Somoto Canyon** day trip Day 90 (added 27 Nov) | Melody 78, 6-bed dorm with its own bathroom (location 9.5; few reviews, read the newest), $42 (3 nights), Hostelworld | Melody 78 private double $81 / Casa Vínculos $108 (3 nights) | ✅ León 05:20 → Estelí ≈ 08:20, C$110; guided Tisey and Miraflor days; ✅ Somoto: 05:30 bus C$46 + $30 tour | [→](guides/esteli.md) |
| Day 91 → 92 | Managua airport homestay (1) | Casa Robles MGA Airport Homestay (apartment, location 9.5), $17, Booking | | ✅ Estelí express → Mercado Mayoreo ≈ 2 h 30, C$110; the award leaves MGA at 07:00 | [→](guides/flight-home.md) |
| Day 92 | ✈ home | — | — | Alaska award MGA 07:00 → MIA → AS38 → PDX → SEA 22:39, 25k + $94.42 (9 seats, 27 Nov); cash ≈ $417 | [→](guides/flight-home.md) |

Every stop has its own guide in [`guides/`](guides/) (→ column): bed pick, backup and private alternative, getting there, things to do, food, and notes.

**On Google Maps (tagged 25 Nov):** everything in the guides is saved to the signed-in account, each with a visible note giving the date, the reason and the price.
- **Beds:** each night's pick is ⭐ **Starred**. Backups and private alternatives are in **🛏️ Beds – LatAm backups**, with their location score.
- **Sights:** in **Want to go**.
- **Food:** in **Restaurants**. **Drinking places:** in **Craft beer 🍺**.
- **Hikes, walks and bike routes:** in **🥾 Hikes – LatAm**, **🚶 Walks – LatAm** and **🚲 Bike – LatAm**.
- **Not on Google Maps, so not saved:**
  - Beds: the private alternatives Lobolira and Blue Door Brasil (and, on the dropped route, Hostel Residencial Botânico in Curitiba).
  - Places: Los Gigantes' Cueva de la Salamanca (and the Cabo Polonio sea-lion colony, now dropped).

## Book these first (they sell out or need you)
Every guide also has a **Book (one click)** table at the top, with dates and 1 adult pre-filled.

| # | What | Why now | One click |
|---|---|---|---|
| 0 | 🛂 **Brazil e-visa** (US$80.90) | Required for US citizens; takes up to 10 business days, and you land Day 10, so **apply today** | [Official e-visa portal (VFS)](https://brazil.vfsevisa.com/) |
| 1 | ✈ Alaska award SEA → Santiago, Day 0 (Wednesday; lands Day 1 09:15) | Your change of 6 Dec; 30k economy or 60k business, and no award seats from Day 1 to Day 11 | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=SEA&D=SCL&OD=2026-12-09&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 2 | ⛺ **Torres del Paine W campsites**: Las Torres **Camping Central** own-tent pitch, Day 3 ($90), then Vertice **Paine Grande** own-tent pitch, Day 4 → 6 ($13 a night) | ⚠️ Central had **1 pitch left** on 6 Dec (the rented tent there, $290, is the fallback); Chileno is sold out. Book Central first, then Paine Grande | [Las Torres](https://book.lastorres.com/Booking/Night/?f_inicio=2026-12-12&f_fin=2026-12-13&idioma=EN) · [Vertice](https://booking.vertice.travel/circuitoW?seniorsNumber=1&childrenNumber=0&residents=false) (pick the dates in its calendar) |
| 3 | ✈ LATAM LA67 Santiago → Puerto Natales, Day 2 09:26 ($150 on LATAM Chile's site, in pesos) + LA252 Puerto Natales → Santiago, Day 7 10:24 ($213); add a 23 kg bag each way (≈ $16.50) | Only once the campsites are confirmed; the US site asks $196 for LA67 | see the [Torres del Paine guide](guides/torres-del-paine.md#-book-one-click) |
| 4 | ✈ JetSMART Santiago → Foz do Iguaçu, Day 10 05:49 ($127 + cabin bag) | The only nonstop; it flies only some days (none on Day 9) | [Google Flights](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjYtMTItMTlqBRIDU0NMcgUSA0lHVUABSAGYAQI&curr=USD) · [jetsmart.com](https://jetsmart.com/cl/es/) |
| 5 | 🎟️ Torres del Paine park pass (CLP 48,500 ≈ $47) | Online only; needed at the Laguna Amarga gate on Day 3 | [pasesparques.cl](https://www.pasesparques.cl/es/torres-del-paine-300/parque-nacional-torres-del-paine-3412) |
| 6 | ✈ LATAM LA1322 Asunción → Montevideo, Day 14 11:50, **Light fare $210.80** (cabin bag included) | The only nonstop that day; the fare rose from $164 to $185.80 (Basic) within hours on 4 Dec | [LATAM](https://www.latamairlines.com/py/es/ofertas-vuelos?origin=ASU&inbound=null&outbound=2026-12-23T12%3A00%3A00.000Z&destination=MVD&adt=1&chd=0&inf=0&trip=OW&cabin=Economy&redemption=false&sort=RECOMMENDED) |
| 7 | 🎄 Christmas bed: Montevideo, MedioMundo 6-bed dorm, Day 14 → 17 ($63); backup Circus Hotel dorm ($63) | Christmas Eve and Day; a big city, so not tight, but book with the flight | [MedioMundo (Booking)](https://www.booking.com/hotel/uy/mediomundo-hostel.html?checkin=2026-12-23&checkout=2026-12-26&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Circus (Booking)](https://www.booking.com/hotel/uy/circus-hostel-amp-montevideo.html?checkin=2026-12-23&checkout=2026-12-26&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 8 | Day 17 crossing: Colonia Express Colonia → Buenos Aires 18:00 (UYU 2,143) + Balut Retiro → Córdoba 21:30 (cama ≈ $38) | The day after Christmas: the cheapest ferry fare and several camas were already sold out on 4 Dec (Balut: 7 seats left) | [Colonia Express](https://book.coloniaexpress.com/) · [Retiro → Córdoba (Plataforma10)](https://www.plataforma10.com.ar/servicios/buscar-pasajes/Retiro/Cordoba/10/19/26-12-2026/_/1/0/0) |
| 9 | Boquete, ONDA (Socialtel), Day 62 → 65 ($116) | Panama Carnaval 6–9 Feb, during the stay ($99.76 on Agoda, ✅ 27 Nov) | [Booking (search)](https://www.booking.com/searchresults.html?ss=Socialtel+Boquete+Boquete&checkin=2027-02-09&checkout=2027-02-12&group_adults=1&no_rooms=1&selected_currency=USD) · [Agoda](https://www.agoda.com/partners/partnersearch.aspx?hid=35353686&checkin=2027-02-09&checkout=2027-02-12&NumberofAdults=1&Rooms=1) · [✈ Air Panama to David](https://www.airpanama.com/) |
| 10 | Chirripó admission (Day 67) + Base Crestones bunk | ⚠️ SINAC showed **0 places** for every February night (27 Nov): watch for cancellations. **Needs you:** reCAPTCHA + SICORE account | [SINAC portal](https://serviciosenlinea.sinac.go.cr/) · [Base Crestones (Consorcio)](https://chirripo.org/info-util/) · **Hedge:** book [Spanish by the Sea, Bocas](https://www.booking.com/hotel/pa/spanish-by-the-sea-bocas.html?checkin=2027-02-12&checkout=2027-02-15&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) for Day 65 → 68 ($53.46, free cancellation); no permit by Day 52 → switch ([Bocas guide](guides/bocas-del-toro.md)) |
| 11 | Entry paperwork | **Yellow-fever certificate**, needed by Bolivia, Panama and Costa Rica; get the shot ≥ 10 days before Day 43 (Bolivia). Panama and Costa Rica also want an onward ticket (Panama also ~$500 proof of funds). Nicaragua's free advance registration by Day 71 | [Tica Bus (onward ticket)](https://www.ticabus.com/en/) · [Nicaragua registration](https://solicitudes.migob.gob.ni/) · [CDC: Panama entry](https://wwwnc.cdc.gov/travel/destinations/traveler/none/panama) · [CDC: Costa Rica entry](https://wwwnc.cdc.gov/travel/destinations/traveler/none/costa-rica) |
| 12 | Los Gigantes refugio, Day 19 → 21 | No published price, so message Club Andino Córdoba; bring a sleeping bag | see the [Córdoba guide](guides/cordoba.md) |
| 13 | 4M Express Puno → Chivay, Day 55 06:15 ($54) | Confirm by WhatsApp; bookings close 3 days before | [4M Express](https://www.4m-express.com/) |
| 14 | Andesmar Purmamarca → San Pedro, Day 39 03:40 | One departure a day; captcha-protected shop (also on [Plataforma10](https://www.plataforma10.com.ar/)) | [Andesmar shop](https://shop.andesmar.com/) |
| 15 | ✈ Flight home MGA → Seattle, Day 92 (25k + $94) | Book once the route is settled (9 seats on the AS38 routing, checked 27 Nov) | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=MGA&D=SEA&OD=2027-03-11&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 16 | Puno, Kantaya Hostel, Day 54 → 55 ($10.50) | The Candelaria festival is filling Puno: Booking shows 0 hostels, and both backups are sold out (27 Nov) | see the [Puno guide](guides/puno.md) |
| 17 | Cerro Champaquí refuge, Day 25 → 26 (Valle del Tabaquillo) + Hostel La Resolana, Day 26 → 27 ($22) | Refuges book by WhatsApp only; January is peak season | see the [Córdoba guide](guides/cordoba.md) |
| 18 | San Blas: Panama San Blas Tours, Perro Chico private room, Day 60 → 61 ($192.85) | Carnaval Sunday: open at normal prices on 27 Nov, but Perro Chico has only a few rooms. Free cancellation until 7 days before | [Bókun calendar](https://widgets.bokun.io/online-sales/cbade9ea-8cde-4244-a4aa-befdd27fc406/experience-calendar/245757) (pick Day 60 in the calendar) · see the [San Blas guide](guides/san-blas.md) |

## Alternatives (decide on the road)
The coast route dropped on 4 Dec (Curitiba, Florianópolis, Porto Alegre, Punta del Diablo, Cabo Polonio), the three Arequipa → Panama options, optional add-ons for the 4 spare days left before 15 Mar, and the things to recheck before each stop are in **[alternatives.md](alternatives.md)**.

## Holiday backups (checked 25 Nov; Christmas and New Year re-checked 4 Dec)
Every stay or leg that falls on a holiday has a backup: either shifted dates or a nearby town that isn't booked out. Each backup was checked live on Booking for the exact dates and 1 adult, and it's a one-click row in the guide's **Book** table (🎄 Christmas, 🎆 New Year, 🎭 Carnaval). "How tight" compares Booking's availability on our dates with the same nights a week later.

| Holiday | Stop or leg | How tight (25 Nov) | Backup: shift the dates | Backup: nearby town or other route |
|---|---|---|---|---|
| 🎄 Christmas Eve + Day (Day 15, Day 16) | [Montevideo](guides/montevideo.md), Day 14 → 17 (moved here 4 Dec: a capital with plenty of beds) | MedioMundo 6-bed **$63** on sale (✅ 4 Dec) | — | **Circus Hotel** dorm, $63 (location 9.2, no curtains); Youki Haus $67 only as a last resort (owner complaints) |
| 🎄 Christmas Eve buses | Montevideo city buses, Day 15 | Last departures ≈ 19:30 on 24 Dec (Dec 2025 news); the 2026 timetable comes out mid-December | — | Walk: the Christmas Eve plan stays in Ciudad Vieja and on the Rambla |
| 🎄 Day 17 transport (the day after Christmas) | [Colonia → Buenos Aires → Córdoba](guides/colonia.md) | Colonia Express 18:00 on sale (its cheapest fare already gone); Balut 21:30 cama 7 seats left (✅ 4 Dec); COT's Day 17 timetable goes on sale ≈ 2 weeks ahead | Colonia Express 16:00 or 20:15; other night buses from Retiro | ✈ Aerolíneas Aeroparque → Córdoba 20:30, $78 (via the 16:00 ferry) + an extra Aldea night ($15) |
| 🎆 New Year's Eve + Day (Day 22, Day 23) | [Córdoba](guides/cordoba.md) city, Day 21 → 25 (moved here 4 Dec: Argentina's second city) | Aldea dorm **$55** for the 4 nights on sale; 10 hostels still on Hostelworld (✅ 4 Dec) | — | **Lacandona Hostel** dorm, $42 (location 9.6; ⚠️ 14% of reviews below 7, no curtains); or Morada Hostel on Hostelworld ($65, 90% from 416 reviews) |
| January peak season | [Purmamarca](guides/quebrada-de-humahuaca.md), Day 38 → 39 | MiskyPacha double with bathroom **$31** (✅ 2 Dec; the pick since 2 Dec) | — | **Jujuy city**, where the same 03:40 Andesmar bus starts at 02:45: El Balcón de la Tata, dorm, location 9.9, $21 |
| Bolivia 22 Jan holiday · Alasitas fair in La Paz from 24 Jan | the [jeep tour](guides/uyuni-jeep-tour.md) (Day 43 → 45); [La Paz](guides/la-paz.md), Day 50 → 53 | No squeeze seen; La Paz pick Raven $35 (✅ 2 Dec) | — | — |
| Candelaria, Puno (main days ≈ 2–9 Feb) | [Puno](guides/puno.md), **Day 54 → 55** (inside the festival) | ⚠️ Booking has **no hostel beds**; the pick Kantaya ($10.50) is still on sale on Hostelworld (✅ 2 Dec), so **book it now** | — | Iguana Hostel $10.35 or Koala Hostel $10.26 (Hostelworld) |
| 🎭 Panama Carnaval, Sat 6 – Tue 9 Feb | [Panama City](guides/panama-city.md) Day 59 → 62, the [San Blas](guides/san-blas.md) tour Day 60 → 61, and the Air Panama flight to [Boquete](guides/boquete.md) on Carnaval Tuesday (Day 62) | Prices flat in Panama City and Boquete (✅ 27 Nov); San Blas is a Carnaval getaway, so book the tour early | — | **David**, an hour below Boquete: Penny House, dorm, location 9.4 ($41 for the old dates) |

## Biggest risks
- **Bolivian road blockades.** A diesel price rise on 24 Nov set off a blockade on the Oruro–Potosí–Sucre road and an indefinite strike by the Sucre-region drivers' union. Re-check the week before Day 43. The Potosí night is the buffer if the jeep tour runs late.
- **Iruya road (Days 36–38):** the gravel road can close for hours or days after January rain. If it's shut, stay in Tilcara or Humahuaca and do Hornocal; check with the Humahuaca terminal the day before.
- **Day 17 (the day after Christmas):** COT publishes its Day 17 Montevideo → Colonia timetable only ≈ 2 weeks ahead, and the cheapest ferry fare and several night-bus camas were already sold out on 4 Dec. Book the ferry and the Retiro → Córdoba bus early; the fallback is the Aerolíneas 20:30 flight to Córdoba ($78) plus a night at Aldea.
- **Volcán Barú** summit road closed by a landslide on 7 Jul 2026, with no reopening notice found. **Telica** (León) is closed "until further notice".
- January bus timetables in Argentina weren't on sale yet. Re-check 2–3 weeks out.

## Getting to the beds (Google Maps, 24 Nov; terminals corrected 26 Nov)

> **Updated 2 Dec** for the re-checked picks (Google Maps routes recomputed by the map agents; every guide's map and walk times now match its pick).
Every guide's booking table now has a **Getting there** column: the property found on Google Maps and routed from where you arrive (bus terminal, pier, airport) at midday on the check-in date, with a one-click Maps route. **Picks that aren't a simple walk:**

| Stop | Bed | How |
|---|---|---|
| [Santiago](guides/santiago.md) | Dorm pick: Hostal Forestal | 🚌 ≈ 46 min from SCL (Centropuerto to República, Metro L1 to Baquedano, then 🚶 6 min); Day 10: Transvip shared van from the door at ≈ 03:00 |
| [Puerto Natales](guides/torres-del-paine.md) | Dorm pick: Puma House | 🚶 13 min from the Rodoviario (the park buses); shared minibus from the airport, CLP 4,000 |
| [Foz do Iguaçu](guides/foz-do-iguacu.md) | Dorm pick: El Shaddai Hostel e Pousada | 🚌 city bus 45 Rodoviária Internacional → TTU, then 🚶 10 min (650 m) (🚕 ≈ 11 min, 3.8 km); falls buses leave from the TTU |
| [Asunción](guides/asuncion.md) | Dorm pick: Hostel Chaton | 🚌 25 min from the bus terminal (walk 6 min → bus 15-4 → walk 3 min; city buses take only the Más or Jaha card, no cash) |
| [Montevideo](guides/montevideo.md) | Dorm pick: MedioMundo Hostel | 🚌 ≈ 1 h from Carrasco airport (bus 701 → bus 199; taxi ≈ 36 min); Day 17: bus 407 or a taxi to Tres Cruces for the 09:30 COT |
| [Córdoba](guides/cordoba.md) | Dorm pick: Aldea Hostel Córdoba | 🚌 14 min (bus 29) from the bus terminal (walk 32 min, too far with the pack); centre 16 min on foot |
| [Cafayate](guides/cafayate.md) | Pick (private, same price as a dorm bed): Hostel Alelí | 🚕 ≈ 4 min from the Aconquija bus stop, or the host's lift (19 min, 1.3 km on foot); plaza 1 block away |
| [Salta](guides/salta.md) | Dorm pick: Casa Puka | 🚕 ≈ 8 min (2.1 km) or 🚌 bus 2E, 17 min from the bus terminal (28 min, 2.0 km on foot); Plaza 9 de Julio 10 min on foot |
| [Tilcara](guides/quebrada-de-humahuaca.md) | Pick (private, no dorm passes on reviews): Posada Suyay (since 4 Dec; Hospedaje Familiar sold out) | 🚶 10 min (750 m) from the bus stop; plaza 4 min on foot |
| [Iruya](guides/quebrada-de-humahuaca.md) | Pick (private): Hospedaje Ale | 🚶 7 min (450 m) up steep cobbled lanes from the Iruya bus terminal: go with a daypack, big bag in the Humahuaca terminal's left-luggage (Day 36 → 38) |
| [Purmamarca](guides/quebrada-de-humahuaca.md) | Pick (private): MiskyPacha | 🚶 3 min (240 m) from the bus terminal; 🚶 11 min (700 m) to the 03:40 Andesmar stop on RN52 (or a remís via the host) |
| [Sucre](guides/sucre.md) | Dorm pick: Villa Oropeza Hostel | 🚕 ≈ 12 min from the bus terminal (walk 31 min, 2.2 km); centre 5 min on foot |
| [Potosí](guides/potosi.md) | Pick (private): Los Faroles Hostal | 🚕 ≈ 19 min from the new bus terminal (walk 1 hr 9 min, 4.2 km), or a minibus to the centre + 🚶 6 min; local minibuses run (no Google bus data) |
| [La Paz](guides/la-paz.md) | Dorm pick: Raven La Paz | 🚐 minibus 212 from El Alto airport to Plaza Isabel la Católica (≈ Bs 4), then 🚶 4 min (250 m); or 🚕 ≈ 35 min (bus terminal 🚕 ≈ 18 min); Plaza San Francisco 38 min on foot |
| [Isla del Sol](guides/copacabana-isla-del-sol.md) | Isla del Sol, Day 53 → 54: Inti Wasi Lodge | ⛴️ boat to Yumani pier, then 🥾 13 min (600 m) up the stairway with a daypack (the big bag stays in Copacabana) |
| [Puno](guides/puno.md) | Dorm pick: Kantaya Hostel | 🚕 ≈ 10 min from the bus terminal (walk 28 min, 1.9 km); centre 6 min on foot |
| [Colca](guides/colca-canyon.md) | Sangalle oasis, Day 56 → 57: Paraíso Las Palmeras | 🚌 bus Cruz del Cóndor → Cabanaconde, big bag left on the plaza (ask at Cabanaconde Backpackers), then 🥾 trail down with a daypack (1 h 34 min, 5.1 km on Google; ≈ 2–3 h down, 3–4 h back up at dawn) |
| [Arequipa](guides/arequipa.md) | Dorm pick: Lonko Hostel | 🚕 ≈ 14 min from the Terminal Terrestre (walk 1 h 2 min, 4.1 km); Plaza de Armas 11 min on foot |
| [Panama City](guides/panama-city.md) | Dorm pick: El Machico Hostel | 🚇 Metro L2 → L1 from Tocumen to Iglesia del Carmen ($0.85, ≈ 60–75 min), then 🚶 16 min (1.2 km); or 🚕 ≈ 33 min; ℹ️ 56 min on foot to the centre, buses run |
| [Uvita](guides/uvita.md) | Dorm pick: Karandi Hostel | 🚕 ≈ 3 min from the Costanera bus stop with the bag (walk 28 min, 2.1 km); park entrance 17 min on foot |
| Laguna de Apoyo ([Granada guide](guides/granada.md)) | Dorm pick: Coco Bay | 🚐 Coco Bay's daily shuttle from Granada (≈ 30–40 min, door to door); no public bus to the shore (Masaya bus + taxi down) |
| [León](guides/leon.md) | Dorm pick: Casa Lula León Hostal | 🚕 ≈ 11 min (3.4 km) from La Terminal (walk 28 min, 2.1 km); cathedral 4 min on foot |
| [Estelí](guides/esteli.md) | Dorm pick: Melody 78 Hostel & Suites | 🚕 ≈ 8 min from COTRAN Sur (walk 24 min, 1.7 km); centre 7 min on foot |

**26 Nov correction:** in 19 stops the routes had started from the town's centre point instead of the real bus terminal, pier or metro station. They now start from the terminal Google Maps names (e.g. León's La Terminal, Puno's Terminal Terrestre, Liberia's Terminal Municipal, Siqueira Campos metro in Rio). León and Puno picks are now a short taxi ride from the terminal; Boquete's, Colonia's and San Juan del Sur's are now short walks.

Everything else is a walk of 25 minutes or less, or a short bus ride. Where Google Maps has no bus data (Potosí, Sucre, La Paz, Boquete, Ometepe), local minibuses still run; the taxi time is Google's driving estimate.

## Location score (aim ≥ 9.0, checked 24–25 Nov)

> ⚠️ **Superseded 2 Dec** by the full re-check (user rule, refined 2 Dec: Booking location ≥ 9.0, ideally ≥ 9.4, reachable by public transport with the bag, good reviews, then the cheapest bed; curtains and atmosphere only break ties). The at-a-glance table and the guides hold the current picks; this section is the 24–25 Nov history.
Every bed in the guides' **Book** tables shows its **location** score: Booking.com's guest score, or Hostelworld's *(HW)* where the property isn't on Booking. ⚠️ marks scores below 9.0. Most picks already scored 9.0–9.9. **Six picks below 9.0 were swapped on 25 Nov**; the old picks became the backups:

| Stop | New pick (location, total) | Old pick (location, total) | Δ | Notes |
|---|---|---|---:|---|
| [Cabo Polonio](guides/cabo-polonio.md) (dropped 4 Dec) | **Hostel Albatros 9.4**, $70 | Green House 8.7, $50 | +$20 | 9.1 overall, 1% below 7, kitchen, no noise complaints |
| [Tilcara](guides/quebrada-de-humahuaca.md) | **Tilcara Mística 9.5**, $23 | Casa Colores 8.8, $11 | +$12 | 160 m from the plaza; one Nov 2026 review says patio noise carries into the dorms |
| [San Pedro](guides/san-pedro-de-atacama.md) | **Hostal Lackuntur 9.4**, 4-bed dorm, $74 for 4 nights ($55 for 3 since 26 Nov; Booking 9.3, 1,228 reviews, 1% below 7) | Casa Voyage 8.8, $65 | +$9 | Found in the 25 Nov sweep. It's cheaper than the proposed Backpackers San Pedro ($84.80), which stays as the backup. Shared kitchen, "far from a party"; no bunk curtains |
| [San Juan del Sur](guides/san-juan-del-sur.md) | ~~Nalu Nalu 9.6, $18~~ sold out Day 78 → 80 (27 Nov) | SaltWater 8.7, **$25 (the pick again)** | — | Kitchen and breakfast; the 6-bed dorm is hot (no AC), so consider the 4-bed at $24 |
| [Ometepe](guides/ometepe.md) | **Guest House Nena 9.4**, private double, $36 for 3 nights | Life is Good 8.3, $30 | +$6 | No dorm scores ≥ 9.0 here. 0.3 km from the port; street noise, so bring earplugs |

**Net: +$32** for the six.

**Also changed on 25 Nov:**
- **Paraty:** the pick is now **Girassol Hostel 9.7** ($12, 4 min from the rodoviária) instead of Oxê (9.0, $16, a 30-min walk with no bus). That saves $4 and removes the walk flag.
- **Uvita:** Cascada Verde scores **9.0 on Booking** (954 reviews), and Booking is $3 cheaper ($23). It stays the pick.
- **Backups ≥ 9.0** replace the ones below 9.0:
  - Ilha Grande: Mahalo, 9.3, $34.
  - Paraty: Morada do Sol, 9.1, $17.
  - Córdoba: Lacandona, 9.6, $21.
  - Monteverde: OutBox Inn, 9.7, $43.
  - Ometepe: Nómadas, a dorm at 9.2, $31; it opened in 2026 and has only 25 reviews.

**Still below 9.0:**
- **La Paz backup:** Hotel Martí, 8.9 *(HW)*. Booking has no other dorm ≥ 9.0 besides the pick, La Casa Bonita (9.3).
- **Old picks that are now backups:** El Nómada, Green House, Casa Colores, SaltWater, Life is Good, Casa Voyage.
- **Uvita backup:** Shipwrecked, 8.8.

Each guide's private alternative was already chosen location-first, and all of them score 9.2 or higher (San Gerardo's El Pelícano isn't scored).

## Money
**Expected spend ≈ $7.95–8.55k** (≈ $86–93/day all-in). **Carry ≈ $9.55k**, which includes a ≈ $1k private-room buffer. *(6 Dec, route v7: the Chile start and the W trek, ≈ +$0.7k against v5. 27 Nov: +6 hub nights, the San Blas tour ($193 + $25 fees) and its extra night, home Day 92. 2 Dec: every bed re-checked (location ≥ 9.0, curtains, reviews, then the cheapest passing bed), +$199; later that day re-ranked with curtains only as a tie-breaker and reachability with the bag as a must, −$166. 3 Dec: Hostelworld atmosphere check swapped Salta to Casa Puka and Arequipa to Lonko, −$5.)*
- **Living ≈ $4.02k** (≈ $44/day). Beds at the picks come to ≈ $1.57k for Day 1 → 92.
- **Transport ≈ $1.87–2.22k** (three Chilean flights since v7).
- **Uyuni tour ≈ $0.3k; W trek gear rental ≈ $0.17k.**
- **Fees and admin ≈ $0.72–0.86k** (incl. Cerro Toco and the Somoto tour).

Points: Alaska 30k (economy) or 60k (business) for SEA → SCL, + 25k home. Details: [budget-forecast.md](budget-forecast.md).

## Guides
**Region notes** (transport spine, region-wide warnings, totals, open issues):
- [Brazil](guides/brazil.md) (only Iguaçu since v7)
- [Paraguay + Uruguay](guides/paraguay-uruguay.md)
- [Argentina](guides/argentina.md)
- [Chile + Bolivia](guides/chile-bolivia.md)
- [Southern Peru + Panama](guides/peru-panama.md)
- [Costa Rica + Nicaragua](guides/costa-rica-nicaragua.md)

**Stops, in order:**
- **Chile:** [Santiago](guides/santiago.md) → ✈ [Torres del Paine (Puerto Natales, W trek)](guides/torres-del-paine.md) → ✈ [Santiago](guides/santiago.md) (Cajón del Maipo, Valparaíso)
- **Brazil:** ✈ [Foz do Iguaçu](guides/foz-do-iguacu.md)
- *Dropped 6 Dec (route v7, kept as alternatives):* [Teresópolis](guides/teresopolis.md), [Rio de Janeiro](guides/rio-de-janeiro.md), [Ilha Grande](guides/ilha-grande.md), [Paraty](guides/paraty.md), [São Paulo](guides/sao-paulo.md)
- **Paraguay:** [Asunción](guides/asuncion.md)
- **Uruguay:** ✈ [Montevideo](guides/montevideo.md) (Christmas) → [Colonia stopover](guides/colonia.md)
- *Dropped 4 Dec (kept as alternatives):* [Curitiba + Serra Verde](guides/curitiba.md), [Florianópolis](guides/florianopolis.md), [Porto Alegre](guides/porto-alegre.md), [Punta del Diablo](guides/punta-del-diablo.md), [Cabo Polonio](guides/cabo-polonio.md); [Encarnación](guides/encarnacion.md) since 27 Nov
- **Argentina:** [Córdoba + Los Gigantes](guides/cordoba.md) → [Cafayate](guides/cafayate.md) → [Salta](guides/salta.md) → [Quebrada de Humahuaca](guides/quebrada-de-humahuaca.md)
- **Chile and Bolivia:** [San Pedro de Atacama](guides/san-pedro-de-atacama.md) → [Jeep tour to Uyuni](guides/uyuni-jeep-tour.md) → [Potosí](guides/potosi.md) → [Sucre](guides/sucre.md) → [La Paz](guides/la-paz.md) → [Copacabana + Isla del Sol](guides/copacabana-isla-del-sol.md)
- **Peru:** [Puno](guides/puno.md) → [Colca Canyon](guides/colca-canyon.md) → [Arequipa](guides/arequipa.md)
- **Panama:** [Panama City](guides/panama-city.md) → [San Blas](guides/san-blas.md) → [Boquete](guides/boquete.md)
- **Costa Rica:** [San Gerardo de Rivas (Chirripó)](guides/san-gerardo-de-rivas.md) → [Uvita](guides/uvita.md) → [Monteverde](guides/monteverde.md) → [La Fortuna](guides/la-fortuna.md) → [Rincón de la Vieja](guides/rincon-de-la-vieja.md)
- **Nicaragua:** [San Juan del Sur](guides/san-juan-del-sur.md) → [Ometepe](guides/ometepe.md) → [Granada](guides/granada.md) → [León](guides/leon.md) → [Estelí](guides/esteli.md) → [Flight home](guides/flight-home.md)

**Optional extras** (all options and add-ons: [alternatives.md](alternatives.md)): [Huacachina + Paracas](guides/huacachina-paracas.md) (+3 days, Arequipa → Lima overland; option C). [Somoto Canyon](guides/somoto.md) is now in the plan (a day trip from Estelí).
