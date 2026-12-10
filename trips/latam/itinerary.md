# Latin America itinerary (Day 1 → 57)

<sub>Prices last checked: 10 Dec 2026. Re-check before booking.</sub>

**Status:** route decided on 10 Dec 2026 for a **mid-January start** ([start-mid-january.md](start-mid-january.md)). It keeps [route M](route-v7-options.md#the-mainstream-route-m-hubs-only-checked-live)'s hubs, the ones guidebooks, blogs and the hostel market agree on, but runs them the other way, in a new order:
- **Central America first**, in its dry season.
- **Guatemala is dropped**: it would be a third visit.
- Then **the Andes north to south**, and home from Santiago.

It's 56 nights. **Nothing is booked yet**: the old Seattle → Santiago award was cancelled.

**How to read it:**
- **Trip days, never dates.** Day 1 is the day the Alaska award lands in Managua at 13:03; it leaves Seattle the evening before. That date is `start` in [schedule.json](schedule.json).
  - Every table, guide and map counts trip days ("Day 33 → 37" = arrive → leave), so the plan can be shared and shifted without rewriting it.
  - Real dates live only in schedule.json, inside the booking links, and for fixed-calendar events such as Panama's Carnaval.
- **Weather:**
  - **Central America (Days 1–23)** is dry: no rain in Nicaragua, and rain on 13–29 % of days in Costa Rica's highlands and Boquete. **La Fortuna is the wet one.**
  - **The Andes (Days 23–45)** are in their wet season, with rain on about half the days, mostly afternoon storms. Colca and Titicaca are the wettest, at 47–71 %.
  - **The Uyuni tour and Chile (Days 43–57)** are dry.
  - Day-by-day numbers are in [start-mid-january.md](start-mid-january.md).
- **To move things:** change `start` (the whole trip) or a stay's `nights` in schedule.json and run `python tools/latam/reschedule.py --apply`.
  - It renumbers the later trip days, moves every booking-link date and redraws both maps. Then re-check the weekday-only services it lists.
  - ⚠️ It mis-maps a guide with two separate stays (Santiago, Arequipa), and it can't reverse a route's direction: check those by hand after a run.
- **How prices were read:** beds, buses and flights were read live for 1 adult, in **USD**, on 10 Dec 2026 for these exact nights, unless marked otherwise.
- **Marks:** ✅ = read on the operator's or property's own site. ≈ = an estimate, or from an aggregator or AI summary. 🟡 = not confirmed with the operator.
- **Other pages:** why this route: [start-mid-january.md](start-mid-january.md) and [route-v7-options.md](route-v7-options.md). Fallbacks, extras and dropped stops: [alternatives.md](alternatives.md). Money: [budget-forecast.md](budget-forecast.md).

Map: [interactive route map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-options/trips/latam/latam-route-draft.svg) (click a stop for its guide) · [alternatives map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-options/trips/latam/latam-alternatives-map.svg).

[![Route map: ✈ Managua → León → Granada → Ometepe → Monteverde → La Fortuna → San José → Boquete → El Valle → Panama City → ✈ Arequipa and Colca → Puno → Lake Titicaca → La Paz → ✈ Sucre → Potosí → Uyuni and the jeep tour → San Pedro de Atacama → ✈ Santiago → Valparaíso → Santiago → ✈ home](latam-route-draft.svg)](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-options/trips/latam/latam-route-draft.svg)

<sub>🖱️ Click the map to open the interactive version, where each stop opens its guide.</sub>

## At a glance

| Days | Stop (nights) | Bed pick: **total for the stay** (per night), channel | Backup / private alt (stay total, per night) | Getting there | Guide |
|---|---|---|---|---|---|
| Day 0 → 1 | ✈ Seattle → Miami → Managua | — | — | **Alaska award, 25,000 + $30.60** (not booked): AS428 21:18 → Orlando, AA2125 → Miami, **AA327 → Managua 13:03 on Day 1**; or AS744 18:30 via Phoenix. 2–3 seats when checked | [→](guides/leon.md) |
| Day 1 → 3 | **León** (2): Cerro Negro volcano boarding | Casa Lula, mixed dorm (location 9.7), **$22 for 2 nights ($11/night)**, Booking ✅ | Poco a Poco Junior (curtains), $23 ($11.50/night) · private: Hostal el Sol, double, $29 ($14.50/night) | From MGA: city buses 169 (or 266) + 111 to Managua's microbus terminal, then the León interlocal, ≈ 4 h door to door, ≈ $2.30 🟡. Bigfoot's private car, $80, is the fallback. **Cerro Negro on Day 2**, $39.90 + $10 | [→](guides/leon.md) |
| Day 3 → 6 | **Granada** (3): Mombacho, Masaya at night, Laguna de Apoyo | De Boca en Boca, curtained dorm with breakfast (location 9.8), **$42 for 3 nights ($14/night)**, Booking ✅ | Casa Gallo Pinto, $34 ($11.30/night) · on the lake: Paradiso, $13–15 a night | **Bigfoot shuttle León 09:00 → Granada ≈ 12:30**, $19.90 ✅ (15 seats free) | [→](guides/granada.md) |
| Day 6 → 9 | **Ometepe** (3): the Concepción climb, San Ramón falls | Hospedaje Soma, 5-bed mixed dorm, pool (location 9.2), **$34.50 for 3 nights with VAT ($11.50/night)**, Booking ✅ | Hospedaje Central: dorm $30 ($10/night), or a single with A/C $45 ($15/night) · Guest House Nena, double, $45 ($15/night) | Sunday: the 08:05 bus to Rivas, then the 12:00 San Jorge ferry (≈ $5.70 🟡), or Bigfoot 12:30 → San Jorge, $19.90 ✅, and the 14:30 ferry | [→](guides/ometepe.md) |
| Day 9 → 12 | **Monteverde** (3): cloud forest | OutBox Inn, curtained 8-bed dorm (location 9.7), **$62 for 3 nights ($20.70/night)**, Booking ✅ | Monteverde Backpackers, ≈ $41 ($13.70/night), Hostelworld · private: Mi Casa Su Casa, twin, $203 ($68/night) | ⚠️ **Border day, ≈ 11 h:** the 06:00 ferry, buses to Peñas Blancas, Deldú 10:00/11:15 → La Irma, then Transmonteverde to Santa Elena ≈ 16:30–17:00 (≈ $25 in all 🟡). Nicaragua exit ≈ $3–4, cash | [→](guides/monteverde.md) |
| Day 12 → 15 | **La Fortuna** (3): Arenal; ⚠️ the wettest stop in Central America | Alpha Arenal, curtained 8-bed dorm (location 9.4), **$27 for 3 nights ($9/night)**, Booking ✅ | Argdivan (curtains; livelier), ≈ $54 ($18/night), Hostelworld | **MonteTours jeep-boat-jeep 08:00 → ≈ 12:00**, $39 ✅ (it runs with 4; with fewer you pay the gap) | [→](guides/la-fortuna.md) |
| Day 15 → 16 | **San José** (1) | Chillout Hostel Barrio Escalante, 8-bed mixed dorm (location 9.2), **$13 for 1 night** (≈ $14.70 with VAT), Booking ✅ | Posada Trianon, private single, $33.90 · Casa Mayela, double, $45 | **Direct bus La Fortuna 12:45 → Terminal Atlántico Norte ≈ 16:15**, ₡4,190 ≈ $9.40 🟡. Buy tomorrow's Tracopa ticket at its window before 17:30 | [→](guides/la-fortuna.md) |
| Day 16 → 20 | **Boquete** (4): Volcán Barú sunrise, the Lost Waterfalls; 🎭 Carnaval starts on Day 19 | ONDA Boquete ("Socialtel" on Booking), curtained dorm (location 9.7), **$141 for 4 nights ($35/night)**, Agoda ✅ ($162 + tax Booking) | La Casa de Doña Cata, $56 + tax ($15.40/night with tax; no curtains, bar noise) · private: Buena Vista, quad, $219 + tax ($60/night) | **Tracopa direct San José 07:30 → David ≈ 15:30–17:30**, $21 + $7 Costa Rica exit tax, cash, at the window only ✅; then the Boquete bus, ≈ $2 | [→](guides/boquete.md) |
| Day 20 → 22 | 🎭 **El Valle de Antón** (2): crater-rim hikes and cloud forest over Carnaval | Bodhi El Valle, curtained dorm with breakfast (location 9.7), **$40.70 for 2 nights with tax ($20.35/night)**, Booking ✅ | Mejor-Club, $34 ($17/night), Hostelworld · private: Bodhi's double, ≈ $139 ($70/night) | Carnaval Sunday: ≈ 06:30 bus to David, a Panama City coach to the Las Uvas junction, the El Valle minibus; ≈ 7–8 h, ≈ $20–25 🟡 | [→](guides/el-valle-de-anton.md) |
| Day 22 → 23 | 🎭 **Panama City** (1): Carnaval Tuesday | El Machico, curtained dorm with breakfast (location 9.2), **$20.90 for 1 night with tax**, Booking ✅ | Bodhi Panama City, $19.80 (location 9.0 ⚠️) · private: Greg's Place in Albrook, $61 + tax | **El Valle minibus ≈ 07:00 → Albrook ≈ 09:00**, ≈ $5, ahead of the Carnaval return traffic; Metro Line 1 + 🚶 16 min | [→](guides/panama-city.md) |
| Day 23 | ✈ | — | — | Metro from 05:00 to Tocumen ($0.85). **Copa CM761 08:43 → Lima 12:25 ($261) + LATAM LA2330 16:05 → Arequipa 17:35 ($82.22 Basic, $122.34 with a cabin bag)** ✅: two tickets, 3 h 40 to change in Lima | [→](guides/arequipa.md) |
| Day 23 → 30 | **Arequipa** (5) with the **Colca trek** (2 nights, Day 25 → 27) | Lonko, 6-bed dorm, rooftop with volcano views (location 9.5), **$73 for all 7 nights ($10.40/night)**, Booking ✅; it keeps your bed and bag during the trek | Econunay (curtains), $55 ($7.90/night; location 9.1 ⚠️) · private: Los Andes B&B, single, $165 ($23.60/night) | From the airport: 🚶 ≈ 10 min to the avenue, then a combi (taxi only after dark). **Colca:** the 3-day trek from Day 25, 03:00 pickup, ≈ $125 ✅. **Days 24 and 28–29 are spare:** acclimatisation, rain slack for Colca, or option C | [→](guides/arequipa.md) · [Colca](guides/colca-canyon.md) |
| Day 30 → 31 | **Puno** (1) | Hostal Milagros Inn, single with bathroom (location 9.6), **$14 for 1 night**, Booking ✅ | Casa de Primo, double, $20 · Urpi Wasi, dorm, $9 | **Transzela Arequipa 09:30 → Puno 15:30**, $21 ✅ (Cruz del Sur 14:00 as the backup) | [→](guides/puno.md) |
| Day 31 → 32 | **Copacabana** (1) | Mia Posada, double with bathroom, **$22 for 1 night**, Hostelworld ✅ | Hostal Florencia, single, shared bathroom, $5.90 · private: Las Olas, lake-view suite, $92 | **Trans Titicaca Puno 06:30 → Copacabana ≈ 11:30**, $13 ✅ (Transzela $15), via the Kasani border | [→](guides/copacabana-isla-del-sol.md) |
| Day 32 → 33 | **Isla del Sol** (1) | Wara Uta Lodge, Yumani, twin, shared bathroom (location 9.3), **$25 for 1 night**, Booking ✅ | Las Cabañas de Don Pancho, single, $19 · Inti Wayra, twin, $26 | Boat 08:30 to the island (to the north end only if the communities allow it, else Yumani) 🟡 | [→](guides/copacabana-isla-del-sol.md) |
| Day 33 → 37 | **La Paz** (4): El Alto's Sunday market, 🚵 the Death Road (Day 35), a mountain day (Day 36) | Raven La Paz, Sopocachi, curtained 8-bed dorm (location 9.4), **$46 for 4 nights ($11.50/night)**, Booking ✅ | La Casa Bonita (curtains), $48 ($12/night) · private: Hotel Sagarnaga, double, $147 ($36.75/night) | Boat back 10:30; **Vicuña or Trans Titicaca 13:30 → La Paz 17:30**, $7 ✅; Mi Teleférico from the terminal to the hostel. Death Road with Barracuda, $90 ✅ | [→](guides/la-paz.md) |
| Day 37 | ✈ | — | — | **BoA 06:10 → Cochabamba → Sucre 08:30**, $60 ✅. Minibus 212 to El Alto airport from ≈ 04:20 (a booked taxi only if none comes by 04:40). Overnight bus $31–32 as the backup | [→](guides/sucre.md) |
| Day 37 → 40 | **Sucre** (3): the Maragua crater hike (Days 38–39) | Villa Oropeza, curtained 8-bed dorm (location 9.8), **$16.44 for 3 nights ($5.48/night)**, Hostelworld ✅ ($17 Booking) | Santa Teresa Alley (curtains), $17.58 ($5.86/night) · private: Los Balcones, twin, $50 ($16.70/night) | Airport minibus to the centre, Bs 8–15 🟡 | [→](guides/sucre.md) |
| Day 40 → 42 | **Potosí** (2): the Cerro Rico mine tour (Day 40, 13:30), the mint (Day 41) | Hostal Eucalyptus, private double with bathroom and breakfast (location 9.4), **$65 for 2 nights ($32.50/night)**, Booking ✅ | Los Faroles, family room, shared bathroom, $57 ($28.50/night) · Hostal Colonial, single, $110 ($55/night) | **Trans Emperador Sucre 07:00 → Potosí ≈ 11:00**, $7 ✅ (Dil Rey $8) | [→](guides/potosi.md) |
| Day 42 → 43 | **Uyuni** (1): the town night before the tour | Hostal Cáceres, double with bathroom, heated (location 9.5), **$24 for 1 night**, Booking ✅ | Hostal Sin Fronteras, $26 | **Trans ATL Potosí 09:00 → Uyuni 13:00**, $11 ✅ (19 buses a day) | [→](guides/uyuni-jeep-tour.md) |
| Day 43 → 45 | **Jeep tour Uyuni → San Pedro** (2) | Estrella del Sur, **$220 (WeTravel) or $240 (own site) for the whole 3-day tour** in shared rooms, beds and meals included, + Bs 120 for the border bus + park fees, cash ✅ | Cordillera Traveller, $210 with the border bus · Andes Salt, $230 + $20 | Leaves Uyuni 10:30 on Day 43; the salt flat (likely still flooded: the mirror), the lagoons, and on Day 45 the geysers, then the Hito Cajón border, in San Pedro ≈ 12:00–13:00 | [→](guides/uyuni-jeep-tour.md) |
| Day 45 → 48 | **San Pedro de Atacama** (3): Valle de la Luna; Cerro Toco fits now, as you arrive acclimatised | Hostal Lackuntur, 4-bed mixed dorm, kitchen, pool (location 9.4), **$55 for 3 nights ($18.30/night)**, Booking ✅ | Backpackers San Pedro, $63.18 ($21.06/night), Hostelworld · Hostal Copart, male dorm, $67 ($22.30/night) | The tour's border bus to the town; 🚶 12 min | [→](guides/san-pedro-de-atacama.md) |
| Day 48 | ✈ | — | — | Transvip van to Calama airport ≈ CLP 17,900 🟡; **JetSMART 12:01 → Santiago 14:09**, $43 ✅ (basic fare: a small personal item only; add a bag) | [→](guides/santiago.md) |
| Day 48 → 51 | **Santiago** (3) | Ventana Sur Hostal, 6-bed mixed dorm with breakfast (location 9.7), **$64.35 for 3 nights ($21.45/night)**, Hostelworld ✅ | Merced 88, $46 ($15.30/night) · Hostal Forestal, $54 ($18/night) | Centropuerto bus + Metro, ≈ 47 min, CLP 2,500; 🚶 7 min from Metro Santa Isabel. The San Cristóbal funicular doesn't run on Mondays (Day 49) | [→](guides/santiago.md) |
| Day 51 → 54 | **Valparaíso** (3) | Hostal Destino Bellavista, single room, shared bathroom and kitchen (location 9.7), **$45 for 3 nights ($15/night)**, Booking ✅ | La Casa Piola, 8-bed dorm, $26 ($8.70/night) · Casa Verde Limón, $33.78 ($11.26/night) | Pullman, Turbus or Cóndor from Terminal Alameda, 1 h 40 (fares not on sale yet 🟡); a micro and the Espíritu Santo lift to the bed | [→](guides/valparaiso.md) |
| Day 54 → 57 | **Santiago** again (3): Cerro Manquehue (Day 55), the Cajón del Maipo by day tour (Day 56) | Ventana Sur again, **$64.35 for 3 nights ($21.45/night)**, Hostelworld ✅ | Merced 88, $46 ($15.30/night) · Hostal Forestal, $52 ($17.30/night) | Bus back, 1 h 40. **El Yeso day tour, $21** ✅, or the guided Volcán San José hike, $150 ✅ | [→](guides/santiago.md) |
| Day 57 | ✈ home | — | — | **Alaska award AA940 23:15 → Dallas → AA767 → Seattle 11:23 the next day, 30,000 + $69.19** (not booked; 9 seats). The Dallas change includes US immigration in 1 h 30; AA717 gives 3 h 50 for the same price. Keep the bag at Ventana Sur on Day 57 | [→](guides/santiago.md) |

Every stop has its own guide in [`guides/`](guides/) (→ column), with a **Book** table at the top: dates and 1 adult are pre-filled in every link. Where a guide's header disagrees with this table on nights or days, this table and schedule.json win.

## On Google Maps
**Not yet re-tagged for this route.** The saved lists still follow route M and the mountain route: some old beds are ⭐ Starred, and the new picks (Milagros Inn, Wara Uta, Hostal Cáceres, Lackuntur, Destino Bellavista) aren't saved yet. The conventions stay the same:
- **Beds:** each night's pick is ⭐ **Starred**. Backups and private alternatives are in **🛏️ Beds – LatAm backups**.
- **Sights:** in **Want to go**. **Food:** in **Restaurants**. **Drinking places:** in **Craft beer 🍺**.
- **Hikes, walks and bike routes:** in **🥾 Hikes – LatAm**, **🚶 Walks – LatAm** and **🚲 Bike – LatAm**.
- **Getting around:** the airports, bus terminals, metro stations, piers and border posts the plan uses are in **🚉 Transit – LatAm**, each with a note giving the trip day and what to catch there.
- **Dropped stops:** their places stay in the lists, with notes starting "Not on the v7 route ·".

## Getting to the beds
No taxis unless nothing else runs (user rule). Most picks are a short walk from the bus; these need a city bus, a cable car or a climb (from the guides' Book tables):

| Stop | Pick | How |
|---|---|---|
| [León](guides/leon.md) | Casa Lula | From Managua airport: city buses 169 (or 266) and 111 to the microbus terminal (Casimiro Sotelo, UCA's stand since July 2026), the León interlocal (C$78, 2 h, until ≈ 20:00), then 🚌 a white city bus from León's terminal or 🚶 28 min 🟡 |
| [Ometepe](guides/ometepe.md) | Hospedaje Soma | From Moyogalpa port: 🚶 14 min |
| [San José](guides/la-fortuna.md) | Chillout Hostel | From Atlántico Norte: 🚶 38 min, or 🚌 ≈ 30 min. To the Tracopa terminal on Day 16: 🚶 38 min (leave ≈ 06:15; light from ≈ 05:45) |
| [Boquete](guides/boquete.md) | ONDA | From David: the Boquete bus to the central park, then 🚶 6 min |
| [Panama City](guides/panama-city.md) | El Machico | From Albrook: Metro Line 1 to Iglesia del Carmen, then 🚶 16 min. To Tocumen on Day 23: Line 1 → Line 2 from the 05:00 first train, ≈ 60–75 min, $0.85 |
| [Arequipa](guides/arequipa.md) | Lonko | From the airport in daylight: 🚶 ≈ 10 min out to the avenue, then a combi (≈ S/1–2; taxi only after dark). To the bus terminals on Day 30: the Transcayma "Embajada" combi, S/1–1.30, 2 blocks from the hostel |
| [Puno](guides/puno.md) | Milagros Inn | From the bus terminal: 🚶 ≈ 25–30 min (2 km, nearly flat), or a combi (≈ S/1) |
| [Isla del Sol](guides/copacabana-isla-del-sol.md) | Wara Uta | From Yumani pier: the stairway up with a daypack, ≈ 600 m (the big bag stays in Copacabana) |
| [La Paz](guides/la-paz.md) | Raven La Paz | From the bus terminal: 🚶 400 m to Estación Central, 🚡 Naranja + Blanca to Av. del Poeta (≈ 35 min, Bs 5). To El Alto airport on Day 37: minibus 212 from ≈ 04:20 |
| [Sucre](guides/sucre.md) | Villa Oropeza | From the airport minibus's last stop: 🚶 ≈ 20–25 min. To the bus terminal on Day 40: 🚌 micro A, or 🚶 31 min |
| [Potosí](guides/potosi.md) | Hostal Eucalyptus | From the new bus terminal: 🚌 a micro to the centre (≈ Bs 4, ≈ 30 min), then 🚶 5 min |
| [Valparaíso](guides/valparaiso.md) | Destino Bellavista | From the Rodoviario: 🚌 a micro along Pedro Montt (≈ 11 min), then the Espíritu Santo lift; the hostel is at its top |
| [Santiago](guides/santiago.md) | Ventana Sur | From the airport: Centropuerto bus + Metro Lines 1 and 5 to Santa Isabel (≈ 47 min, CLP 2,500), then 🚶 7 min. To the airport on Day 57: the same in reverse, ≈ 20:00 |

## Book these first (they sell out or need you)
Every guide also has a **Book (one click)** table at the top, with dates and 1 adult pre-filled.

| # | What | Why now | One click |
|---|---|---|---|
| 0 | 🛂 **Entry paperwork** | **Yellow fever:** Bolivia asks every arrival for the certificate (CDC), so get the shot ≥ 10 days before Day 31; in practice, before you leave. **Nicaragua:** the free advance registration, ≥ 7 days before Day 1; the $10 tourist card on arrival, cash. **Costa Rica (Day 9, by land):** a ticket out of Costa Rica. Tracopa only sells at its window, so buy the Tica Bus San José → Managua ticket online ($33) as the proof. **Panama (Day 16):** the Day 23 flight to Lima, and proof of funds ($500). **Bolivia:** visa-free for US passports (confirm for the passport you use) | [Nicaragua registration](https://solicitudes.migob.gob.ni/) · [Tica Bus](https://ticabus.com/) · [CDC: Bolivia](https://wwwnc.cdc.gov/travel/destinations/traveler/none/bolivia) |
| 1 | ✈ **Alaska award in**, Seattle → Miami → Managua, Day 0 → 1 (25,000 + $30.60) | **2–3 seats left at that price** when checked on 10 Dec; cash is ≈ $529. AS428 21:18 via Orlando (2 seats) or AS744 18:30 via Phoenix (3 seats); both connect to AA327 | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=SEA&D=MGA&OD=2027-01-18&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 2 | ✈ **Alaska award home**, Santiago → Seattle, AA940 23:15 on Day 57 (30,000 + $69.19) | 9 seats; a refundable main-cabin award. AA717 gives a longer Dallas connection | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=SCL&D=SEA&OD=2027-03-16&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 3 | ✈ **Panama City → Lima → Arequipa**, Day 23: Copa CM761 08:43 ($261) + LATAM LA2330 16:05 ($82.22 Basic / $122.34 Light) | Two tickets (one ticket is $1,511); 3 h 40 to change in Lima. The Copa ticket is also Panama's proof of onward travel | [Copa (Google Flights)](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjctMDItMTBqBRIDUFRZcgUSA0xJTUABSAGYAQI&curr=USD&hl=en) · [LATAM](https://www.latamairlines.com/us/en/flight-offers?origin=LIM&destination=AQP&outbound=2027-02-10T12%3A00%3A00.000Z&inbound=null&adt=1&chd=0&inf=0&trip=OW&cabin=Economy&redemption=false&sort=RECOMMENDED) |
| 4 | 🛏️ **The Carnaval beds**: ONDA Boquete, Day 16 → 20 ($141); Bodhi El Valle, Day 20 → 22 ($40.70); El Machico, Day 22 → 23 ($20.90) | Panama's Carnaval weekend: still normal prices, but only 7 places were listed in Boquete for those nights | [ONDA (Agoda)](https://www.agoda.com/partners/partnersearch.aspx?hid=35353686&checkin=2027-02-03&checkout=2027-02-07&NumberofAdults=1&Rooms=1) · [Bodhi (Booking)](https://www.booking.com/hotel/pa/bodhi-hostel-amp-lounge.html?checkin=2027-02-07&checkout=2027-02-09&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [El Machico (Booking)](https://www.booking.com/hotel/pa/el-machico-hostel.html?checkin=2027-02-09&checkout=2027-02-10&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 5 | 🚙 **MonteTours jeep-boat-jeep**, Monteverde → La Fortuna, Day 12 08:00 ($39) | It runs with 4 passengers; booking early helps it fill | [MonteTours](https://montetours.com/jeep-boat-jeep-tour-from-monteverde-to-la-fortuna/) |
| 6 | 🥾 **Colca trek**, 3 days from Day 25 (≈ $125) | Shown for that date on GetYourGuide; it's the wet season, so book a few days ahead and watch the road | [GetYourGuide](https://www.getyourguide.com/en-gb/chivay-l129313/from-arequipa-colca-canyon-trekking-3-days-t635570/?date_from=2027-02-12&date_to=2027-02-12&currency=USD) |
| 7 | ✈ **BoA La Paz → Sucre**, Day 37 06:10 ($60) | One plane a morning via Cochabamba; no nonstop that day | [Google Flights](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjctMDItMjRqBRIDTFBCcgUSA1NSRUABSAGYAQI&curr=USD&hl=en) · [BoA](https://www.boa.bo/) |
| 8 | 🚙 **Jeep tour Uyuni → San Pedro**, Estrella del Sur, leaving Day 43 ($220–240, 50 % deposit) | WeTravel's calendar doesn't reach Day 43 yet: reserve by WhatsApp 1–2 weeks ahead | [Estrella del Sur](https://estrelladelsuruyuni.com/tours/tour-clasico-3-dias-2-noches-de-uyuni-a-uyuni-o-transfer-a-san-pedro-de-atacama-chile/) |
| 9 | ✈ **JetSMART Calama → Santiago**, Day 48 12:01 ($43) | Low-cost fares rise; add a bag when booking | [Google Flights](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjctMDMtMDdqBRIDQ0pDcgUSA1NDTEABSAGYAQI&curr=USD&hl=en) · [JetSMART](https://jetsmart.com/cl/es/) |
| 10 | 🛏️ **Ventana Sur Hostal**, Santiago, Day 48 → 51 and Day 54 → 57 ($64.35 each, breakfast included) | Free cancellation until 2 days before each stay, then the 15 % deposit is lost | [Hostelworld, Day 48 → 51](https://www.hostelworld.com/hostels/p/39233/ventana-sur-hostal/?from=2027-03-07&to=2027-03-10&guests=1) · [Hostelworld, Day 54 → 57](https://www.hostelworld.com/hostels/p/39233/ventana-sur-hostal/?from=2027-03-13&to=2027-03-16&guests=1) |
| 11 | 🛏️ **The small places**: Mia Posada, Copacabana, Day 31 ($22; its last room) · Wara Uta, Isla del Sol, Day 32 ($25) · Hostal Eucalyptus, Potosí, Day 40 → 42 ($65) · Destino Bellavista, Valparaíso, Day 51 → 54 ($45) | Few rooms each, and the old picks (Inti Wasi, Licanantay) are already full | [Mia Posada](https://www.hostelworld.com/hostels/p/322936/mia-posada-hostel-coworking/?from=2027-02-18&to=2027-02-19&guests=1) · [Wara Uta](https://www.booking.com/hotel/bo/wara-uta.html?checkin=2027-02-19&checkout=2027-02-20&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Eucalyptus](https://www.booking.com/hotel/bo/eucalyptus-potosi-villa-imperial-de-potosi.html?checkin=2027-02-27&checkout=2027-03-01&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Destino Bellavista](https://www.booking.com/hotel/cl/hostal-destino-bellavista.html?checkin=2027-03-10&checkout=2027-03-13&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |

The other beds had plenty of room on 10 Dec; book them a few weeks ahead from each guide's Book table.

## Holiday backups
Every stay on a holiday has a backup bed or plan, taken from its guide.

| Holiday | Stop | How tight | Backup |
|---|---|---|---|
| 🎭 Panama's Carnaval, Sat 6 – Tue 9 Feb 2027 (Days 19–22) | [Boquete](guides/boquete.md), [El Valle](guides/el-valle-de-anton.md), [Panama City](guides/panama-city.md) | Beds were at normal prices on all three nights, but Boquete had only 7 places listed. Buses fill on the Sunday out of the cities and on Tuesday back to them: the plan travels Sunday morning (Day 20) and Tuesday early (Day 22) | Doña Cata in Boquete, $56 + tax · Mejor-Club in El Valle, $34 · Bodhi Panama City, $19.80. If the Day 20 buses are full: Penny House in David (location 9.4) and El Valle the next morning |
| Ash Wednesday (Day 23) | [Panama City](guides/panama-city.md) | The flight day. The Metro runs normal hours | — |

Puno's Candelaria fiesta is over by Day 30 (Puno had 12 places free that night against 1 on its main weekend), and Chile's February holidays end before Day 45.

## Biggest risks
- **Bolivian road blockades** (Days 31 → 45). A diesel price rise set off blockades on the Oruro–Potosí–Sucre road. A three-month price freeze from early December runs out around Days 37–42 ≈.
  - Re-check the week before Day 31, then before each bus.
  - BoA flies round a blocked road (La Paz, Sucre, Uyuni), and the 9 Chile nights at the end absorb a delay.
  - Storms can also shut the Hito Cajón border on the jeep tour for 1–3 days.
- **The wet season in the Andes** (Days 23 → 42). Rain falls on about half the days, mostly in afternoon storms: 70 % of the Colca days, 47–66 % at Titicaca. Start walks early. A slide can close the Colca road: then take the 2-day tour or a spare Arequipa day ([alternatives](alternatives.md)).
- **Altitude.** It climbs in steps:
  - Arequipa (2,300 m) for 7 nights, with the Colca canyon floor lower still;
  - then Puno (3,800 m), the lake and La Paz (3,640 m);
  - then Potosí (4,070 m);
  - then the tour, up to ≈ 4,900 m at the geysers on its last morning before San Pedro.
- **Three long travel days:**
  - **Day 9:** Ometepe → Monteverde is a ferry, a border and three buses, ≈ 11 h. The La Irma change isn't confirmed by the operators.
  - **Day 16:** Tracopa's ≈ 9-hour run to David, plus the Boquete bus.
  - **Day 20:** Boquete → El Valle, ≈ 7–8 h on Carnaval Sunday. The Day 37 flight also needs a 04:20 start.
- **La Fortuna rain** (Days 12 → 15). Rain falls on ≈ 3 days in 10 and is heavy on ≈ 1 in 6. If the forecast is grim from Day 9, move a night to Monteverde or San José ([alternatives](alternatives.md)).
- **Nicaragua** is at US Level 3 ("Reconsider travel"). Don't fly a drone or photograph police or government buildings; phones may be searched at the border.
- **Heat.** 5 nights with highs of 31–32 °C in León and Granada, and 3 at 30 °C in Panama. Pick rooms with a fan or A/C.
- **Day-tour roads.**
  - Confirm the El Yeso road (Cajón del Maipo, Day 56) with the tour operator; it was reported closed from km 21.7 in April.
  - Check the Volcán Barú summit road before the Day 18 climb.
- **The flight home** connects in Dallas in 1 h 30, including US immigration; a missed connection means a later flight to Seattle.

## Money
**Expected spend ≈ $4.5–5.1k** (≈ $81–90 a day all-in, 56 nights). **Carry ≈ $5.8k**, which includes a ≈ $0.7k private-room buffer.
- **Living ≈ $2.31k** (≈ $41 a night), plus a 10 % cushion. Beds at the picks come to ≈ $0.92k.
- **Transport ≈ $0.85–0.95k**, including four short flights and both award taxes.
- **Tours that include beds and meals ≈ $0.39–0.42k:** the Uyuni jeep tour and the Colca trek.
- **Sights, fees, admin and a route-change reserve ≈ $0.76–1.15k.**

**Points:** 25,000 Alaska miles in and 30,000 home, both not booked yet. Details: [budget-forecast.md](budget-forecast.md).

## Guides
**Region notes** (transport spine, region-wide warnings, open issues): [Costa Rica + Nicaragua](guides/costa-rica-nicaragua.md) · [Panama + southern Peru](guides/peru-panama.md) · [Chile + Bolivia](guides/chile-bolivia.md)

**Stops, in order:**
- **Nicaragua:** ✈ [León](guides/leon.md) → [Granada](guides/granada.md) → [Ometepe](guides/ometepe.md)
- **Costa Rica:** [Monteverde](guides/monteverde.md) → [La Fortuna](guides/la-fortuna.md), with a night in San José
- **Panama:** [Boquete](guides/boquete.md) → [El Valle de Antón](guides/el-valle-de-anton.md) → [Panama City](guides/panama-city.md)
- **Peru:** ✈ [Arequipa](guides/arequipa.md), with the [Colca Canyon](guides/colca-canyon.md) trek → [Puno](guides/puno.md)
- **Bolivia:** [Copacabana + Isla del Sol](guides/copacabana-isla-del-sol.md) → [La Paz](guides/la-paz.md) → ✈ [Sucre](guides/sucre.md) → [Potosí](guides/potosi.md) → [Uyuni and the jeep tour](guides/uyuni-jeep-tour.md)
- **Chile:** [San Pedro de Atacama](guides/san-pedro-de-atacama.md) → ✈ [Santiago](guides/santiago.md) → [Valparaíso](guides/valparaiso.md) → Santiago again → ✈ home

**Fallbacks, extras and the dropped stops** (their guides are kept, Guatemala's included): [alternatives.md](alternatives.md).
