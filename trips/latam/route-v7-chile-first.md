# LatAm route v7 (draft, 6 Dec 2026): Chile first

Status: **work in progress, not decided yet.** Branched from `latam-route-v5`; the v5 route from Foz do Iguaçu on is unchanged.
**Day 1 = arrival in Santiago, Wed 9 Dec 2026** (Day N = 9 Dec + (N − 1)). Earlier reasoning: [route-v5-brainstorm.md](route-v5-brainstorm.md).

**What changed:**
- The trip now starts in Santiago on **Wed 9 Dec**: Alaska award, AA945 lands 08:15 (business 60k + $25.60, 1 seat on 6 Dec).
- The user wants Chile's dry December for nature first, instead of flying straight on to Rio.
- Patagonia is low priority, since Argentine Patagonia was done in Jan 2026. Cut repeated scenery.
- **Fixed in every option:** Foz do Iguaçu from **Sat 19 Dec** (Day 11) and everything after it keep their dates.

**State of this branch:** `schedule.json` and the guides still hold an interim "fly straight on to Rio" version (LATAM SCL 12:35 → GIG, Teresópolis 2, Rio 3). It was made before the user asked for Chile first, and gets rebuilt once an option below is chosen.

## Options, 9 → 19 Dec

| Option | Nights | Leaves out | ≈ Cost |
|---|---|---|---:|
| **A: central Chile** | Cajón del Maipo 3 · Olmué/La Campana 1 · Valparaíso 2 · Vilches/Altos de Lircay 3 · Santiago airport 1 → JetSMART SCL 05:49 → IGU 08:50 Sat 19 | Rio, Ilha Grande, Pucón | $510 |
| A2: Chile + Pucón | Cajón 3 · Lircay 3 · Pucón 3 · Santiago airport 1. Bus Talca → Pucón (≈ 7 h, unverified), then Sky Temuco 10:49 → SCL Fri 18 ($31) | Rio, Valparaíso, La Campana | $525 |
| B: Chile + Rio | Cajón 3 · La Campana 1 · Valparaíso 2 → ✈ Rio Tue 15 · Rio 2 · Ilha Grande 2 → Gol GIG 20:00 → IGU Sat 19 | Lircay, Pucón | $645 |
| **D: over the Andes** (user, 6 Dec: "land border and east, unless the weather is bad") | Valparaíso 2 · Olmué 2 · Cajón 3 · bus over Cristo Redentor Wed 16 · Uspallata 2 (Aconcagua) · bus to Mendoza, ✈ MDZ → Puerto Iguazú Fri 18 · Puerto Iguazú 1 · bus to Foz Sat 19 | Lircay (unless the fallback is used) | $600–640 |

- Costs are beds + flights + about $50–80 of buses and boats (estimated, not priced). The Brazil e-visa ($80.90) is needed in every option.
- **D's fallback:** if the pass is closed, or snow is forecast for the 16th, stay in Chile: Lircay 16 → 18, a night by the airport, then JetSMART to Foz on Sat 19 (A's ending). Book Uspallata and Lircay with free cancellation, and buy the MDZ → IGR flight on the evening of the 15th.
- **Why not all the way east by bus:**
  - Mendoza → Puerto Iguazú is 33–40 h by bus (≈ $180), about the price of the flight ($181–262), through farmland and scrub.
  - The one nature stop on the way, Iberá, needs 3+ days: 27–29 h to Corrientes, then a minibus from Mercedes out at noon and back at 04:00.
  - Storms are forecast there most days up to the 14th.
- **Recommendation (6 Dec):** start on the coast (Valparaíso, Olmué) whichever option is picked, because a storm crosses the central Andes on 9–13 Dec. Then A, or D with A's ending as the fallback. **Not decided yet.**

## Weather

Wet days (≥ 1 mm) on 9–19 Dec, Open-Meteo archive:

| Place | Highs | Wet days | Years |
|---|---|---:|---|
| Olmué / La Campana | 26 °C | 0% | 2021–25 |
| Cajón del Maipo | 23 °C | 4% | 2021–25 |
| Valparaíso | 20 °C | 4% | 2021–25 |
| Vilches / Altos de Lircay | 21 °C | 11% | 2021–25 |
| Pucón | 21 °C | 40% | 2021–25 |
| Rio, Ilha Grande | 28 °C | 53% | 2021–25 |
| Foz do Iguaçu | 31 °C | 40% | 2021–25 |
| Uspallata | 27 °C | 7% | 2016–25 |
| Puente del Inca | 15 °C | 21% | 2016–25 |
| Cristo Redentor pass | 7 °C | 33% (snow on 5 of 110 days) | 2016–25 |
| Mendoza | 30 °C | 10% | 2016–25 |
| Iberá (Colonia Pellegrini) | 31 °C | 29% | 2016–25 |
| Puerto Iguazú | 31 °C | 45% | 2016–25 |

