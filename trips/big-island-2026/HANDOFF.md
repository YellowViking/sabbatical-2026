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
| 8 Wed | Move to Kona along the south coast, straight down Hwy 11 with no detour back to Hilo, and all of Kaʻū on the way (he asked "why do we split south side day 8 & 9?, we should aim to get most things done that's further from our next hostel"): Akatsuka orchids 9:00, Punaluʻu 10:05, picnic at Whittington / Honuʻapo Bay 10:45, the Green Sand Beach walk 12:00–3:00, South Point 3:05, Paradise Meadows bee farm 3:45. Leave 8:15, Manago ≈ 5:15. If the walk is skipped (wind, time), it moves to Day 9 | 3 h 19 |
| 9 Thu | Light day: the Kahuku Unit in the morning (leave 8:00, there 9:00, home ≈ 11:15; it is closed Mon–Wed, so it could not join Day 8), then a free afternoon, the Kona week's only spare time. Skipping Kahuku makes it a rest day. Fallback if Day 8 skipped Green Sand Beach: the old Day 9 (leave 7:00, home ≈ 2:30, 2 h 32) | 1 h 50 |
| 10 Fri | Captain Cook Monument hike | 45 min |
| 11 Sat | The Kohala loop. Leave 6:45 | 4 h 40 |
| 12 Sun | Snorkelling, sunset, manta rays at night | 1 h 30 |
| 13 Mon | The North Kona coast | 2 h 35 |
| 14 Tue | Puʻu Waʻawaʻa cone, coffee farms | 1 h 35 |
| 15 Wed | Kona market, flight home | |

## Ask the user first

1. **Leo's gas amounts.** Two rows in "Who paid what" are placeholders: ≈ $30 on the evening of Day 6 and ≈ $25 on Day 7 (the user's guess; "just put a place holder so that he can fill in later"). They stay out of the total. When Leo gives the exact amounts, put "$NN.NN" in those cells in both guides and run `python3 tools/big-island-2026/costs.py`: it redoes the total, the half and the square-up line (now: Leo-ATP owes YellowViking $193.49). The same script adds new shared rows.
2. **Was the Mauna Kea summit really done on Day 7?** If not, put it back: the old plan is in this branch's history (commit `201a748`, Day 8 and Day 14's fallback).

## Still to do, without being asked

- **Lonely Planet's driving tours.** Checked waypoint by waypoint: "Papaikou to Waipiʻo Valley" (Day 5), and on Day 7 "South Point" (the bee farm is on Day 8, Green Sand Beach and South Point on Day 9; its farm stand and the Paliʻokūlani Overlook have no Google Maps listing, so they are not tagged) and "Kaʻalaiki Road" (left out, see the guide's table). Still to do before their days: "All Kohala Loop" and "A Magical Mountain Road Trip" (Day 11), and the walking tours of Kailua town and Hōlualoa.
- **The Kona close-up map** (`img/big-island-kona-map-…`) still shows the manta snorkel on Day 14; it is on Day 12. Redraw it. Give its alt text the days it covers ("Days 10, 12 and 14: …") and the day pages will show it.
- **Google Maps tags for Days 10, 11, 13 and 15** have not been compared with the guide. Days 4 to 9, 12's manta snorkel and 14 match; Day 5's pins are marked done.
- **Picks that rate below 4.5★ and are still in the plan** (swaps offered, no answer yet): Kaʻū Coffee Mill 4.4, Umekes 4.4, Hilo Bay Cafe 4.4, Mauna Loa macadamia centre 4.2, Hong Kong Chop Suey 4.3, Junjira Thai 4.3.

## Check on the day

All of these answer a plain `curl`, with no sign-in.

