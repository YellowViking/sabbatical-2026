# Big Island trip: where things stand

For an assistant picking this trip up in a new session or on another machine. Last updated on Day 7 (Tue 29 Dec 2026), 6:30 pm Hawaiʻi time. The two guides are the source of truth; this file only says what is done, what is open and how to carry on. Update it whenever the plan changes.

## Where everything is

- Repo `YellowViking/sabbatical-2026`, branch `big-island-2026`. Trip content stays on this branch; it is not merged to `main` unless the user asks.
- Guides: [`README.md`](README.md) (English) and [`README.zh.md`](README.zh.md) (Chinese). Every change goes into both.
- [`days/`](days/README.md) holds one page per day in each language, for his phone (he asked: "split the guides by days so that on my phone i dont have to keep rendering the whole md"). The pages are generated from the two guides: never edit them. After every edit to a guide, run `python3 tools/split_days.py README.md README.zh.md` in this folder and commit `days/` in the same commit. `tools/guide_lint.py` fails when they are stale.
- Rules for all agents: `AGENTS.md`, `.github/copilot-instructions.md` and `recipes/` (changed on `main`, then merged into this branch).
- Day 1 = Wed 23 Dec 2026, Day 15 = Wed 6 Jan 2027. The guides write trip days, never calendar dates.
- Two travellers (YellowViking and Leo-ATP) with a rented 4WD. Beds: the Pāhoa hostel to Day 8 (check-out by 11 am), then the Manago Hotel to Day 15. Flights, beds, car and the manta snorkel (Day 12, 7:20 pm) are all booked.

## Done so far

| Day | What |
|---|---|
| 2 | The Puna coast |
| 3 | The whole national park. Episode 59's lava fountains ran on Day 6 from 6:15 to 8:15 am and the eruption is paused, so there is no going back |
| 4 | Hilo's falls and market, then sunset and stars at the Mauna Kea visitor station |
| 5 | The whole Hāmākua coast plan (nothing skipped), Big Island Brewhaus in Waimea, sunset from the end of Mauna Loa's road |
| 6 | Planned: the easy day and happy hour on Keawe Street in Hilo. He has not said what was done |
| 7 | Sunrise from the end of Mauna Loa's road, then "everything on saddle rd" (his words). Taken to mean the two forest trails, Puʻu Huluhulu and the Mauna Kea summit; he has not confirmed the summit by name. He also saw the noon hula in Hilo ("we went to hilo today to see hula already"). Hilo's reef museum and turtle swim were not mentioned and are left out: no day goes back to Hilo |

## The plan from here

| Day | Plan | Driving |
|---|---|---|
| 8 Wed | Move to Kona along the south coast, straight down Hwy 11, with Kaʻū seen on the way: leave 9:00, Akatsuka orchids 9:45, Punaluʻu 10:50, picnic at Whittington / Honuʻapo Bay 11:35, South Point 12:50, Paradise Meadows bee farm 1:35, the Manago ≈ 3:00. Optional on the way: Hoʻokena Beach (+27 min); Big Island Meadery first (opens 10:00: leave 9:40, the Manago ≈ 4:10); the Theatery's happy hour 4:30–6, 7 min north of the Manago. The Green Sand Beach walk (4.6★) is below his bar: kept only as an early-start option (leave 7:15, car park 10:35, the Manago ≈ 3:50, 3 h 19) | 3 h 17 |
| 9 Thu | One loop north with no road driven twice: leave 6:45, Puʻu Waʻawaʻa cone 7:30–11:30, north on Hwy 190 and down Waikoloa Road, Kīholo overlook 12:05, Kua Bay 12:30 (swim, picnic; gate locks 5 pm that day), turtles at Honokōhau Beach from the harbour 2:35, Poi Dog Deli 3:30 ($3 craft beers 3–5, on the way home), home ≈ 4:40. Can swap with Day 13 | 2 h 25 |
| 10 Fri | Captain Cook Monument hike | 45 min |
| 11 Sat | The Kohala loop, out on Hwy 190 and home along the coast: leave 6:15, Waimea market 7:30, Pololū 8:55, Fresh Off the Grid 10:35, Hāwī, Puʻukoholā 12:15, picnic at Spencer 1:00, Hāpuna 2:00, malasadas 3:35, Island Hopper Taproom 3:50 (happy hour to 5:00), Kalāhuipuaʻa fishponds 4:35, home ≈ 6:20 | 3 h 59 |
| 12 Sun | Green market, Two Step, Kahaluʻu, tacos on Aliʻi Drive (Shaka Tacoz, Sundays 10–5), sunset at Magic Sands, manta rays at 7:20 pm (arrive by 6:40). No run up to Kailua-Kona | 1 h 15 |
| 13 Mon | Spare day: a water day lost to surf, Day 9's loop if swapped, or a beach near home, with a beer in Kailua-Kona (happy hours 3–5); the evening is kept for a manta re-ride | — |
| 14 Tue | Living History Farm 10:00, Greenwell tour 11:30, Hōlualoa galleries 1:00, Kailua-Kona pier walk 2:00, optional first beer 3:10 (Da Shark Shack or Poi Dog Deli), dinner 4:00 in Kona Brewing's happy hour (weekdays 3–5, $2 off pints; Ola Brew has none), optional sunset at Old Kona Airport | 1 h 05 |
| 15 Wed | Huliheʻe Palace at 10, Pau Hana Poke, Kona Sea Salt, Wawaloli, flight home | 1 h |