Forecast read on 6 Dec (ECMWF, GFS and ICON; weak after about 7 days):

| | 9–13 Dec | 14–16 Dec | 17–19 Dec |
|---|---|---|---|
| Valparaíso / Olmué | Dry | Dry | Dry |
| Cajón del Maipo | Rain, snow on the 13th | Dry | Showers possible |
| Cristo Redentor pass | Snow every day | Dry | Light snow possible |
| Altos de Lircay | Rain | Dry | Showers possible |
| Uspallata / Mendoza | Showers | Dry; Mendoza up to 34 °C | Mostly dry |
| Iberá / Iguazú | Storms | Storms easing | Mixed |

## Prices checked 6 Dec

Beds: the cheapest on Booking scoring ≥ 9 for 1 adult. The dates are the ones checked, so re-check once the dates settle, and apply the bed rule (location, curtains, price) when writing the guides.

| Stop | Checked for | Place | Total |
|---|---|---|---:|
| Cajón del Maipo (no dorms) | 9 → 12 Dec | Cabaña Pehuen, 9.6 | $120 |
| Olmué | 12 → 13 Dec | Novaqua B&B, 9.6 (location 9.9) | $42 |
| Valparaíso | 13 → 15 Dec | Hostal Licanantay dorm, 9.1 | $15 |
| Vilches (Altos de Lircay) | 15 → 18 Dec | Cabañas La Leona, 9.3 (location 9.6) | $136 |
| Pucón | 12 → 15 Dec | Hostal Treile dorm 9.0 / Hostal Huepil private 9.6 | $29 / $68 |
| Rio (Copacabana) | 15 → 17 Dec | Copacabana Central dorm, 9.2 | $24 |
| Ilha Grande | 17 → 19 Dec | Balaio Hostel dorm, 9.0 (location 9.7) | $38 |
| Uspallata | 15 → 17 Dec | Hostel Espacio Prana 1, 10 (location 10) | $41 |
| Puerto Iguazú | 18 → 19 Dec | Hostel "L0st & Found" dorm, 9.0 | $13 |
| Santiago airport (Pudahuel) | 18 → 19 Dec | Hostal Brisa Serena, 9.1 | $20 |

Flights (Google Flights, one way):

| Route | Date | Fare |
|---|---|---:|
| SCL 05:49 → IGU 08:50, JetSMART nonstop (no overhead-bin bag) | Sat 19 | $127–135 |
| SCL → GIG | 9–15 Dec | $204–270 |
| GIG → IGU, Gol nonstop 09:00 / 20:00 | Sat 19 | $107 |
| SCL → ZCO (Temuco) | mid-Dec | $39–66 |
| ZCO 10:49 → SCL, Sky | Fri 18 | $31 |
| SCL 14:05 → MDZ, Sky | Sat 12 | $64 |
| MDZ → IGR (Puerto Iguazú), Aerolíneas 15:20 → 20:45, 1 stop | Wed 16 | $181 |
| MDZ → IGR, JetSMART 08:49 / Aerolíneas 13:50 → 18:50, 1 stop | Fri 18 | $228 / $262 |
| MDZ → IGU (Foz), 1 stop, overnight | Fri 18 | $315+ |

## Crossing to Argentina (checked 6 Dec)

