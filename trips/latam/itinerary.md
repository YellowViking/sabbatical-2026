# Latin America itinerary, route v5 (Day 1 → 94)

**Status:** draft for review. **Nothing is booked.**
- **Trip days, not dates (27 Nov).** **Day 1 = Tue 8 Dec 2026**, arrival in Rio (`start` in [schedule.json](schedule.json)); Day 0 is the flight there. Every guide, table and map counts trip days ("Day 41", "Day 41 → 45" = arrive → leave), so the plan can be shared and shifted without rewriting it. Only fixed-calendar facts (Christmas, Carnaval, holidays), check dates and the dates inside booking links stay as real dates.
- **To move things:** change `start` (whole trip) or a stay's `nights` in schedule.json and run `python3 tools/latam/reschedule.py --apply`. It renumbers later trip days, recomputes holiday tags, moves every booking-link date and redraws both maps; then re-check the weekday-only services it lists.
- Beds, buses, ferries and flights were checked live on **24 Nov 2026** for the exact dates and 1 adult, in **USD**.
- ✅ = read on the operator's or property's own site. ≈ = estimate or an aggregator/AI summary.
- Dates assume the **Alaska business award on Day 0** (SEA 09:15 → PHL → MIA → AA905 → Rio Day 1 09:25, 60k + $26). Booking a different date shifts everything by the same amount.

Route and reasoning: [route-v5-brainstorm.md](route-v5-brainstorm.md). Map: [interactive route map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v5/trips/latam/latam-route-draft.svg) (click a stop for its guide) · [alternatives map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v5/trips/latam/latam-alternatives-map.svg).

[![Route map: Rio → south Brazil → Uruguay → the Andes → Central America, 37 numbered stops](latam-route-draft.svg)](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v5/trips/latam/latam-route-draft.svg)

<sub>🖱️ Click the map to open the interactive version, where each stop opens its guide.</sub>

## At a glance