## Ask the user first

1. **Leo's gas amounts.** Three rows in "Who paid what" are placeholders: ≈ $30 on the evening of Day 6 and ≈ $25 on Day 7 (the user's guess; "just put a place holder so that he can fill in later"), and ≈ $67 on Day 9 (his figure: 14 gallons at Costco Kona's price that day, $4.759 for regular on Costco's own page). They stay out of the total. When Leo gives the exact amounts, put "$NN.NN" in those cells in both guides and run `python3 tools/big-island-2026/costs.py`: it redoes the total, the half and the square-up line (now: Leo-ATP owes YellowViking $254.52). The same script adds new shared rows.
2. **Was the Mauna Kea summit really done on Day 7?** If not, put it back: the old plan is in this branch's history (commit `201a748`, Day 8 and Day 14's fallback).

## Still to do, without being asked

- **Card charges.** His card sites were read on Day 9 (tools and sign-in steps: `recipes/money.md`), and every charge he has called shared is in "Who paid what". Three rows were still pending when recorded, and a pending amount can change when it posts (one Day 7 row rose by $1 with the tip): Day 8's ChoiceMART groceries and dinner at the Manago, and Day 9's KTA groceries. Re-read them once they post. Never record a charge as shared on a guess: show him the island charges that are not counted yet and ask (his words: "ask me if charges arent clear"); what he leaves unticked is his own and is not raised again. Money one of them hands the other for that person's own cost is a row whose "Paid by" reads "Leo-ATP → YellowViking": it is owed back in full.
- **Lonely Planet's driving tours.** Checked waypoint by waypoint: "Papaikou to Waipiʻo Valley" (Day 5), and on Day 7 "South Point" (the bee farm and South Point are on Day 8, Green Sand Beach is only an option there; its farm stand and the Paliʻokūlani Overlook have no Google Maps listing, so they are not tagged) and "Kaʻalaiki Road" (left out, see the guide's table). Still to do before their days: "All Kohala Loop" and "A Magical Mountain Road Trip" (Day 11), and the walking tours of Kailua town and Hōlualoa.
- **Maps** (redrawn 29 Dec): Days 4–9, Days 9–15 and the close-up of Days 10, 12, 14 and 15; the old whole-island overview is gone. Their plan files are scratch (`/tmp/bi/map9/plan.json`, `/tmp/bi/mapk/wide.json` and `close.json`): if they are lost, rebuild a plan from the day rows' 🗺️ route links (`tools/route-map/day_routes_map.py`; `"pad": 10` keeps the closer zoom).
- **Google Maps tags** match the guide for Days 8 to 15 (58 notes rewritten and read back on 29 Dec, 19:25): moved stops carry their new day and time, and stops dropped by the bars say "left out" with the rating.
- **Happy hours and craft houses** (he asked on 29 Dec that all be tagged): the guide's beer table (in "Food near the Manago") lists every one on the Kona side with its price, and 11 places were added to his lists and read back on 29 Dec, 20:57. Craft beer: Island Hopper Taproom, Poi Dog Deli, Da Shark Shack, 12th Hawaii Distiller, Big Island Meadery, Islander Sake Brewery, Ola Distillery, Kvasir's Mead. Restaurants: Theatery, Jackie Rey's Kona, Seafood Bar and Grill. Kona Brewing's and Ola Brew's notes carry the prices. Bars, taprooms and producers go to Craft beer; sit-down restaurants with a happy hour go to Restaurants. Not tagged: anything below 4.5★, and happy hours with no posted price.
- **Picks that rate below 4.5★ and are still in the guide**, all on days already done: Hilo Bay Cafe 4.4, the Mauna Loa macadamia centre 4.2.

## Check on the day

All of these answer a plain `curl`, with no sign-in.