| What | When | Where |
|---|---|---|
| Kīlauea: episode 59's fountains ran on 28 Dec from 6:15 to 8:15 am (the "began" notice went out at 6:49). The eruption is paused, alert ADVISORY. USGS expects the next episode "in the coming weeks"; the last four pauses lasted 15 to 20 days, so about 12–17 Jan, after the flight home. The plan no longer waits for lava | Once a day, and at once when he forwards an alert email. If a warm-up notice comes, read it every morning before 7: on 28 Dec nobody read the notice until the fountains were over | `https://volcanoes.usgs.gov/hans-public/api/volcano/newestForVolcano/332010` (`noticeHtml`). Past notices: `POST https://volcanoes.usgs.gov/hans-public/api/search/search` with `{obsAbbr:'hvo',noticeTypeCd:'VAN',volcCd:'hi3',startUnixtime,endUnixtime,searchText:null,preflightTotal:null,pageIndex:0}` → `noticeData`. The go signal would be the notice "Episode 60 … began" |
| Hourly forecast for any stop | Before changing a day | `https://api.weather.gov/points/<lat>,<lng>`, then its `forecastGridData` (cloud, temperature, wind, rain by the hour) |
| Sea state, before any swim or snorkel | The evening before and the morning of a water day (Days 10, 12, 13) | Surf heights and advisories: `https://api.weather.gov/products/types/SRF/locations/HFO` (the newest product's `productText`). Waves at one spot by the hour, in metres: `https://pae-paha.pacioos.hawaii.edu/erddap/griddap/swan_bigi.json?shgt[(<time>)][(0.0)][(<lat>)][(<lng + 360>)]`. Tides: NOAA station 1617760 (Hilo). Lifeguards' ratings: `https://www.safebeachday.com/county/big-island/` (drawn by script, so it needs a browser). Read on Day 7: Hilo's east shore 3–5 ft on Day 8 with no advisory, the lifeguards' page still "High Hazard" (down from "Extreme"); the Kona side 1.7 to 2.1 ft |
| South Point Road: closed on 16 Nov, open again (the Green Sand Beach trail has dated AllTrails reviews through 29 Dec) | Day 8 morning, only if in doubt | The newest reviews on the trail's AllTrails page (needs a browser) |
| Is the sun hidden by the mountain at a viewpoint? | Before naming a sunrise or sunset spot | `https://api.open-meteo.com/v1/elevation` along the sun's azimuth. From the end of Mauna Loa's road the slope hides the sun 22 min before sunset |

## How he wants days planned

- Outdoors and free first. Nothing is added below 4.5★ (Google Maps for places and food, AllTrails for trails). Nature stops already in the plan stay; trim food, beer and town stops first.
- Lunch is a picnic on the route, or cheap local food on the way. No sit-down lunches.
- About 4 hours of driving a day at most; 4 h 30 is fine for a scenic loop, 5 h is too much. A loop beats the same road twice, and no backtracking beats an even split between days.
- Every place links to Google Maps, every trail to AllTrails, every day has a 🗺️ route link, and the Days 4 to 9 map is redrawn when a route changes.
- He works in short corrections. Give the trade-off in two lines and apply the change at once, in both guides.
- After every replan, re-sync his Google Maps lists for the days that moved, in the same turn. Sights go to Want to go, food to Restaurants, drinking to Craft beer, walks and hikes to their own lists; the text sits in each item's note as "Big Island · Day N · …".
- Budget's rental terms ban unpaved roads. He knows and has decided; do not repeat the warning.

## What only works on his Mac

- **Google Maps lists** are edited through his signed-in browser on the Mac, with tools kept in a private repo there. From anywhere else, change the guides, then tell him plainly that the Maps tags are not synced and list what has to change.
- **Card charges for shared costs** are read from the card's site in that same browser, after his passkey. Elsewhere, ask him for the amounts.
- **Google drive times** come from the multi-stop directions page of each 🗺️ link. Read the total there; do not add up legs.
- **The Lonely Planet text** is a library loan cached on the Mac, outside the repo. Never copy it into this public repo.

## Keep out of this repo

It is public. No tokens, cookies, card names or sign-in links, and no personal details beyond the two GitHub names already in "Who paid what".