| Dates | Stop (nights) | Dorm pick: total, channel | Private alt (location first) | Getting there | Guide |
|---|---|---|---|---|---|
| Day 1 → 5 | **Rio de Janeiro** (4) | Discovery Hostel, Glória, 9-bed dorm (location 9.6, curtains, social, breakfast), $70, Booking | Studio da Lu, $154 | ✈ Alaska award; GIG → Copacabana by BRT + metro | [→](guides/rio-de-janeiro.md) |
| Day 5 → 7 | **Ilha Grande** (2) | Balaio Hostel (location 9.7, curtains), $41, Booking | Blue Door Brasil, $95 | 07:00 Costa Verde to Conceição de Jacareí + 09:30 Porto Real flex boat → Abraão 09:50, ≈ $23 (05:00 bus + 08:00 state ferry is $13; door-to-door van $44) | [→](guides/ilha-grande.md) |
| Day 7 → 8 | **Paraty** (1) | Girassol Hostel by Katita (location 9.7, 1 block from the bus station; street noise, bring earplugs), $12, Booking | Morada do Sol (curtains), $18 | Ferry + Colitur bus | [→](guides/paraty.md) |
| Day 8 → 10 | **São Paulo** (2) | Lamparina (location 9.5, curtains, stove), $29, Booking | Zen Hostel Brasil, $42 | ✅ Reunidas 09:00 → 15:40, $19.89 (MASP is free on Tuesdays) | [→](guides/sao-paulo.md) |
| Day 10 → 11 | **Curitiba** (1) + Serra Verde train | Hostel Matilda, by the Largo da Ordem (location 9.5; 4-bed dorm; street traffic noise), $11, Booking | Bela Curitiba (curtains), $17 | ✅ Penha 07:30 → 14:00, $19.60; ✅ train Day 11 08:30, R$70; bus back 16:10 | [→](guides/curitiba.md) |
| Day 11 → 12 | night bus | — | — | ✅ Catarinense 21:00 → 07:00, $48.70 | [→](guides/curitiba.md) |
| Day 12 → 14 | **Foz do Iguaçu** (2) | El Shaddai Hostel e Pousada, 6-bed dorm (Hostelworld location 9.6, 96% from 1,587 reviews; not on Booking; breakfast, stove kitchen, pool; 🚶 10 min from the TTU), $32 + fee, Hostelworld | The Lodge Iguassu (pods), $35 | Falls: Brazil side R$131, Argentina side ARS 60,000 | [→](guides/foz-do-iguacu.md) |
| Day 14 → 15 | night bus | — | — | ✅ Nordeste Foz 16:30 → Florianópolis 08:10, R$276.99 ($46.50) | [→](guides/florianopolis.md) |
| Day 15 → 17 | **Florianópolis** (2) | Mama Africa Hostel, Lagoa (location 9.5, 2% below 7, breakfast), $27, Booking | Pequi (curtains, quiet hours; 6 min from the bus instead of 14), $32 | Bus 2120 Rita Maria → Lagoa (44 min) | [→](guides/florianopolis.md) |
| Day 17 → 19 | **Porto Alegre** (2, Christmas) | Espaço Semente private single (location 10; Redenção park 19 min on foot), $30, Booking | Pousada&Hostellar dorm ≈ $28 (every sight by bus, 21 reviews) | ✅ Nordeste Florianópolis 08:00 → 14:25, R$178.99 (≈ $30); leave the bag at the hostel on Day 19 (the Rodoviária's left-luggage shuts at 20:00 on Saturdays) | [→](guides/porto-alegre.md) |
| Day 19 → 20 | night bus | — | — | ✅ Planalto Porto Alegre 23:30 → Chuí 09:00, R$267.95 ($45) | [→](guides/porto-alegre.md) |
| Day 20 → 21 | **Punta del Diablo** (1) | Pueblo Arriba Hostel, 8-bed dorm (location 9.1; kitchen, pool), $30, Booking | Mar de Fondo 4-bed, $26 (⚠️ one bed-bug report, Feb 2026) | ✅ COT Chuy 11:30 → Punta del Diablo 12:15 (or Rutas del Sol 12:45 → 13:50), then 🚕 ≈ 5 min to the hostel; Santa Teresa park free | [→](guides/punta-del-diablo.md) |
| Day 21 → 23 | **Cabo Polonio** (2) | Hostel Albatros, 6-bed dorm (location 9.5; kitchen), $70, Booking | Lo de Milton, Barra de Valizas, $66 | From Punta del Diablo via Rocha (Rutas del Sol 09:20, then 13:30 → gate 14:30) + 4x4 truck $12 return (it carries the bag); no ATM | [→](guides/cabo-polonio.md) |
| Day 23 → 25 | **Montevideo**, New Year (2) | MedioMundo Hostel (location 9.4, curtains; no NYE surcharge), $50, Booking | | | [→](guides/montevideo.md) |
| Day 25 | Colonia stopover → ferry → night bus | — | — | COT 09:30 → Colonia 12:20, $14; ✅ Colonia Express 18:00 → BA 19:15, $48; El Práctico 22:20 → Córdoba 07:10, $44 | [→](guides/colonia.md) |
| Day 26 → 33 | **Córdoba** (2 + 1) + **Los Gigantes refugio** (2) + **Cerro Champaquí** (2, added 27 Nov) | Aldea Hostel, 3 nights $41, Booking; Club Andino refugio Day 28 → 30 (price on request); Champaquí: Valle del Tabaquillo refuge 7 → 8 (WhatsApp) + Hostel La Resolana, Villa Alpina, 8 → 9, $22 | | Free Condorito day trip Day 27 by COATA; Sarmiento bus to Los Gigantes Mon/Wed only; Champaquí: Lep to Villa General Belgrano + remís, free online declaration (guide optional) | [→](guides/cordoba.md) |
| Day 33 → 34 | night bus + Aconquija bus | — | — | Córdoba → Tucumán overnight; Aconquija 06:00 → Cafayate via Tafí | [→](guides/cafayate.md) |
| Day 34 → 36 | **Cafayate** (2) | Hostel Alelí private room, shared bath (location 9.8; same price as a dorm bed; the host gives lifts from the bus), $29, Booking | La Montaña B&B, $86 | | [→](guides/cafayate.md) |
| Day 36 → 38 | **Salta** (2) | Casa Puka (Hostelworld location 99, atmosphere 100, curtains), $22.88 + fee, Hostelworld | Hostel Marilian (location 9.4, curtains), $24 (Booking option) | ✅ Flecha Bus 11:30 → 15:20, ≈ $18 | [→](guides/salta.md) |
| Day 38 → 41 | **Tilcara** (1) + **Iruya** (1, new 26 Nov) + **Purmamarca** (1) | Hospedaje Familiar Tilcara, 1-bedroom flat $23 + Hospedaje Ale (private; Iruya has no dorms) $37 + MiskyPacha double $31 (no dorm in these villages passes on reviews), Booking | Nido de Cóndores (quiet), $65 | Humahuaca → Iruya 08:20 (≈ 3 h, gravel road; can wash out in January); go to Iruya with a daypack and leave the big bag at the Humahuaca terminal | [→](guides/quebrada-de-humahuaca.md) |
| Day 41 | over the Andes | — | — | ✅ **Andesmar Purmamarca 03:40 → San Pedro 11:30**, ARS 120,000 (Plataforma10, 26 Nov) | [→](guides/san-pedro-de-atacama.md) |
| Day 41 → 45 | **San Pedro de Atacama** (4; +1 on 27 Nov) | Two picks, book on price nearer the date: Hostal Lackuntur (location 9.4, quiet, kitchen), $73, Booking · or Backpackers San Pedro (social, Hostelworld atmosphere 97), ≈ $84, Hostelworld (4 nights) | Hostal Ayni, $180 (4 nights) | Cerro Toco Day 44, Vulcano CLP 85,000 ≈ $83 (Day 43 is the weather buffer) | [→](guides/san-pedro-de-atacama.md) |
| Day 45 → 47 | **Jeep tour to Uyuni** (2) | Estrella del Sur, $260–280 + Bs 210–250 park/border fees (cash) | backup World White Travel $275 | Incahuasi often skipped in January (flooding); mirror effect likely | [→](guides/uyuni-jeep-tour.md) |
| Day 47 → 49 | **Potosí** (2; 2nd night added 26 Nov, LP pick: mine + mint) | Los Faroles (private; no decent dorm), $57, Booking | Colonial, ≈ $120 | Uyuni → Potosí 15:00–18:30, $11–15 | [→](guides/potosi.md) |
| Day 49 → 52 | **Sucre** (3) | Villa Oropeza (curtains, 2 kitchens), $17, Agoda | Los Balcones, $50 | Potosí → Sucre 13:00/14:00, $7–8 | [→](guides/sucre.md) |
| Day 52 | ✈ | — | — | ✅ BoA via Cochabamba 09:05 → 11:25, $49 (no nonstop) | [→](guides/la-paz.md) |
| Day 52 → 55 | **La Paz** (3) | Raven La Paz, Sopocachi (location 9.4, curtains, kitchen), $35, Booking | Hotel Sagarnaga, $60 | Death Road ≈ $85; Pico Austria ≈ $80–115 | [→](guides/la-paz.md) |
| Day 55 → 56 | **Isla del Sol** (1; the Copacabana night went to Potosí) | Inti Wasi Lodge, $18, Booking | Hostal Inti Wayra, $26 | La Paz → Copacabana 07:30, $7; boat 13:30; back Mon for the **18:00** Puno bus (or the 10:30 boat + 13:30 bus) | [→](guides/copacabana-isla-del-sol.md) |
| Day 56 → 57 | **Puno** (1) | Kantaya Hostel (location 9.5 on HW; curtains per one review), $10.50, Hostelworld | | ✅ Titicaca Bolivia Bus 18:00 → ≈ 21:00, $9 (13:30 if you skip the ridge walk) | [→](guides/puno.md) |
| Day 57 → 59 | **Chivay** (1) + **Sangalle oasis** (1) | Samay Lodge $12 + Paraíso Las Palmeras $32, Booking | | ✅ 4M Express Puno 06:15 → Chivay ~12:30, $54; boleto turístico S/70 | [→](guides/colca-canyon.md) |
| Day 59 → 61 | **Arequipa** (2) | Lonko Hostel (location 9.5, rooftop terrace, social), $21, Booking | Los Andes B&B, $47 | Climb out of the canyon 05:00, 09:30 bus from Cabanaconde, S/35 | [→](guides/arequipa.md) |
| Day 61 | ✈ ✈ (**3 open options**) | — | — | **A:** Sky 06:50 + Copa CM760 13:20, $326 cash (two tickets, 4 h 45 gap). **B:** Lima night + Copa 10:30 on 17,500 United miles. **C:** overland via Huacachina + Paracas, award from Lima on Day 65 (+3 days) | [→](guides/panama-city.md) |
| Day 61 → 64 | **Panama City** (1 + 1, around San Blas) | El Machico (curtains, big kitchen; keeps the pack), $19 + $19, Booking | | Tocumen → city by Metro, $0.85 | [→](guides/panama-city.md) |
| Day 62 → 63 | **San Blas** (1, island tour; added 27 Nov) | Panama San Blas Tours, **Isla Perro Chico** private room (shared bath), meals + boat trip, $192.85 + ≈ $25 cash fees | | 🚙 4×4 pickup 05:20 at El Machico → back ≈ 12:00 next day | [→](guides/san-blas.md) |
| Day 64 → 67 | **Boquete** (3, Carnaval) | ONDA Boquete (location 9.7, curtains), $99.76 Agoda ($112 Booking) | | ✈ Air Panama 7P670 Albrook 07:15 → David on Carnaval Tuesday (Mon–Sat service), $67 (24 Nov) | [→](guides/boquete.md) |
| Day 67 → 71 | **San Gerardo de Rivas** (3, +1 on 27 Nov) + **Chirripó** (Base Crestones, Day 69 → 70) ⚠️ SINAC showed **0 permits** for every February night on 27 Nov: watch for cancellations. **No permit → [Bocas del Toro](guides/bocas-del-toro.md) instead** (Day 67 is Filthy Friday) | Casa Colibri Chirripó (location 9.8; ⚠️ curtains unverified, the only dorm), $127 (3 nights around the Crestones night), Booking | | ✅ Tracopa Paso Canoas 08:00 → San Isidro; ✅ 14:30 bus → San Gerardo | [→](guides/san-gerardo-de-rivas.md) |
| ↳ Plan B: Day 67 → 70 | **Bocas del Toro** (3; only if no Chirripó permit by **Day 54**; Filthy Friday on Day 67), then Uvita from Day 70 (+1 night, Karandi $12) | Bambuda Bocas Town (location 9.2, curtains; no guest kitchen, live music), ≈ $147 incl. tax, Booking; Spanish by the Sea $53.46 (the booking you hold, free cancellation) fails on reviews: 16% below 7, cockroach complaints in 2026 | | 🚐 Hello Travel Boquete 08:00 → Bocas ≈ 12:30, $30 · out Day 70: 06:00 boat → David → Paso Canoas → ✅ Tracopa 13:20 → Uvita 16:30 | [→](guides/bocas-del-toro.md) |
| Day 71 → 73 | **Uvita** (2) | Karandi Hostel, 4-bed dorm (location 9.0, 3% below 7, big outdoor kitchen), $24, Booking; private option Ballena Oasis studio $55; curtains option Yuli $90 | | | [→](guides/uvita.md) |
| Day 73 → 75 | **Monteverde** (2) | OutBox Inn (location 9.7, curtains, kitchen), $43, Booking | Cowboy Hostel double, $66 | Buses via Quepos and Puntarenas | [→](guides/monteverde.md) |
| Day 75 → 78 | **La Fortuna** (3) | Alpha Arenal (location 9.4, curtains, kitchen), $27, Booking | | Jeep-boat-jeep | [→](guides/la-fortuna.md) |
| Day 78 → 80 | **Liberia / Rincón de la Vieja** (2) | Hostel Pura Vida (location 9.5, curtains), $28, Booking | | | [→](guides/rincon-de-la-vieja.md) |
| Day 80 → 82 | **San Juan del Sur** (2) | ⚠️ No dorm passes (location or reviews): Lobolira, whole 1-bedroom cabin (location 9.6), $44, Booking | | CR exit $8 + Nicaragua entry ≈ $12–14 ($10 stamp + border charges), cash | [→](guides/san-juan-del-sur.md) |
| Day 82 → 85 | **Ometepe** (3) | Casa Caimana, private double (location 9.0, family guesthouse, garden), $26, Booking; backup Hospedaje Central $45 (A/C) | | Ferry from San Jorge | [→](guides/ometepe.md) |
| Day 85 → 87 | **Granada** (1) + **Laguna de Apoyo** (1, new 26 Nov) | De Boca en Boca (location 9.8, curtains) $14 + Coco Bay, 10-bed dorm with breakfast (location 9.6; its daily shuttle from Granada carries the bag) $14, Booking | | Masaya volcano at night on Day 85 ($10 + ≈ $5 ride up) | [→](guides/granada.md) |
| Day 87 → 90 | **León** (3) | Casa Lula León Hostal, mixed dorm (location 9.7, 9.3 from 349 reviews; Poco a Poco dropped: bed bugs reported Aug + Oct 2026), $33, Booking | | Telica closed; El Hoyo overnight instead | [→](guides/leon.md) |
| Day 90 → 93 | **Estelí** (3) + **Somoto Canyon** day trip Day 92 (added 27 Nov) | Melody 78, 6-bed dorm with its own bathroom (location 9.5; few reviews, read the newest), $42 (3 nights), Hostelworld | Melody 78 private double $81 / Casa Vínculos $108 (3 nights) | ✅ León 05:20 → Estelí ≈ 08:20, C$110; guided Tisey and Miraflor days; ✅ Somoto: 05:30 bus C$46 + $30 tour | [→](guides/esteli.md) |
| Day 93 → 94 | Managua airport homestay (1) | Casa Robles MGA Airport Homestay (apartment, location 9.5), $17, Booking | | ✅ Estelí express → Mercado Mayoreo ≈ 2 h 30, C$110; the award leaves MGA at 07:00 | [→](guides/flight-home.md) |
| Day 94 | ✈ home | — | — | Alaska award MGA 07:00 → MIA → AS38 → PDX → SEA 22:39, 25k + $94.42 (9 seats, 27 Nov); cash ≈ $417 | [→](guides/flight-home.md) |

Every stop has its own guide in [`guides/`](guides/) (→ column): bed pick, backup and private alternative, getting there, things to do, food, and notes.

**On Google Maps (tagged 25 Nov):** everything in the guides is saved to the signed-in account, each with a visible note giving the date, the reason and the price.
- **Beds:** each night's pick is ⭐ **Starred**. Backups and private alternatives are in **🛏️ Beds – LatAm backups**, with their location score.
- **Sights:** in **Want to go**.
- **Food:** in **Restaurants**. **Drinking places:** in **Craft beer 🍺**.
- **Hikes, walks and bike routes:** in **🥾 Hikes – LatAm**, **🚶 Walks – LatAm** and **🚲 Bike – LatAm**.
- **Not on Google Maps, so not saved:**
  - Beds: Hostel Residencial Botânico (now the Curitiba backup), and the private alternatives Lobolira, Blue Door Brasil and Studio da Lu.
  - Places: the Cabo Polonio sea-lion colony and Los Gigantes' Cueva de la Salamanca.

## Book these first (they sell out or need you)
Every guide also has a **Book (one click)** table at the top, with dates and 1 adult pre-filled.

| # | What | Why now | One click |
|---|---|---|---|
| 0 | 🛂 **Brazil e-visa** (US$80.90) | Required for US citizens; takes up to 10 business days, and you land Day 1, so **apply today** | [Official e-visa portal (VFS)](https://brazil.vfsevisa.com/) |
| 1 | ✈ Alaska business award SEA → Rio, Day 0 (60k + $26) | 3 seats on 24 Nov; every date depends on it. Backup Day 2 | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=SEA&D=GIG&OD=2026-12-07&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) · [Day 2](https://www.alaskaair.com/search/results?A=1&O=SEA&D=GIG&OD=2026-12-09&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 2 | 🚌 Nordeste night bus Foz → Florianópolis, Day 14 16:30 (R$276.99), Nordeste Florianópolis → Porto Alegre, Day 17 08:00 (R$178.99) + Planalto Porto Alegre → Chuí, Day 19 23:30 (R$267.95) | Christmas-week buses; all on sale (27 Nov) | [ClickBus: Foz → Florianópolis](https://www.clickbus.com.br/onibus/foz-do-iguacu-pr/florianopolis-sc?departureDate=2026-12-21) · Planalto: see the [Porto Alegre guide](guides/porto-alegre.md) |
| 3 | Serra Verde Express Curitiba → Morretes, Day 11 08:30 (R$70) + Graciosa bus back 16:10 | 67 train seats and 10 bus seats left | [Train](https://www.serraverdeexpress.com.br/) · [Bus back (ClickBus)](https://www.clickbus.com.br/onibus/morretes-pr/curitiba-pr?departureDate=2026-12-18) |
| 4 | Christmas beds: Florianópolis, Mama Africa Day 15 → 17 ($27), and Porto Alegre, Espaço Semente private single Day 17 → 19 ($30) | Christmas week | [Mama Africa (Booking)](https://www.booking.com/hotel/br/mama-africa-hostel.html?checkin=2026-12-22&checkout=2026-12-24&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Espaço Semente, Porto Alegre (Booking)](https://www.booking.com/hotel/br/espaco-semente-poa.html?checkin=2026-12-24&checkout=2026-12-26&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 5 | Cabo Polonio, Hostel Albatros, Day 21 → 23 ($70) | Peak week; Viejo Lobo is already full on the 29th | [Booking](https://www.booking.com/hotel/uy/el-albatros.html?checkin=2026-12-28&checkout=2026-12-30&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Agoda](https://www.agoda.com/partners/partnersearch.aspx?hid=1224576&checkin=2026-12-28&checkout=2026-12-30&NumberofAdults=1&Rooms=1) |
| 6 | Montevideo, MedioMundo, New Year, Day 23 → 25 ($50); Punta del Diablo, Pueblo Arriba 8-bed dorm, Day 20 → 21 ($30) | New Year's Eve; peak week on the coast | NYE: [Booking](https://www.booking.com/hotel/uy/mediomundo-hostel.html?checkin=2026-12-30&checkout=2027-01-01&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Hostelworld](https://www.hostelworld.com/hostels/p/268049/mediomundo-hostel/?from=2026-12-30&to=2027-01-01&guests=1) · [Agoda](https://www.agoda.com/partners/partnersearch.aspx?hid=1271943&checkin=2026-12-30&checkout=2027-01-01&NumberofAdults=1&Rooms=1) · Pueblo Arriba: [Booking](https://www.booking.com/hotel/uy/pueblo-arriba-hostel-punta-del-diablo1.html?checkin=2026-12-27&checkout=2026-12-28&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 7 | Boquete, ONDA (Socialtel), Day 64 → 67 ($116) | Panama Carnaval 6–9 Feb, during the stay ($99.76 on Agoda, ✅ 27 Nov) | [Booking (search)](https://www.booking.com/searchresults.html?ss=Socialtel+Boquete+Boquete&checkin=2027-02-09&checkout=2027-02-12&group_adults=1&no_rooms=1&selected_currency=USD) · [Agoda](https://www.agoda.com/partners/partnersearch.aspx?hid=35353686&checkin=2027-02-09&checkout=2027-02-12&NumberofAdults=1&Rooms=1) · [✈ Air Panama to David](https://www.airpanama.com/) |
| 8 | Chirripó admission (Day 69) + Base Crestones bunk | ⚠️ SINAC showed **0 places** for every February night (27 Nov): watch for cancellations. **Needs you:** reCAPTCHA + SICORE account | [SINAC portal](https://serviciosenlinea.sinac.go.cr/) · [Base Crestones (Consorcio)](https://chirripo.org/info-util/) · **Hedge:** book [Spanish by the Sea, Bocas](https://www.booking.com/hotel/pa/spanish-by-the-sea-bocas.html?checkin=2027-02-12&checkout=2027-02-15&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) for Day 67 → 70 ($53.46, free cancellation); no permit by Day 54 → switch ([Bocas guide](guides/bocas-del-toro.md)) |
| 9 | Entry paperwork | **Yellow-fever certificate**, needed by Bolivia, Panama and Costa Rica; get the shot ≥ 10 days before Day 45 (Bolivia). Panama and Costa Rica also want an onward ticket (Panama also ~$500 proof of funds). Nicaragua's free advance registration by Day 73 | [Tica Bus (onward ticket)](https://www.ticabus.com/en/) · [Nicaragua registration](https://solicitudes.migob.gob.ni/) · [CDC: Panama entry](https://wwwnc.cdc.gov/travel/destinations/traveler/none/panama) · [CDC: Costa Rica entry](https://wwwnc.cdc.gov/travel/destinations/traveler/none/costa-rica) |
| 10 | Los Gigantes refugio, Day 28 → 30 | No published price, so message Club Andino Córdoba; bring a sleeping bag | see the [Córdoba guide](guides/cordoba.md) |
| 11 | 4M Express Puno → Chivay, Day 57 06:15 ($54) | Confirm by WhatsApp; bookings close 3 days before | [4M Express](https://www.4m-express.com/) |
| 12 | Andesmar Purmamarca → San Pedro, Day 41 03:40 | One departure a day; captcha-protected shop (also on [Plataforma10](https://www.plataforma10.com.ar/)) | [Andesmar shop](https://shop.andesmar.com/) |
| 13 | ✈ Flight home MGA → Seattle, Day 94 (25k + $94) | Book once the route is settled (9 seats on the AS38 routing, checked 27 Nov) | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=MGA&D=SEA&OD=2027-03-11&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 14 | Puno, Kantaya Hostel, Day 56 → 57 ($10.50) | The Candelaria festival is filling Puno: Booking shows 0 hostels, and both backups are sold out (27 Nov) | see the [Puno guide](guides/puno.md) |
| 15 | Cerro Champaquí refuge, Day 31 → 32 (Valle del Tabaquillo) + Hostel La Resolana, Day 32 → 33 ($22) | Refuges book by WhatsApp only; January is peak season | see the [Córdoba guide](guides/cordoba.md) |
| 16 | San Blas: Panama San Blas Tours, Perro Chico private room, Day 62 → 63 ($192.85) | Carnaval Sunday: open at normal prices on 27 Nov, but Perro Chico has only a few rooms. Free cancellation until 7 days before | [Bókun calendar](https://widgets.bokun.io/online-sales/cbade9ea-8cde-4244-a4aa-befdd27fc406/experience-calendar/245757) (pick Day 62 in the calendar) · see the [San Blas guide](guides/san-blas.md) |

## Alternatives (decide on the road)
The dropped Paraguay plan (Plan A), the three Arequipa → Panama options, optional add-ons for the 4 spare days left before 15 Mar, and the things to recheck before each stop are in **[alternatives.md](alternatives.md)**.

## Holiday backups (checked 25 Nov)
Every stay or leg that falls on a holiday has a backup: either shifted dates or a nearby town that isn't booked out. Each backup was checked live on Booking for the exact dates and 1 adult, and it's a one-click row in the guide's **Book** table (🎄 Christmas, 🎆 New Year, 🎭 Carnaval). "How tight" compares Booking's availability on our dates with the same nights a week later.

| Holiday | Stop or leg | How tight (25 Nov) | Backup: shift the dates | Backup: nearby town or other route |
|---|---|---|---|---|
| 🎄 Christmas, 24–25 Dec | [Porto Alegre](guides/porto-alegre.md), Day 17 → 19 | Booking still had 71 places rated 8+ (27 Nov); no public event on Christmas Eve | — | [Florianópolis](guides/florianopolis.md) for Christmas instead (Mama Africa, or Pequi with quiet hours) |
| 🎄 Day 19 bus | Planalto Porto Alegre → Chuí, Day 19 23:30 | Runs on Day 19 (✅ 27 Nov), R$267.95 | — | Florianópolis → Montevideo by EGA/TTL (Saturdays only, 14:30/15:00) |
| 🎆 New Year week | [Punta del Diablo](guides/punta-del-diablo.md), Day 20 → 21 | Pueblo Arriba 8-bed **$30** (2 room types left, ✅ 2 Dec) | — | Mar de Fondo 4-bed $26 (⚠️ one bed-bug report, Feb 2026), or stay in Chuy (Pura Vida $85) |
| 🎆 New Year week | [Cabo Polonio](guides/cabo-polonio.md), Day 21 → 23 | ⚠️ Albatros has **one room type left** (6-bed, $70, ✅ 2 Dec) | — | **Barra de Valizas**, the next village (same Rutas del Sol line): **Lo de Milton**, dorm, location 9.4, **$66**, 2 min from the bus stop (✅ 2 Dec) |
| 🎆 New Year's Eve | [Montevideo](guides/montevideo.md), Day 23 → 25 | MedioMundo still on sale: 6-bed **$50**, 4-bed $58 (3 room types left, ✅ 2 Dec) | — | Circus Hotel (dorm, location 9.2, no bed curtains), $32. Or New Year in **Colonia**: Casarão Sacramento, dorm, location 9.8, $40 |
| 🎆 Day 25 transport | [Colonia → Buenos Aires → Córdoba](guides/colonia.md) | Colonia Express is on sale; 30 night buses Buenos Aires → Córdoba on Day 25 (El Práctico 22:20: 24 seats) | Colonia Express on Day 26 (10:00–23:30), and 38 night buses on Day 26 | Buquebus (Colonia 17:01) or the Colonia Express bus + ferry ticket from Montevideo. No city buses on New Year's Day: 🚕 taxi/Uber ≈ 10 min from MedioMundo to Tres Cruces for the 09:30 COT |
| January peak season | [Purmamarca](guides/quebrada-de-humahuaca.md), Day 40 → 41 | MiskyPacha double with bathroom **$31** (✅ 2 Dec; the pick since 2 Dec) | — | **Jujuy city**, where the same 03:40 Andesmar bus starts at 02:45: El Balcón de la Tata, dorm, location 9.9, $21 |
| Bolivia 22 Jan holiday · Alasitas fair in La Paz from 24 Jan | the [jeep tour](guides/uyuni-jeep-tour.md) (Day 45 → 47); [La Paz](guides/la-paz.md), Day 52 → 55 | No squeeze seen; La Paz pick Raven $35 (✅ 2 Dec) | — | — |
| Candelaria, Puno (main days ≈ 2–9 Feb) | [Puno](guides/puno.md), **Day 56 → 57** (inside the festival) | ⚠️ Booking has **no hostel beds**; the pick Kantaya ($10.50) is still on sale on Hostelworld (✅ 2 Dec), so **book it now** | — | Iguana Hostel $10.35 or Koala Hostel $10.26 (Hostelworld) |
| 🎭 Panama Carnaval, Sat 6 – Tue 9 Feb | [Panama City](guides/panama-city.md) Day 61 → 64, the [San Blas](guides/san-blas.md) tour Day 62 → 63, and the Air Panama flight to [Boquete](guides/boquete.md) on Carnaval Tuesday (Day 64) | Prices flat in Panama City and Boquete (✅ 27 Nov); San Blas is a Carnaval getaway, so book the tour early | — | **David**, an hour below Boquete: Penny House, dorm, location 9.4 ($41 for the old dates) |

## Biggest risks
- **Bolivian road blockades.** A diesel price rise on 24 Nov set off a blockade on the Oruro–Potosí–Sucre road and an indefinite strike by the Sucre-region drivers' union. Re-check the week before Day 45. The Potosí night is the buffer if the jeep tour runs late.
- **Iruya road (Days 39–40):** the gravel road can close for hours or days after January rain. If it's shut, stay in Tilcara or Humahuaca and do Hornocal; check with the Humahuaca terminal the day before.
- **Day 25 in Montevideo:** no city buses run, and COT hasn't published its Day 25 service. The fallback is Colonia Express's through bus+ferry, 12:45 → 17:30, $53 (no Colonia stopover). The alternative is to cross on Day 26 and use a spare day.
- **Volcán Barú** summit road closed by a landslide on 7 Jul 2026, with no reopening notice found. **Telica** (León) is closed "until further notice".
- January bus timetables in Argentina weren't on sale yet. Re-check 2–3 weeks out.

## Getting to the beds (Google Maps, 24 Nov; terminals corrected 26 Nov)

> **Updated 2 Dec** for the re-checked picks (Google Maps routes recomputed by the map agents; every guide's map and walk times now match its pick).
Every guide's booking table now has a **Getting there** column: the property found on Google Maps and routed from where you arrive (bus terminal, pier, airport) at midday on the check-in date, with a one-click Maps route. **Picks that aren't a simple walk:**

| Stop | Bed | How |
|---|---|---|
| [Rio de Janeiro](guides/rio-de-janeiro.md) | Dorm pick: Discovery Hostel (Glória) | BRT + metro L2 from GIG ≈ 1 h 30, then 🚶 2 min (130 m) from Glória metro; Escadaria Selarón 11 min on foot |
| [Paraty](guides/paraty.md) | Dorm pick: Girassol Hostel by Katita | 🚶 4 min (260 m) from the rodoviária; historic centre 10 min on foot |
| [São Paulo](guides/sao-paulo.md) | Dorm pick: Lamparina Hostel | 🚌 42 min from Tietê bus terminal (Metrô L1 → L2 to Sumaré, then 🚶 6 min); centre 8 min on foot |
| [Curitiba](guides/curitiba.md) | Dorm pick: Hostel Matilda | 🚌 20 min from the Rodoferroviária (walk 10 min → bus 304 → walk 4 min; 🚶 34 min, 2.3 km); Largo da Ordem 5 min on foot; back for the 08:30 train 🚌 22 min |
| [Foz do Iguaçu](guides/foz-do-iguacu.md) | Dorm pick: El Shaddai Hostel e Pousada | 🚌 city bus 45 Rodoviária Internacional → TTU, then 🚶 10 min (650 m) (🚕 ≈ 11 min, 3.8 km); falls buses leave from the TTU |
| [Florianópolis](guides/florianopolis.md) | Dorm pick: Mama Africa Hostel | 🚌 ≈ 1 h 4 min from Rita Maria (walk 12 min → bus 320 → walk 14 min, ≈ 1 km; taxi ≈ 27 min); Lagoa centrinho by the lagoon |
| [Porto Alegre](guides/porto-alegre.md) | Private pick: Espaço Semente Poa Lírio (the cheaper dorm is out by the airport road) | 🚌 25 min from the Rodoviária (bus 491; 🚶 34 min, 2.4 km; 🚕 10 min); Redenção park 🚶 19 min |
| [Punta del Diablo](guides/punta-del-diablo.md) | Dorm pick: Pueblo Arriba Hostel | 🚕 ≈ 5 min (2.2 km) from the bus terminal, or a summer shuttle van to the centre (24 min on foot: too far with the pack); Playa del Rivero 10 min on foot |
| [Cabo Polonio](guides/cabo-polonio.md) | Dorm pick: Hostel Albatros | 🚚 4x4 truck from the park gate with the bag (7 km of sand, ≈ 20 min), then 🚶 5 min (350 m) from the truck stop; centre 11 min on foot |
| [Montevideo](guides/montevideo.md) | Dorm pick: MedioMundo Hostel | 🚌 13 min by bus 407 from Tres Cruces (walk 30 min); Day 25 (New Year's Day, no buses): 🚕 taxi/Uber ≈ 10 min back to Tres Cruces; ℹ️ outside the centre (46 min on foot, buses run) |
| [Córdoba](guides/cordoba.md) | Dorm pick: Aldea Hostel Córdoba | 🚌 14 min (bus 29) from the bus terminal (walk 32 min, too far with the pack); centre 16 min on foot |
| [Cafayate](guides/cafayate.md) | Pick (private, same price as a dorm bed): Hostel Alelí | 🚕 ≈ 4 min from the Aconquija bus stop, or the host's lift (19 min, 1.3 km on foot); plaza 1 block away |
| [Salta](guides/salta.md) | Dorm pick: Casa Puka | 🚕 ≈ 8 min (2.1 km) or 🚌 bus 2E, 17 min from the bus terminal (28 min, 2.0 km on foot); Plaza 9 de Julio 10 min on foot |
| [Tilcara](guides/quebrada-de-humahuaca.md) | Pick (private, no dorm passes on reviews): Hospedaje Familiar Tilcara | 🚶 4 min (270 m, flat) from the bus terminal; plaza ≈ 5 min |
| [Iruya](guides/quebrada-de-humahuaca.md) | Pick (private): Hospedaje Ale | 🚶 7 min (450 m) up steep cobbled lanes from the Iruya bus terminal: go with a daypack, big bag in the Humahuaca terminal's left-luggage (Day 39 → 40) |
| [Purmamarca](guides/quebrada-de-humahuaca.md) | Pick (private): MiskyPacha | 🚶 3 min (240 m) from the bus terminal; 🚶 11 min (700 m) to the 03:40 Andesmar stop on RN52 (or a remís via the host) |
| [Sucre](guides/sucre.md) | Dorm pick: Villa Oropeza Hostel | 🚕 ≈ 12 min from the bus terminal (walk 31 min, 2.2 km); centre 5 min on foot |
| [Potosí](guides/potosi.md) | Pick (private): Los Faroles Hostal | 🚕 ≈ 19 min from the new bus terminal (walk 1 hr 9 min, 4.2 km), or a minibus to the centre + 🚶 6 min; local minibuses run (no Google bus data) |
| [La Paz](guides/la-paz.md) | Dorm pick: Raven La Paz | 🚐 minibus 212 from El Alto airport to Plaza Isabel la Católica (≈ Bs 4), then 🚶 4 min (250 m); or 🚕 ≈ 35 min (bus terminal 🚕 ≈ 18 min); Plaza San Francisco 38 min on foot |
| [Isla del Sol](guides/copacabana-isla-del-sol.md) | Isla del Sol, Day 55 → 56: Inti Wasi Lodge | ⛴️ boat to Yumani pier, then 🥾 13 min (600 m) up the stairway with a daypack (the big bag stays in Copacabana) |
| [Puno](guides/puno.md) | Dorm pick: Kantaya Hostel | 🚕 ≈ 10 min from the bus terminal (walk 28 min, 1.9 km); centre 6 min on foot |
| [Colca](guides/colca-canyon.md) | Sangalle oasis, Day 58 → 59: Paraíso Las Palmeras | 🚌 bus Cruz del Cóndor → Cabanaconde, big bag left on the plaza (ask at Cabanaconde Backpackers), then 🥾 trail down with a daypack (1 h 34 min, 5.1 km on Google; ≈ 2–3 h down, 3–4 h back up at dawn) |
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
| [Cabo Polonio](guides/cabo-polonio.md) | **Hostel Albatros 9.4**, $70 | Green House 8.7, $50 | +$20 | 9.1 overall, 1% below 7, kitchen, no noise complaints |
| [Tilcara](guides/quebrada-de-humahuaca.md) | **Tilcara Mística 9.5**, $23 | Casa Colores 8.8, $11 | +$12 | 160 m from the plaza; one Nov 2026 review says patio noise carries into the dorms |
| [San Pedro](guides/san-pedro-de-atacama.md) | **Hostal Lackuntur 9.4**, 4-bed dorm, $74 for 4 nights ($55 for 3 since 26 Nov; Booking 9.3, 1,228 reviews, 1% below 7) | Casa Voyage 8.8, $65 | +$9 | Found in the 25 Nov sweep. It's cheaper than the proposed Backpackers San Pedro ($84.80), which stays as the backup. Shared kitchen, "far from a party"; no bunk curtains |
| [San Juan del Sur](guides/san-juan-del-sur.md) | ~~Nalu Nalu 9.6, $18~~ sold out Day 80 → 82 (27 Nov) | SaltWater 8.7, **$25 (the pick again)** | — | Kitchen and breakfast; the 6-bed dorm is hot (no AC), so consider the 4-bed at $24 |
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
**Expected spend ≈ $7.1–7.7k** (≈ $76–82/day all-in). **Carry ≈ $8.7k**, which includes a ≈ $1k private-room buffer. *(27 Nov: +6 hub nights, the San Blas tour ($193 + $25 fees) and its extra night, home Day 94. 2 Dec: every bed re-checked (location ≥ 9.0, curtains, reviews, then the cheapest passing bed), +$199; later that day re-ranked with curtains only as a tie-breaker and reachability with the bag as a must, −$166. 3 Dec: Hostelworld atmosphere check swapped Salta to Casa Puka and Arequipa to Lonko, −$5.)*
- **Living ≈ $4.01k** (≈ $43/day). Beds at the picks come to ≈ $1.56k for Day 1 → 94.
- **Transport ≈ $1.33–1.68k.**
- **Uyuni tour ≈ $0.3k.**
- **Fees and admin ≈ $0.72–0.86k** (incl. Cerro Toco and the Somoto tour).

Points: 60k + 25k Alaska. Details: [budget-forecast.md](budget-forecast.md).

## Guides
**Region notes** (transport spine, region-wide warnings, totals, open issues):
- [Brazil](guides/brazil.md)
- [Paraguay + Uruguay](guides/paraguay-uruguay.md)
- [Argentina](guides/argentina.md)
- [Chile + Bolivia](guides/chile-bolivia.md)
- [Southern Peru + Panama](guides/peru-panama.md)
- [Costa Rica + Nicaragua](guides/costa-rica-nicaragua.md)

**Stops, in order:**
- **Brazil:** [Rio de Janeiro](guides/rio-de-janeiro.md) → [Ilha Grande](guides/ilha-grande.md) → [Paraty](guides/paraty.md) → [São Paulo](guides/sao-paulo.md) → [Curitiba + Serra Verde](guides/curitiba.md) → [Foz do Iguaçu](guides/foz-do-iguacu.md)
- **Brazil's south coast (since 27 Nov):** [Florianópolis](guides/florianopolis.md) → [Porto Alegre](guides/porto-alegre.md)
- **Uruguay:** [Punta del Diablo](guides/punta-del-diablo.md) → [Cabo Polonio](guides/cabo-polonio.md) → [Montevideo](guides/montevideo.md) → [Colonia stopover](guides/colonia.md)
- *Plan A, dropped 27 Nov:* [Asunción](guides/asuncion.md) → [Encarnación](guides/encarnacion.md) (Paraguay)
- **Argentina:** [Córdoba + Los Gigantes](guides/cordoba.md) → [Cafayate](guides/cafayate.md) → [Salta](guides/salta.md) → [Quebrada de Humahuaca](guides/quebrada-de-humahuaca.md)
- **Chile and Bolivia:** [San Pedro de Atacama](guides/san-pedro-de-atacama.md) → [Jeep tour to Uyuni](guides/uyuni-jeep-tour.md) → [Potosí](guides/potosi.md) → [Sucre](guides/sucre.md) → [La Paz](guides/la-paz.md) → [Copacabana + Isla del Sol](guides/copacabana-isla-del-sol.md)
- **Peru:** [Puno](guides/puno.md) → [Colca Canyon](guides/colca-canyon.md) → [Arequipa](guides/arequipa.md)
- **Panama:** [Panama City](guides/panama-city.md) → [San Blas](guides/san-blas.md) → [Boquete](guides/boquete.md)
- **Costa Rica:** [San Gerardo de Rivas (Chirripó)](guides/san-gerardo-de-rivas.md) → [Uvita](guides/uvita.md) → [Monteverde](guides/monteverde.md) → [La Fortuna](guides/la-fortuna.md) → [Rincón de la Vieja](guides/rincon-de-la-vieja.md)
- **Nicaragua:** [San Juan del Sur](guides/san-juan-del-sur.md) → [Ometepe](guides/ometepe.md) → [Granada](guides/granada.md) → [León](guides/leon.md) → [Estelí](guides/esteli.md) → [Flight home](guides/flight-home.md)

**Optional extras** (all options and add-ons: [alternatives.md](alternatives.md)): [Teresópolis / Serra dos Órgãos](guides/teresopolis.md) (+2 days before Rio) · [Huacachina + Paracas](guides/huacachina-paracas.md) (+3 days, Arequipa → Lima overland; option C). [Somoto Canyon](guides/somoto.md) is now in the plan (a day trip from Estelí).