- **Paso Cristo Redentor:**
  - Open now. Official sources disagree on hours: a 14 Sep notice put it on 24 h summer hours from 16 Sep, while the live status feed shows 09:00–21:00.
  - The official alert log shows no closures in Dec 2025. In 2026 it closed for weather on 18 Oct and 25–28 Oct.
  - Both countries check you together at Los Horcones, on the Argentine side. Queues reach 2½ h on long weekends.
  - Live status: [argentina.gob.ar, Cristo Redentor](https://www.argentina.gob.ar/seguridad/pasosinternacionales/detalle/ruta/29/Sistema-Cristo-Redentor). Chile posts updates on @UPFronterizos.
- **Santiago → Mendoza buses** ([recorrido.cl](https://www.recorrido.cl/es/bus/santiago/mendoza)), 7½–8 h:
  - Andesmar: 6 a day, 07:45–21:30, from CLP 35,000.
  - CATA: 5 a day, from CLP 40,000.
  - Ahumada: 4 a day, from CLP 40,000.
  - Getting off at Uspallata: ≈ (a 2024 forum post says yes).
- **Paso Pehuenche (Talca → Malargüe):** open. CATA Internacional runs once a week: Fri 14:00 from Talca → Malargüe ≈ 20:30 → San Rafael 22:45, ARS 70,000–80,000, from 11 Dec to 31 Mar 2027 (≈ press reports; holiday weeks move the days).
- **Aconcagua park** ([official page](https://sitios.mendoza.gob.ar/energiayambiente/aconcagua/)):
  - Laguna de Horcones: ≈ 2 h return, ARS 15,000.
  - Confluencia day trek: 4–5 h return, ARS 66,000 for foreigners. The season runs from 1 Dec, with day treks until 10 Apr.
  - **Book and pay online. Nothing is sold at the gate.**
  - Andesmar buses from Mendoza Mon–Fri at 05:55, 10:15 and 15:30; back from Horcones at 11:35 and 16:35.
  - Mendoza ↔ Uspallata: ARS 19,400, 2¼ h, 9 a day.
- **Iberá:**
  - Colonia Pellegrini is 120 km from Mercedes.
  - The Iberá Bus timetables disagree: APN says Mon/Wed/Fri 13:00, back 03:30; the municipality says noon Mon–Sat, back 04:00.
  - No bus from Posadas. A 4×4 transfer costs ≈ ARS 350,000 per vehicle, return.
  - December brings highs over 35 °C, storms and mosquitoes.
- **Long buses:**
  - Mendoza → Corrientes: 27–29 h, from ARS 218,000.
  - Mendoza → Posadas ≈ 31 h, Mendoza → Puerto Iguazú 33–40 h. Both 20 de Junio, 09:00 and 21:00, ARS 277,000–291,000.
  - Posadas → Puerto Iguazú: 21 a day, 4½–6 h, ≈ ARS 45,000.
- **Puerto Iguazú → Foz:** Río Uruguay bus hourly, 06:30–20:30 ([timetable](https://www.riouruguaybus.com.ar/horarios)).

## Lonely Planet notes (Libby loans; paraphrased, research ≈ 2019)

- **Cajón del Maipo:**
  - El Morado: enter 08:30–13:00 and be out by 18:00 (Oct–Apr); ≈ 2 h from Baños Morales to a lagoon below the glacier.
  - Refugio Lo Valdés has dorms. Also the Valle de Colina hot springs, and rafting Nov–Mar.
- **Altos de Lircay:** Enladrillado is rated perhaps the best day hike in central Chile; also Laguna del Alto. Buses run from Talca to Vilches Alto several times a day.
- **La Campana:**
  - Darwin's summit trail; it runs Fri–Sun only, with an 08:00–09:00 start.
  - *Epic Hikes* adds the Ocoa palm-forest trail (≈ 15 km, 7 h).
- **Siete Tazas:** the park bus runs only Jan–Feb, so it's out.
- **Pucón:**
  - Avoid February.
  - Huerquehue's Cerro San Sebastián (16 km) and El Cañi (17 km; *Epic Hikes*; enter 08:00–12:00) are the standouts.
  - The Villarrica crater only with a registered operator; the volcano was at EAV 1 on 10 Nov.
- **Brazil:** Serra dos Órgãos is best May–Oct. Paraty room prices double Dec–Feb.
- **Uspallata and Aconcagua:** Puente del Inca is a natural stone bridge stained yellow by sulfur springs. Uspallata is a dry valley on the Santiago road.

## Next

1. The user picks A, A2, B or D.
2. Rewrite `schedule.json` with the new stays. Teresópolis, Rio, Ilha Grande, Paraty and São Paulo move to `optional` (anchor `foz`), unless B is picked. Then run `tools/latam/reschedule.py --apply`.
3. Write a guide per new stop, in the usual format, with beds by the bed rule for the exact dates.
4. Update the itinerary, README, budget forecast and both maps, plus the "In" leg in the Foz guide.

**On another computer:** the Lonely Planet text cache isn't in the repo (copyright). Re-borrow the books and re-cache them with the Libby recipe in [AGENTS.md](../../AGENTS.md). The loans used: *South America* (2019; the Chile, Argentina and Brazil chapters), *Epic Hikes of the Americas*, and *Brazil* (2019).
