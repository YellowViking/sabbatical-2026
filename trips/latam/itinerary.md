# Latin America itinerary (Day 1 → 66)

<sub>Prices last checked: Dec 2026. Re-check before booking.</sub>

**Status:** route decided: **[the mainstream route (M)](route-v7-options.md#the-mainstream-route-m-hubs-only-checked-live)**, chosen on 8 Dec 2026. It takes the hubs that guidebooks, blogs and the hostel market agree on, with no remote villages. **The award flight in is booked; nothing else is.**
- **Trip days, never dates.** Day 1 is the day the Alaska award lands in Santiago at 09:15 (`start` in [schedule.json](schedule.json)); Day 0 is the flight there. Every table, guide and map counts trip days ("Day 17 → 21" = arrive → leave), so the plan can be shared and shifted without rewriting it. Real dates live only in schedule.json and inside the booking links.
- **Weather:** the Andes come in December and early January, at the start of their wet season (as in every option considered). Central America follows from Day 35, in its dry season. Two exceptions: **La Fortuna** is wet in late January, and **Panama City, Granada and León** are hot (6 nights with highs of 30 °C or more). The [weather study](weather.md) covers the earlier mountain route.
- **To move things:** change `start` (the whole trip) or a stay's `nights` in schedule.json and run `python tools/latam/reschedule.py --apply`. It renumbers the later trip days, moves every booking-link date and redraws both maps; then re-check the weekday-only services it lists. ⚠️ It mis-maps a guide with two separate stays (Santiago, Panama City): check those guides by hand after a run.
- Beds, buses and flights were read live for 1 adult, in **USD**, on 8 Dec 2026 for these exact nights, unless marked **re-price**.
- ✅ = read on the operator's or property's own site. ≈ = an estimate, or from an aggregator or AI summary. 🟡 = not confirmed with the operator.
- Why this route, and the options it beat: [route-v7-options.md](route-v7-options.md). Fallbacks, extras and dropped stops: [alternatives.md](alternatives.md). Money: [budget-forecast.md](budget-forecast.md).

Map: [interactive route map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-options/trips/latam/latam-route-draft.svg) (click a stop for its guide) · [alternatives map](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-options/trips/latam/latam-alternatives-map.svg).

[![Route map: Santiago → Valparaíso → ✈ Calama → San Pedro de Atacama → the Uyuni jeep tour → Potosí → Sucre → La Paz → Lake Titicaca → Puno → Arequipa and Colca → ✈ Panama → Costa Rica → Nicaragua → Guatemala](latam-route-draft.svg)](https://raw.githubusercontent.com/YellowViking/sabbatical-2026/latam-route-v7-options/trips/latam/latam-route-draft.svg)

<sub>🖱️ Click the map to open the interactive version, where each stop opens its guide.</sub>

## At a glance

| Days | Stop (nights) | Bed pick: total, channel | Backup / private alt | Getting there | Guide |
|---|---|---|---|---|---|
| Day 0 → 1 | ✈ Seattle → Santiago | — | — | Alaska award, **booked**; lands Day 1 09:15 | [→](guides/santiago.md) |
| Day 1 → 4 | **Santiago** (3) | Ventana Sur Hostal, 6-bed mixed dorm with breakfast (location 9.7; Hostelworld 98%; 🚶 7 min from Metro Santa Isabel), $64.08, Hostelworld ✅ | Hostal Forestal, own site, $48.71 (bed bugs reported in Nov 2026) · TQCaleta Downtown (curtains), $42 | Centropuerto bus + Metro Lines 1 and 5 from the airport, ≈ 47 min, CLP 2,500 | [→](guides/santiago.md) |
| Day 4 → 7 | **Valparaíso** (3) | Hostal Licanantay, 6-bed dorm of curtained capsules (location 9.3), $29, Booking ✅ | La Casa Piola, $22 · private: Hostal Destino Bellavista, single, $45 | Pullman from Terminal Alameda, 1 h 40, CLP 4,040–7,830 | [→](guides/valparaiso.md) |
| Day 7 → 10 | **Santiago** again (3): the Cajón del Maipo by day tour | Ventana Sur again, $64.08, Hostelworld ✅ | Hostal Forestal, own site, $49.41 · TQCaleta, $42.99 | Pullman back, 1 h 40. **Day 8:** El Yeso reservoir day tour from $21 (GetYourGuide; 🟡 confirm the road is open), or the guided Volcán San José hike, $150. **Day 9:** Cerro Manquehue on foot | [→](guides/santiago.md) |
| Day 10 | ✈ | — | — | **JetSMART Santiago 14:25 → Calama 16:35**, $65 basic fare; Transvip van to the hostel door, CLP 17,900 ≈ $17 | [→](guides/san-pedro-de-atacama.md) |
| Day 10 → 13 | **San Pedro de Atacama** (3) | Backpackers San Pedro, 4-bed mixed dorm (Hostelworld 97 from 2,792), $57, Hostelworld ✅ | Hostal Campo Base, with breakfast, $61 · Hostal Copart (location 9.9), $67; both Booking | Valle de la Luna CLP 10,800. Cerro Toco would need a 4th night (optional). The moon is 73–95 % full, so skip the stargazing tours | [→](guides/san-pedro-de-atacama.md) |
| Day 13 → 15 | **Jeep tour to Uyuni** (2) | Estrella del Sur, $260 in shared rooms ($280 with private bathrooms), beds and meals included; + Bs 210–250 park and border fees, cash | World White Travel, $275 · cheapest: Cordillera Traveller, ≈ $239 | Pickup at the hostel ≈ 06:30; Bolivian border at Hito Cajón; ends in Uyuni ≈ 13:00–15:00 on Day 15 | [→](guides/uyuni-jeep-tour.md) |
| Day 15 → 17 | 🎄 **Potosí** (2): Christmas Eve and Christmas Day | Hostal Eucalyptus, private double with bathroom and breakfast (location 9.4), $63, Booking ✅ ($66 Hostelworld) | The Koala Den, 8-bed dorm, $22 (private double $50), Hostelworld · Hostal Colonial, single, $104 | Bus Uyuni 15:00 → Potosí 19:00, $13–15 (18 a day). Cerro Rico mine tour on the morning of Day 17 (🟡 confirm it runs the day after Christmas) | [→](guides/potosi.md) |
| Day 17 → 21 | **Sucre** (4) | Villa Oropeza, curtained 8-bed dorm (Hostelworld 97 from 1,183; location 9.8), $22, Hostelworld ✅ | Santa Teresa Alley (curtains), $24, Hostelworld | Bus Potosí 14:00 → Sucre 18:00, $7. Tarabuco's Sunday market on Day 18; the Maragua crater hike on Days 19 → 20 | [→](guides/sucre.md) |
| Day 21 | ✈ | — | — | **BoA Sucre 09:05 → La Paz 11:25** via Cochabamba, $66 | [→](guides/la-paz.md) |
| Day 21 → 25 | 🎆 **La Paz** (4): New Year's Eve (Day 22) and New Year's Day (Day 23) | Raven La Paz, Sopocachi, curtained 8-bed dorm (location 9.4), $43, Booking ✅ (8 beds left) | La Casa Bonita (curtains), $48 · private: Hotel Sagarnaga, twin, $159 | Minibus 212 from El Alto airport to the hostel's street (≈ Bs 5–8); Mi Teleférico to the bus terminal on Day 25. A mountain day on Day 22 or 23 (Pico Austria $115, Chacaltaya from $38); 🚵 **the Death Road on Day 24**, Barracuda $90 (no rides on New Year's Day) | [→](guides/la-paz.md) |
| Day 25 → 26 | **Isla del Sol** (1) | Inti Wasi Lodge, Yumani, double with bathroom and breakfast, $18, Booking ✅ | Hostal Inti Wayra, twin, $26 · Hostal Tawri, $17.77, Hostelworld | Vicuña Travel La Paz 07:30 → Copacabana, $7; boat 13:30 to Yumani | [→](guides/copacabana-isla-del-sol.md) |
| Day 26 → 27 | **Copacabana** (1) | Mia Posada, single with bathroom, $17, Hostelworld ✅ | Hostal Florencia, single, shared bathroom, $5.92 | Boat back from the island | [→](guides/copacabana-isla-del-sol.md) |
| Day 27 → 28 | **Puno** (1) | Kantaya, 10-bed ensuite dorm, $10.50, Hostelworld ✅ | Iguana (same building), $10.35 · Urpi Wasi, $9 · private: Hostal Milagros Inn, double, $21 | Trans Titicaca Copacabana 13:30 → Puno ≈ 16:30, $10. The Uros islands by boat on the morning of Day 28, $12 | [→](guides/puno.md) |
| Day 28 | 🚌 | — | — | **Cruz del Sur Puno 14:45 → Arequipa ≈ 21:30**, S/75 ≈ $20 | [→](guides/arequipa.md) |
| Day 28 → 35 | **Arequipa** (5) with the **Colca trek** (2 nights, Day 30 → 32) | Lonko, 6-bed dorm, rooftop with volcano views (location 9.5), $73 for all 7 nights, Booking ✅; it keeps your bed and bag during the trek | Way Kap (curtains), $83 · Econunay, $64, Hostelworld · private: Los Andes B&B, single, $196 | **Colca:** the 3-day trek from Day 30, 03:00 pickup, ≈ $125 with 2 nights and meals (or the 2-day tour from $50). **Days 32 → 35 are spare:** a blockade buffer, or option C (Huacachina) | [→](guides/arequipa.md) · [Colca](guides/colca-canyon.md) |
| Day 35 | ✈ | — | — | **Sky Arequipa 06:50 → Lima 08:35 + Copa CM760 Lima 13:20 → Panama City 17:08**: two tickets, self-transfer in Lima, from $65 + $288. On points: Copa on United miles, 17,500 + $31.49 | [→](guides/panama-city.md) |
| Day 35 → 36 | **Panama City** (1) | El Machico, curtained dorm with breakfast (location 9.2), $23.10 with tax, Booking ✅ | Bodhi Panama City, $25.30 · private: Greg's Place in Albrook, $78 | Metro from Tocumen (Line 2 → Line 1, $0.85) + 🚶 16 min | [→](guides/panama-city.md) |
| Day 36 → 38 | **El Valle de Antón** (2): crater-rim hikes and cloud forest | Bodhi El Valle, curtained dorm with breakfast (location 9.7; Hostelworld 95 from 993), $36.96 with tax, Hostelworld ✅ ($37.40 Booking) | Mejor-Club, $28 (Hostelworld) · private: Bodhi's budget double, ≈ $105 | Metro to Albrook, then the El Valle minibus, ≈ 2 h, ≈ $4.25–5 | [→](guides/el-valle-de-anton.md) |
| Day 38 | 🚌 | — | — | **Local buses El Valle → Interamericana → David** (≈ 6–8 h, ≈ $17–20), then the Boquete bus, $1.75–2 | [→](guides/boquete.md) |
| Day 38 → 42 | **Boquete** (4): the flower and coffee fair's last weekend (Days 38–39) | ONDA Boquete ("Socialtel" on Booking), curtained dorm (location 9.7), $136, Agoda ✅ ($143 Booking) | Bambuda Castle (curtains), $196 · private: Buena Vista, $261 · overflow: Penny House, David, $60 | Volcán Barú sunrise climb, Day 39 → 40 | [→](guides/boquete.md) |
| Day 42 | 🚌 into Costa Rica | — | — | Bus to David ≈ 06:30, then **Tracopa direct 08:30 → San José ≈ 16:25**, $21 (buy it at the David terminal on Day 38) | [→](guides/boquete.md) |
| Day 42 → 43 | **San José** (1) | Chillout Hostel Barrio Escalante, 8-bed mixed dorm (location 9.2), $22.60 with VAT, Booking ✅ | Posada Trianon, private single, $33.90 · Casa Mayela, private, $45 | 🚶 38 min from the Tracopa terminal and 38 min to Terminal Atlántico Norte for the morning bus (or a San Pedro city bus; the direct route 16 stopped in Oct 2026) | [→](guides/la-fortuna.md) |
| Day 43 → 46 | **La Fortuna** (3) | Alpha Arenal, curtained 8-bed dorm (location 9.4), $27, Booking ✅ | Pura Vibra, $36 · Ceiba, $43 · private: Casa Paraíso, ≈ $182 (re-price) | **Bus 08:40 from Atlántico Norte → La Fortuna ≈ 12:10**, ≈ $9.45 🟡; Interbus door to door, $70.40, as the backup. ⚠️ Rain on most days in late January | [→](guides/la-fortuna.md) |
| Day 46 → 49 | **Monteverde** (3) | OutBox Inn, curtained 8-bed dorm (location 9.7), $62, Booking ✅ | Monteverde Backpackers, ≈ $41, Hostelworld · private: Cowboy Hostel, triple, $105 | **Jeep-boat-jeep 08:00 → Santa Elena ≈ 12:00**, MonteTours $39 (it runs with 4; with fewer you pay the empty seats) | [→](guides/monteverde.md) |
| Day 49 → 52 | **Ometepe** (3) | Hospedaje Soma, 5-bed mixed dorm, pool (location 9.2), $34.50 with VAT, Booking ✅ | Hospedaje Central: single with A/C $45, or a dorm bed $30 · Nómadas, dorm, $31 | ⚠️ **Transmonteverde 05:30 → Puntarenas → Liberia → Peñas Blancas → Rivas → the San Jorge ferry**, ≈ 12 h, ≈ $25 (times after Puntarenas 🟡); Costa Rica exit $8 + Nicaragua entry ≈ $12–14, cash | [→](guides/ometepe.md) |
| Day 52 → 55 | **Granada** (3) | De Boca en Boca, curtained dorm with breakfast (location 9.8), $42, Booking ✅ | Hostal Azul (curtains, A/C), $42 | Morning ferry, then the Rivas → Granada bus (≈ $4), or Bigfoot's shuttle from the San Jorge pier at 10:00, $24.90. Mombacho and Masaya at night on Day 53; Laguna de Apoyo on Day 54 | [→](guides/granada.md) |
| Day 55 → 57 | **León** (2) | Casa Lula, mixed dorm (location 9.7), $22, Booking ✅ | Bigfoot, $27.78, Hostelworld (a party hostel) | Bigfoot shuttle from Granada 06:00 → ≈ 09:00, $19.90. Cerro Negro on Day 56, $39.90 + $10 | [→](guides/leon.md) |
| Day 57 | 🚐 three borders | — | — | ⚠️ **Roneey Shuttle León 03:30 → Antigua ≈ 21:30**, through Honduras and El Salvador, $70 + $11 border fees in cash; backup: Tropicana's shuttle, $83 + $20 | [→](guides/acatenango.md) |
| Day 57 → 60 | **Antigua** (3) | Somos, curtained dorm with a full kitchen, Q390 ≈ $51, own site ✅ (≈ $52 Hostelworld) | Flore Hostel, ≈ $57, Booking | The shuttle drops you at the door. Two slow days to acclimatise; the OX briefing on Day 59, 17:00 | [→](guides/acatenango.md) |
| Day 60 → 61 | **Acatenango** (1) | OX Expeditions, Deluxe Camping (tents), $109 + Q100 park fee in cash: transport, guides, meals, tent at its camp | Tropicana on Day 59, $90 with the park fee | Leaves 06:30; back in Antigua ≈ 12:00 on Day 61 | [→](guides/acatenango.md) |
| Day 61 → 65 | **Lake Atitlán**, San Pedro La Laguna (4) | Hostel el Talpetate, 4-bed male dorm, kitchen, 5 min from the boats, $45, Booking ✅ | Hospedaje Lolita, $52 · Casa Argentina, $78 | Benjy Travel Antigua 14:00 → San Pedro 18:30, $25. Volcán San Pedro on Day 63; the Indian Nose at sunrise on Day 64 | [→](guides/lake-atitlan.md) |
| Day 65 → 66 | ✈ home | — | — | Boat 14:00 to Panajachel, $8; Eterna Primavera 16:00 → Guatemala City airport 21:00, $35 (backup: Atitrans direct 09:30, $44); ⚠️ **Alaska award AS1636 02:26 (Day 66) → Los Angeles → Seattle 10:56, 22,500 miles + $56.79** (not booked yet) | [→](guides/lake-atitlan.md) |

Every stop has its own guide in [`guides/`](guides/) (→ column), with a **Book** table at the top: dates and 1 adult are pre-filled in every link. Where a guide's header disagrees with this table on nights or days, this table and schedule.json win.

## On Google Maps
The saved lists were tagged in early December for **the previous (mountain) route**, so some of its beds are still ⭐ Starred and M's new picks aren't saved yet. Re-tagged for M so far: the 🚉 transit stops, the beds of Santiago, Valparaíso, San José and Ometepe, and all of El Valle de Antón (beds, hikes, sights, food); the other stops' beds still need it. The conventions stay the same:
- **Beds:** each night's pick is ⭐ **Starred**. Backups and private alternatives are in **🛏️ Beds – LatAm backups**.
- **Sights:** in **Want to go**. **Food:** in **Restaurants**. **Drinking places:** in **Craft beer 🍺**.
- **Hikes, walks and bike routes:** in **🥾 Hikes – LatAm**, **🚶 Walks – LatAm** and **🚲 Bike – LatAm**.
- **Getting around:** the airports, bus terminals, metro and Merval stations, piers and border posts the plan uses are in **🚉 Transit – LatAm**, each with a note giving the trip day and what to catch there (route M).
- **Dropped stops:** their places stay in the lists, with notes starting "Not on the v7 route ·".

## Getting to the beds
No taxis unless nothing else runs (user rule). Most picks are a short walk from the bus; these need a city bus, a cable car or a climb (from the guides' Book tables):

| Stop | Pick | How |
|---|---|---|
| [Santiago](guides/santiago.md) | Ventana Sur Hostal | From the airport: Centropuerto bus to República + Metro Line 1 to Baquedano and Line 5 to Santa Isabel (≈ 47 min), then 🚶 7 min |
| [Valparaíso](guides/valparaiso.md) | Hostal Licanantay | From the Rodoviario: a micro or a 28-min walk; 🚶 10 min from Bellavista station |
| [San Pedro de Atacama](guides/san-pedro-de-atacama.md) | Backpackers San Pedro | The Transvip van from Calama airport drops you at the door |
| [Potosí](guides/potosi.md) | Hostal Eucalyptus | From the new bus terminal: 🚌 a micro to the centre (≈ Bs 4, ≈ 30 min), then 🚶 5 min. Taxi only if no micro comes on Christmas Eve night |
| [Sucre](guides/sucre.md) | Villa Oropeza | From the bus terminal: 🚌 micro A, which runs along the hostel's street (≈ Bs 4–5), or 🚶 31 min, mostly downhill |
| [La Paz](guides/la-paz.md) | Raven La Paz | From El Alto airport: 🚐 minibus 212, which ends on Raven's street (≈ Bs 5–8, ≈ 45 min). To the bus terminal on Day 25: 🚡 Mi Teleférico, Blanca + Naranja (opens 06:30 on Sundays) |
| [Isla del Sol](guides/copacabana-isla-del-sol.md) | Inti Wasi | From Yumani pier: a steep stairway, 13 min, with a daypack (the big bag stays in Copacabana) |
| [Puno](guides/puno.md) | Kantaya | From the bus terminal: 🚶 26 min (2 km, nearly flat), or a combi (≈ S/1) |
| [Arequipa](guides/arequipa.md) | Lonko | From the bus terminal at ≈ 21:30: 🚕 ≈ 14 min, S/8–15, from the rank inside (the combis stop ≈ 21:00; by day the Transcayma "Embajada" combi, S/1–1.30). Day 35's 05:10 airport run is also a taxi: no bus serves the airport |
| [Colca](guides/colca-canyon.md) | The Sangalle oasis | On foot only, ≈ 2–3 h down into the canyon, with the trek |
| [Panama City](guides/panama-city.md) | El Machico | From Tocumen: 🚇 Metro Line 2 → Line 1 to Iglesia del Carmen ($0.85), then 🚶 16 min |
| [El Valle de Antón](guides/el-valle-de-anton.md) | Bodhi El Valle | From the market minibus stop: 🚶 5 min |
| [San José](guides/la-fortuna.md) | Chillout Hostel | From the Tracopa terminal: 🚶 38 min (2.8 km), or a San Pedro bus from the Museo Nacional (≈ 34 min). The direct route 16 bus stopped in Oct 2026 |
| [La Fortuna](guides/la-fortuna.md) | Alpha Arenal | From the bus terminal: 🚶 15 min |
| [Ometepe](guides/ometepe.md) | Hospedaje Soma | From Moyogalpa port: 🚶 14 min |

## Book these first (they sell out or need you)
Every guide also has a **Book (one click)** table at the top, with dates and 1 adult pre-filled.

| # | What | Why now | One click |
|---|---|---|---|
| 0 | 🛂 **Entry paperwork** | **Yellow fever:** Bolivia, Panama and Costa Rica want the certificate; get the shot ≥ 10 days before Bolivia (Day 13). **Bolivia:** visa-free for US passports (confirm for the passport you use). **Panama:** proof of onward travel and of funds ($500–1,000). **Costa Rica:** a ticket out of Costa Rica itself (e.g. Tica Bus San José → Managua, $33) and funds of $100 a month. **Nicaragua:** the free advance registration, ≥ 7 days before entering (by Day 42). **Guatemala:** send Roneey a passport copy for the border pre-registration | [Tica Bus](https://www.ticabus.com/en/) · [Nicaragua registration](https://solicitudes.migob.gob.ni/) · [CDC: Panama](https://wwwnc.cdc.gov/travel/destinations/traveler/none/panama) · [CDC: Costa Rica](https://wwwnc.cdc.gov/travel/destinations/traveler/none/costa-rica) |
| 1 | 🌋 **OX Expeditions, Acatenango**, Day 60 → 61 ($109, $29 deposit) | **3 tent seats left on Day 60**; Day 59 is already full. Backup: Tropicana on Day 59, $90 | [OX Expeditions](https://oxexpeditions.com/tours/acatenango-overnight-deluxe-camping/) · [Tropicana](https://tropicanahostel.com/product/acatenango-hike/) |
| 2 | ✈ **Alaska award home**, Guatemala City → Seattle, AS1636 02:26 on Day 66 (22,500 + $56.79) | 9 seats at that price when checked | [Alaska award search](https://www.alaskaair.com/search/results?A=1&O=GUA&D=SEA&OD=2027-02-13&OT=Anytime&RT=false&UPG=none&ShoppingMethod=onlineaward&awardType=MilesOnly) |
| 3 | 🚙 **Jeep tour to Uyuni**, Estrella del Sur, leaving Day 13 ($260 shared rooms, $100 deposit) | The holiday weeks fill; Day 13 was open (23–24 seats) | [Estrella del Sur](https://estrelladelsuruyuni.com/tours/tours-desde-san-pedro-de-atacama-salar-de-uyuni-3-dias-2-noches/) |
| 4 | ✈ **JetSMART Santiago → Calama**, Day 10 14:25 ($65) | Low-cost fares rise; add a cabin or checked bag when booking (the basic fare is a small personal item only) | [Google Flights](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjYtMTItMTlqBRIDU0NMcgUSA0NKQ0ABSAGYAQI&curr=USD&hl=en) · [JetSMART](https://jetsmart.com/cl/es/) |
| 5 | 🛏️ **Ventana Sur Hostal**, Santiago, Day 1 → 4 and Day 7 → 10 ($64.08 each, breakfast included) | 6 and 5 beds free in the mixed dorm when checked; free cancellation ends 2 days before each stay, then the 15% deposit is lost | [Hostelworld, Day 1 → 4](https://www.hostelworld.com/hostels/p/39233/ventana-sur-hostal/?from=2026-12-10&to=2026-12-13&guests=1) · [Hostelworld, Day 7 → 10](https://www.hostelworld.com/hostels/p/39233/ventana-sur-hostal/?from=2026-12-16&to=2026-12-19&guests=1) |
| 6 | 🎄 **Hostal Eucalyptus**, Potosí, Day 15 → 17 ($63) | Christmas; the old pick (Los Faroles) is closed over the holidays | [Booking](https://www.booking.com/hotel/bo/eucalyptus-potosi-villa-imperial-de-potosi.html?checkin=2026-12-24&checkout=2026-12-26&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · dorm backup: [The Koala Den](https://www.hostelworld.com/hostels/p/317982/the-koala-den-hostel/?from=2026-12-24&to=2026-12-26&guests=1) |
| 7 | 🎆 **Raven La Paz**, Day 21 → 25 ($43) | New Year; 8 beds left when checked | [Booking](https://www.booking.com/hotel/bo/raven-la-paz2.html?checkin=2026-12-30&checkout=2027-01-03&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 8 | ✈ **BoA Sucre → La Paz**, Day 21 09:05 ($66) | The day before New Year's Eve | [Google Flights](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjYtMTItMzBqBRIDU1JFcgUSA0xQQkABSAGYAQI&curr=USD&hl=en) · [BoA](https://www.boa.bo/) |
| 9 | 🛏️ **Hostal Licanantay**, Valparaíso, Day 4 → 7 ($29) · **Backpackers San Pedro**, Day 10 → 13 ($57) · **Villa Oropeza**, Sucre, Day 17 → 21 ($22) | San Pedro's quiet pick (Lackuntur) is already full; Licanantay cancels free until Day 1 | [Licanantay (Booking)](https://www.booking.com/hotel/cl/hostal-licanantay-valparaiso.html?checkin=2026-12-13&checkout=2026-12-16&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Backpackers San Pedro (Hostelworld)](https://www.hostelworld.com/hostels/p/47324/backpackers-san-pedro/?from=2026-12-19&to=2026-12-22&guests=1) · [Villa Oropeza (Hostelworld)](https://www.hostelworld.com/hostels/p/101313/villa-oropeza-hostel/?from=2026-12-26&to=2026-12-30&guests=1) |
| 10 | ✈ **Arequipa → Lima → Panama City**, Day 35: Sky 06:50 + Copa CM760 13:20 (from $65 + $288) | Two separate tickets, with 4 h 45 to change in Lima. Or Copa on United miles, 17,500 + $31.49 | [Sky (Google Flights)](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjctMDEtMTNqBRIDQVFQcgUSA0xJTUABSAGYAQI&curr=USD&hl=en) · [Copa (Google Flights)](https://www.google.com/travel/flights/search?tfs=GhoSCjIwMjctMDEtMTNqBRIDTElNcgUSA1BUWUABSAGYAQI&curr=USD&hl=en) · [United award search](https://www.united.com/en/us/fsr/choose-flights?f=LIM&t=PTY&d=2027-01-13&tt=1&at=1&sc=7&px=1&taxng=1&newHP=True&clm=7&st=bestmatches&tqp=A) |
| 11 | 🛏️ **Bodhi El Valle**, Day 36 → 38 ($36.96 with tax) | El Valle has only two hostels; free cancellation until 24 h before on Hostelworld | [Hostelworld](https://www.hostelworld.com/hostels/p/92204/bodhi-hostel-and-lounge/?from=2027-01-14&to=2027-01-16&guests=1) · [Booking](https://www.booking.com/hotel/pa/bodhi-hostel-amp-lounge.html?checkin=2027-01-14&checkout=2027-01-16&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 12 | 🛏️ **ONDA Boquete**, Day 38 → 42 ($136) | The flower fair's last weekend: Boquete's cheapest dorm and value private were already sold out | [ONDA (Agoda)](https://www.agoda.com/partners/partnersearch.aspx?hid=35353686&checkin=2027-01-16&checkout=2027-01-20&NumberofAdults=1&Rooms=1) · [ONDA (Booking)](https://www.booking.com/hotel/pa/socialtel-boquete.html?checkin=2027-01-16&checkout=2027-01-20&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) |
| 13 | 🚙 **MonteTours jeep-boat-jeep**, La Fortuna → Monteverde, Day 46 08:00 ($39) | It runs with 4 passengers; booking early helps it fill | [MonteTours](https://montetours.com/jeep-boat-jeep-tour-from-la-fortuna-to-monteverde/) |
| 14 | 🚐 **Roneey Shuttle León → Antigua**, Day 57 03:30 ($70 + $11 in cash) | Its calendar opens only ≈ 16 days ahead (≈ Day 41): book then, and send a passport copy | [Roneey](https://www.roneeyshuttle.com/p_page.php?idp=NIC&idc=9&idr=2&idcd=1&idlang=EN&p=p_page.php) |
| 15 | 🛏️ **Somos**, Antigua, Day 57 → 60 (Q390 ≈ $51) + **Hostel el Talpetate**, San Pedro La Laguna, Day 61 → 65 ($45) | Talpetate is new and small; the pick is its 4-bed male dorm | [Somos](https://banana-hotels.com/booking-engine/somos1/2027-02-04/2027-02-07/both) · [Talpetate (Booking)](https://www.booking.com/hotel/gt/hostel-el-talpetate-san-pedro-la-laguna-san-pedro-la-laguna.html?checkin=2027-02-08&checkout=2027-02-12&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD) · [Talpetate (Hostelworld)](https://www.hostelworld.com/hostels/p/339600/hostal-el-talpetate-san-pedro-la-laguna/?from=2027-02-08&to=2027-02-12&guests=1) |

## Holiday backups
Every stay on a holiday has a backup bed or plan, taken from its guide.

| Holiday | Stop | How tight | Backup |
|---|---|---|---|
| 🎄 Christmas Eve (Day 15) and Christmas Day (Day 16) | [Potosí](guides/potosi.md), Day 15 → 17 | You arrive from the jeep tour on Christmas Eve, ≈ 19:00. Many restaurants close that night, so eat in Uyuni or carry food. The old pick, Los Faroles, is closed over the holidays | The Koala Den: dorm $22, or a private double $50 (Hostelworld) · Hostal Colonial, $104. If the tour runs late: a night in Uyuni and a Day 16 morning bus (one Potosí night is lost) |
| 🎆 New Year's Eve (Day 22) and New Year's Day (Day 23) | [La Paz](guides/la-paz.md), Day 21 → 25 | A big city: Raven had 8 beds left. No Death Road on New Year's Day (it's on Day 24), and shops and markets close | La Casa Bonita, $48 · private: Hotel Sagarnaga, $159 |
| 🌸 The Boquete flower and coffee fair (last weekend, Days 38–39) | [Boquete](guides/boquete.md), Day 38 → 42 | ONDA was at its normal price, but Doña Cata and Casa Pedro were sold out | Bambuda Castle, $196 · Penny House in David, $60 (the Boquete buses leave from the same terminal, ≈ 1 h) |
| 🎭 Carnaval (Days 59–62) | [Antigua](guides/acatenango.md) and [Lake Atitlán](guides/lake-atitlan.md) | No squeeze found: Somos charges Q130 every night, Carnaval Saturday included. Panama's Carnaval starts long after you've left | Flore Hostel, ≈ $57 · Hospedaje Lolita, $52 |

## Biggest risks
- **Bolivian road blockades** (Days 13 → 27). A diesel price rise set off blockades on the Oruro–Potosí–Sucre road. Re-check the week before Day 13, then before each bus. The 3 spare Arequipa days (Day 32 → 35) absorb a delay; BoA flies round a blocked road (Uyuni or Sucre → La Paz). Storms can also shut the Hito Cajón border for 1–3 days.
- **Altitude.** The jeep tour climbs from San Pedro (2,400 m) to the geysers at ≈ 4,900 m on its first full day; Potosí (4,070 m) and La Paz (3,640 m) follow. The three San Pedro nights and Valle de la Luna are the acclimatisation.
- **Christmas logistics** (Days 15 → 17). The tour ends on Christmas Eve afternoon, and the mine tour on Day 17 isn't confirmed for the day after Christmas.
- **La Fortuna rain** (Days 43 → 46). Rain falls on most late-January days on that slope. If the forecast is grim from Day 38, move its nights to Monteverde or Granada ([alternatives](alternatives.md)).
- **Two long travel days.** Day 49: Monteverde → Ometepe is a chain of buses, a border and a ferry, ≈ 12 h, with the times after Puntarenas not confirmed by the operators. Day 57: León 03:30 → Antigua ≈ 21:30 through three borders; a slow border makes it longer, which is one reason Days 58–59 are kept slow.
- **Acatenango seats.** OX had 3 seats left on Day 60. If Fuego's activity closes the volcano, the night goes to the lake instead ([Acatenango guide](guides/acatenango.md)).
- **Guatemala** is at US Level 3 ("Reconsider travel"); San Marcos and Huehuetenango, at Level 4, are off the route. Every hike is guided and every ride is a tourist shuttle: no chicken buses or white taxis. Tourist assistance (ASISTUR): 1500.
- **Heat.** 6 nights with highs of 30 °C or more: Panama City (1), Granada (3) and León (2). Pick rooms with a fan or A/C.
- **Day-tour roads.** The El Yeso road (Cajón del Maipo, Day 8) was reported closed from km 21.7 in April: confirm with the tour operator. Check the Volcán Barú summit road in Boquete before the Day 39 → 40 climb.

## Money
**Expected spend ≈ $5.0–5.5k** (≈ $78–85 a day all-in, 65 nights). **Carry ≈ $6.3k**, which includes a ≈ $0.8k private-room buffer.
- **Living ≈ $2.54k** (≈ $39 a night), plus a 10 % cushion. Beds at the picks come to ≈ $0.96k.
- **Transport ≈ $0.95–1.05k**, including four short flights and the award taxes home.
- **Tours that include beds and meals ≈ $0.53k:** the Uyuni jeep tour, the Colca trek and Acatenango.
- **Sights, fees, admin and a route-change reserve ≈ $0.77–1.13k.**

Points: the award in is booked; home is 22,500 Alaska miles + $56.79. Details: [budget-forecast.md](budget-forecast.md).

## Guides
**Region notes** (transport spine, region-wide warnings, open issues; parts are from earlier routes): [Chile + Bolivia](guides/chile-bolivia.md) · [Southern Peru + Panama](guides/peru-panama.md) · [Costa Rica + Nicaragua](guides/costa-rica-nicaragua.md)

**Stops, in order:**
- **Chile:** [Santiago](guides/santiago.md) → [Valparaíso](guides/valparaiso.md) → Santiago again → ✈ [San Pedro de Atacama](guides/san-pedro-de-atacama.md)
- **Bolivia:** [Jeep tour to Uyuni](guides/uyuni-jeep-tour.md) → [Potosí](guides/potosi.md) → [Sucre](guides/sucre.md) → ✈ [La Paz](guides/la-paz.md) → [Copacabana + Isla del Sol](guides/copacabana-isla-del-sol.md)
- **Peru:** [Puno](guides/puno.md) → [Arequipa](guides/arequipa.md), with the [Colca Canyon](guides/colca-canyon.md) trek
- **Panama:** ✈ [Panama City](guides/panama-city.md) → [El Valle de Antón](guides/el-valle-de-anton.md) → [Boquete](guides/boquete.md)
- **Costa Rica:** San José → [La Fortuna](guides/la-fortuna.md) → [Monteverde](guides/monteverde.md)
- **Nicaragua:** [Ometepe](guides/ometepe.md) → [Granada](guides/granada.md) → [León](guides/leon.md)
- **Guatemala:** [Antigua + Acatenango](guides/acatenango.md) → [Lake Atitlán](guides/lake-atitlan.md) → ✈ home

**Fallbacks, extras and the dropped stops** (their guides are kept): [alternatives.md](alternatives.md).