| What | When | Where |
|---|---|---|
| Kīlauea: episode 59's fountains ran on 28 Dec from 6:15 to 8:15 am (the "began" notice went out at 6:49). The eruption is paused, alert ADVISORY. USGS expects the next episode "in the coming weeks"; the last four pauses lasted 15 to 20 days, so about 12–17 Jan, after the flight home. The plan no longer waits for lava | Once a day, and at once when he forwards an alert email. If a warm-up notice comes, read it every morning before 7: on 28 Dec nobody read the notice until the fountains were over | `https://volcanoes.usgs.gov/hans-public/api/volcano/newestForVolcano/332010` (`noticeHtml`). Past notices: `POST https://volcanoes.usgs.gov/hans-public/api/search/search` with `{obsAbbr:'hvo',noticeTypeCd:'VAN',volcCd:'hi3',startUnixtime,endUnixtime,searchText:null,preflightTotal:null,pageIndex:0}` → `noticeData`. The go signal would be the notice "Episode 60 … began" |
| Hourly forecast for any stop | Before changing a day | `https://api.weather.gov/points/<lat>,<lng>`, then its `forecastGridData` (cloud, temperature, wind, rain by the hour) |
| Sea state, before any swim or snorkel | The evening before and the morning of a water day (Days 9, 10, 11, 12) | Surf heights and advisories: `https://api.weather.gov/products/types/SRF/locations/HFO` (the newest product's `productText`). Waves at one spot by the hour, in metres: `https://pae-paha.pacioos.hawaii.edu/erddap/griddap/swan_bigi.json?shgt[(<time>)][(0.0)][(<lat>)][(<lng + 360>)]`. Tides: NOAA station 1617760 (Hilo). Lifeguards' ratings: `https://www.safebeachday.com/county/big-island/` (drawn by script, so it needs a browser). Read on Day 7: Hilo's east shore 3–5 ft on Day 8 with no advisory, the lifeguards' page still "High Hazard" (down from "Extreme"); the Kona side 1.7 to 2.1 ft |
| South Point Road: closed on 16 Nov, open again (the Green Sand Beach trail has dated AllTrails reviews through 29 Dec) | Day 8 morning, only if in doubt | The newest reviews on the trail's AllTrails page (needs a browser) |
| Is the sun hidden by the mountain at a viewpoint? | Before naming a sunrise or sunset spot | `https://api.open-meteo.com/v1/elevation` along the sun's azimuth. From the end of Mauna Loa's road the slope hides the sun 22 min before sunset |

## How he wants days planned

- Outdoors and free first. **His bars (29 Dec: "we can ignore reveiws < 4.5 locations all trails should be 4.7 imo"): a place needs 4.5★ on Google Maps, a trail 4.7★ on AllTrails; below that it is left out, even a famous one** (Green Sand Beach, the Kahuku Unit, Kīholo's shore walk, Makalawena, Puakō, Lapakahi). On the Kona, Kohala and Kaʻū side only five trails pass: Pololū 4.8, Captain Cook Monument, Puʻu Waʻawaʻa, the Kalāhuipuaʻa fishponds loop and the Place of Refuge loop (all 4.7). Ratings in batch: `tpl/maps-ratings.mjs` and `tpl/alltrails-bbox.mjs` in cdp-tools.
- Lunch is a picnic on the route, or cheap local food on the way. No sit-down lunches.
- About 4 hours of driving a day at most; 4 h 30 is fine for a scenic loop, 5 h is too much. A loop beats the same road twice, and no backtracking beats an even split between days.
- Every place links to Google Maps, every trail to AllTrails, every day has a 🗺️ route link, and the Days 4 to 9 map is redrawn when a route changes.
- He works in short corrections. Give the trade-off in two lines and apply the change at once, in both guides.
- After every replan, re-sync his Google Maps lists for the days that moved, in the same turn. Sights go to Want to go, food to Restaurants, drinking to Craft beer, walks and hikes to their own lists; the text sits in each item's note as "Big Island · Day N · …". A happy hour needs its price and items from the place's own page, plus a recent review that agrees; beer deals come first.
- Budget's rental terms ban unpaved roads. He knows and has decided; do not repeat the warning.

## What only works on his Mac

- **Google Maps lists** are edited through his signed-in browser on the Mac, with tools kept in a private repo there. From anywhere else, change the guides, then tell him plainly that the Maps tags are not synced and list what has to change.
- **Card charges for shared costs** are read from the card's site in that same browser, after his passkey. Elsewhere, ask him for the amounts.
- **Google drive times** come from the multi-stop directions page of each 🗺️ link. Read the total there; do not add up legs.
- **The Lonely Planet text** is a library loan cached on the Mac, outside the repo. Never copy it into this public repo.

## Keep out of this repo

It is public. No tokens, cookies, card names or sign-in links, and no personal details beyond the two GitHub names already in "Who paid what".
