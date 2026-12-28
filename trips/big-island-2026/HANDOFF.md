# Big Island trip: where things stand

For an assistant picking this trip up in a new session or on another machine. Last updated on Day 5 (Sun 27 Dec 2026), 9 pm Hawaiʻi time. The two guides are the source of truth; this file only says what is done, what is open and how to carry on. Update it whenever the plan changes.

## Where everything is

- Repo `YellowViking/sabbatical-2026`, branch `big-island-2026`. Trip content stays on this branch; it is not merged to `main` unless the user asks.
- Guides: [`README.md`](README.md) (English) and [`README.zh.md`](README.zh.md) (Chinese). Every change goes into both.
- Rules for all agents: `AGENTS.md`, `.github/copilot-instructions.md` and `recipes/` (changed on `main`, then merged into this branch).
- Day 1 = Wed 23 Dec 2026, Day 15 = Wed 6 Jan 2027. The guides write trip days, never calendar dates.
- Two travellers (YellowViking and Leo-ATP) with a rented 4WD. Beds: the Pāhoa hostel to Day 8 (check-out by 11 am), then the Manago Hotel to Day 15. Flights, beds, car and the manta snorkel (Day 12, 7:20 pm) are all booked.

## Done so far

| Day | What |
|---|---|
| 2 | The Puna coast |
| 3 | The whole national park (go back only if lava shows) |
| 4 | Hilo's falls and market, then sunset and stars at the Mauna Kea visitor station |
| 5 | The whole Hāmākua coast plan (nothing skipped), Big Island Brewhaus in Waimea, sunset from the end of Mauna Loa's road |

## The plan from here

| Day | Plan | Driving |
|---|---|---|
| 6 Mon | Easy day: Paradise Cliffs, Kaūmana Caves, Hilo's gallery, happy hour on Keawe Street in Hilo (3:00 Jackie Rey's for food, 4:00 the Booch Bar / Honoliʻi Brewing for beer; both end at 5; Hale Kanikapila is the optional third, until 6), Wailuku Brew Works on the way home. Leave 10:30. No sea swim: High Surf Advisory on Hilo's shore until midnight | 1 h 43 |
| 7 Tue | Saddle Road forest trails, then Hilo's hula, reef museum and turtles (a swim only if the lifeguards' page no longer rates Hilo's beaches "Extreme"). Leave 7:40; fuel, pack and cook for Day 8 in the evening | 2 h 5 |
| 8 Wed | Move to Kona over the Saddle Road: Puʻu Huluhulu, then the Mauna Kea summit. Leave 6:45, Manago ≈ 2:00. Mauna Loa was Day 5's sunset, so its sunrise is dropped | 3 h 34 |
| 9 Thu | South coast from the Manago; Green Sand Beach only if South Point Road has reopened | 2 h 41, or 3 h 22 |
| 10 Fri | Captain Cook Monument hike | 45 min |
| 11 Sat | The Kohala loop. Leave 6:45 | 4 h 40 |
| 12 Sun | Snorkelling, sunset, manta rays at night | 1 h 30 |
| 13 Mon | The North Kona coast | 2 h 35 |
| 14 Tue | Puʻu Waʻawaʻa cone, coffee farms. Fallback: the Mauna Kea summit at sunset, if Day 8 could not go up | 1 h 35 |
| 15 Wed | Kona market, flight home | |

## Ask the user first

1. **Leo's gas amount.** Its row in "Who paid what" says "amount to come". Fill it in both guides and redo the total, the half and the square-up line (now: Leo-ATP owes YellowViking $129.94).
2. **The car model.** Does it have a low range ("4L")? It matters for the gravel descent from the Mauna Kea summit.

## Still to do, without being asked

- **Lonely Planet's driving tours.** Only "Papaikou to Waipiʻo Valley" (Day 5) has been checked waypoint by waypoint and pinned to LP's roads. Do the same before their days for "South Point" and "Kaʻalaiki Road" (Day 9), "All Kohala Loop" and "A Magical Mountain Road Trip" (Day 11), and the walking tours of Kailua town and Hōlualoa.
- **Google Maps tags for Days 10, 11, 13 and 15** have not been compared with the guide. Days 4 to 9, 12's manta snorkel and 14 match; Day 5's pins are marked done.
- **Picks that rate below 4.5★ and are still in the plan** (swaps offered, no answer yet): Kaʻū Coffee Mill 4.4, Umekes 4.4, Hilo Bay Cafe 4.4, Mauna Loa macadamia centre 4.2, Hong Kong Chop Suey 4.3, Junjira Thai 4.3.

## Check on the day

All of these answer a plain `curl`, with no sign-in.

| What | When | Where |
|---|---|---|
| Kīlauea, episode 59: the warm-up (short lava overflows, alert WATCH) began on 27 Dec at 8:14 pm; USGS expects the lava fountains between 28 Dec and 2 Jan. In episodes 56 to 58 they came 3, 1 and 5 days after the warm-up began, rose to 500–720 ft and lasted about 6 hours | When he asks, each morning and each evening until the fountains have come | `https://volcanoes.usgs.gov/hans-public/api/volcano/newestForVolcano/332010` (`noticeHtml`). Past notices: `POST https://volcanoes.usgs.gov/hans-public/api/search/search` with `{obsAbbr:'hvo',noticeTypeCd:'VAN',volcCd:'hi3',startUnixtime,endUnixtime,searchText:null,preflightTotal:null,pageIndex:0}` → `noticeData`. The guide's Kīlauea section says what each day changes: the go signal is the notice "Episode 59 … began" |
| Mauna Kea summit road and summit weather | Day 7 evening and Day 8 before 6:45 | `https://hilo.hawaii.edu/maunakea/api/1.0/conditions/cfht` (`data.roadStatus`); forecast at `http://mkwc.ifa.hawaii.edu/forecast/mko/` |
| Hourly forecast for any stop | Before changing a day | `https://api.weather.gov/points/<lat>,<lng>`, then its `forecastGridData` (cloud, temperature, wind, rain by the hour) |
| Sea state, before any swim or snorkel | The evening before and the morning of a water day (Days 7, 10, 12, 13) | Surf heights and advisories: `https://api.weather.gov/products/types/SRF/locations/HFO` (the newest product's `productText`). Waves at one spot by the hour, in metres: `https://pae-paha.pacioos.hawaii.edu/erddap/griddap/swan_bigi.json?shgt[(<time>)][(0.0)][(<lat>)][(<lng + 360>)]`. Tides: NOAA station 1617760 (Hilo). Lifeguards' ratings: `https://www.safebeachday.com/county/big-island/` (drawn by script, so it needs a browser). Read on Day 5: Hilo's shore ≈ 9 ft on Day 6, ≈ 7 ft on Day 7 and 6 to 7.6 ft through Day 11; the Kona side 0.5 to 2 ft all week |
| South Point Road (closed since 16 Nov) | Day 8 evening | The source linked in Day 9's row |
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
