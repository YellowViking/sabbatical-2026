# Latin America route v7: fly into Santiago (Dec 2026)

Superseded. The current route (South America first, decided 14 Dec 2026) is in [start-mid-january.md](../start-mid-january.md) and the [itinerary](../itinerary.md). The decisions in between: the mountain route (7 Dec), the mainstream route M (8 Dec, [route-v7-options.md](route-v7-options.md)) and the mid-January start (10 Dec). This page is kept as the record; its stops' guides are in [guides/alternatives/](../guides/alternatives/).

Part of the [LatAm itinerary](../itinerary.md). v5's reasoning is in [route-v5-brainstorm.md](route-v5-brainstorm.md); this page records only what changed in Dec 2026 and why. Trip days: Day 1 is the landing day in Santiago.

## What changed

- **Entry:** Alaska award SEA → **Santiago (SCL)** overnight, landing **Day 1 at 09:15** (the user's change). v5 flew into Rio two days earlier.
- **Day 1 → 10, new:**

  | Days | Stop | How you get there |
  |---|---|---|
  | Day 1 → 2 | [Santiago](../guides/santiago.md) (1 night) | lands SCL 09:15 |
  | Day 2 → 3 | [Puerto Natales](../guides/torres-del-paine.md) (1 night) | ✈ LATAM SCL 09:26 → PNT via Puerto Montt, $150 |
  | Day 3 → 6 | **Torres del Paine W trek**, own tent (3 nights) | bus Natales → the park, 06:30–07:15 |
  | Day 6 → 7 | Puerto Natales (1 night) | Grey boat + bus back |
  | Day 7 → 10 | [Santiago](../guides/santiago.md) (3 nights): Cajón del Maipo, Valparaíso | ✈ LATAM PNT 10:24 → SCL nonstop, $213 |
  | Day 10 | ✈ to [Foz do Iguaçu](../guides/alternatives/foz-do-iguacu.md) | JetSMART SCL 05:49 → IGU nonstop, lands 08:50, $127 |

- **From Foz on, nothing moves:** the same calendar dates as v5, so the live checks for Christmas in Montevideo, New Year in Córdoba and Carnaval in Panama still hold. Day numbers are 2 lower (Foz was Day 12, now Day 10; home is Day 92).
- **Dropped:** the Rio–São Paulo corridor (Teresópolis, Rio, Ilha Grande, Paraty, São Paulo). Brazil stays on the route only at Iguaçu. The guides are kept as [alternatives](../alternatives.md).

## Why Santiago, and why Patagonia first

**Award space decided the date.** Alaska's 30k economy (or 60k business) seats to SCL existed only for departures on Day −3 to Day 0; nothing from Day 1 to Day 11 (re-checked with the award calendar). Day 0, the flight now booked, was the latest.

**Weather by region** (share of days with ≥ 1 mm rain, Open-Meteo 2016–25; Titicaca and southern Peru use station normals):

| Region | Dec | Jan | Feb | Mar |
|---|---:|---:|---:|---:|
| Central Chile (Santiago, Valparaíso) | 3 % | 2 % | 4 % | 3 % |
| Atacama + Uyuni | 16 % | 33 % | 37 % | 18 % |
| Chile's lakes (Pucón, Puerto Varas) | 35–39 % | 25–36 % | 25–32 % | 32–39 % |
| Torres del Paine | ≈ 62 % | ≈ 62 % | ≈ 62 % | ≈ 62 % |
| Uruguay | 28 % | 30 % | 35 % | 37 % |
| Rio de Janeiro | 61 % | 67 % | 64 % | 57 % |

- Santiago is dry all summer, so it can go anywhere. Torres del Paine is as wet in every month, so timing can't fix the weather there; what December does fix is **crowds and space**. Chile's holiday peak is January–February, and when checked the W still had pitches for the second week (Chileno was full on Days 2–14).
- The Andes (Atacama, Uyuni, Bolivia) stay where v5 had them, in January, ahead of the February rain peak; Central America stays in February, its driest month.

**The route model** (`tools/route-optimizer/archive/brainstorm_v7.py`, window Day 1 → 93 with a 12-day buffer; score = value of new places − expected wet days − peak-season days − distance):

| Santiago-entry variant | Score | Notes |
|---|---:|---|
| Andes line (Santiago → Córdoba → NW Argentina → Atacama → Bolivia → Peru → Central America) | 7.3 | the model's best |
| + Uruguay and Paraguay | 6.4 | |
| Patagonia first (W trek, then the lakes) | 0.9 | penalised for the 62 % wet days and the 3,000 km detour |
| + the Rio corridor | −3.6 | Rio's rain and the Christmas-holiday peak |

- **v7 is not the model's top line**, on purpose. Rebuilding the route from scratch would have thrown away v5's live-checked holiday plan (Montevideo for Christmas, Córdoba for New Year: big cities with beds), every booked-out check and the Carnaval dates. Instead v7 keeps v5 from Iguaçu and uses the nine free days before Iguaçu for Chile.
- **Those nine days:** the W trek is the one thing in them the model can't value, a bucket-list trek that will be fully booked in January. It costs ≈ $310 on the trek plus ≈ $363 in the two Natales flights. If the weather forecast or the pitches went wrong, the fallbacks were Chile's lakes or two more days in Santiago.
- **JetSMART to Iguaçu** is the only nonstop (Day 10, $127, 3 h); LATAM via São Paulo is $240 and 8 h 50 or more. Flying to Argentina's side (IGR) via Buenos Aires starts at $233.

## Book in this order (as v7 stood; prices checked Dec 2026)

None of this applies to the mountain route; its list is the itinerary's [book-first list](../itinerary.md#book-these-first-they-sell-out-or-need-you).

1. 🛂 **Brazil e-visa** (US$80.90, up to 10 business days; Iguaçu was Day 10).
2. ⛺ **The W campsites**: Las Torres **Central, own-tent pitch** for the first trek night (**1 left** when checked), then Vertice **Paine Grande** own-tent pitches for the next two nights (30 and 12 left). Details and links in the [Torres del Paine guide](../guides/torres-del-paine.md).
3. ✈ **SCL → Puerto Natales** (Day 2) and **Puerto Natales → SCL** (Day 7), LATAM.
4. ✈ **JetSMART SCL → Iguaçu** (Day 10), with the cabin bag added.
5. 🎟️ **Torres del Paine park pass** (CLP 48,500), online at pasesparques.cl.
6. The beds in [Santiago](../guides/santiago.md) and [Puerto Natales](../guides/torres-del-paine.md).

Everything after Iguaçu followed v5's book-first list (in git history).
