# Agent instructions: travel-planning repo

This repo holds trip logs, city guides and research for long, solo, budget, train-first trips, plus the automation that plans them. **It isn't a software app: the markdown is the product.** Read [`AGENTS.md`](../AGENTS.md) too, for the API-first browser rules, the index of site recipes in [`recipes/`](../recipes/) and the traveller's preferences.

## Layout

| Path | What it is |
|---|---|
| [`README.md`](../README.md) | Landing page and index. Keep it in sync whenever a trip, guide or research note is added or renamed |
| `trips/<trip>/README.md` | One trip: route table, how it was planned, lessons. A finished trip records **what happened**; a trip being planned records the current plan |
| `trips/<trip>/guides/<place>.md` | One city or region guide per file (food, drinks, sights, hikes, getting around, where to sleep, money) |
| `trips/<trip>/guides/alternatives/`, `trips/<trip>/history/` | Guides for optional and dropped stops, and the write-ups of earlier routes. Move a guide to `alternatives/` when its stop leaves the route, so `guides/` holds only the stops on it |
| [`research/`](../research/) | Reusable notes not tied to one place: packing, points, visas, long-stay bases, hiking routes |
| [`recipes/`](../recipes/) | Site-by-site recipes (endpoint, payload, parsing, tool), one file per topic. `AGENTS.md` has the index; read only the file you need |
| [`skills/`](../skills/) | Playwright/CDP how-tos and scripts (Maps lists, AI Mode research, Sheets, card expense sync) |
| [`tools/`](../tools/) | Trip tools: route optimiser, route and stop maps, and each trip's reschedule and weather scripts (`tools/<trip>/`) |

`AGENTS.md`, `recipes/`, `skills/`, `tools/` and this file are shared by every trip branch: change them on `main` and merge `main` into the trip branch (`AGENTS.md` → Shared files change on `main`). The OpenRouter cost monitor that used to sit in this folder is its own repo, [or-cost-monitor](https://github.com/YellowViking/or-cost-monitor).

## Rules for trip files

- **One source of truth per trip:** `trips/<trip>/README.md`. Detail lives in the guides; the trip README summarises and links. Don't keep a parallel plan in chat-only notes, and don't add new root-level status files (no RESUME, next-bookings or similar).
- **Trip days, never calendar dates (user, 7 Dec 2026: "don't write absolute dates anywhere so that I can shift days and share the guides easily").** In plans, guides, the itinerary, route notes and Google Maps list notes, write "Day 8" or "Day 13 → 17" only. Real dates live in exactly two places, both maintained by the trip's reschedule tool (e.g. `tools/latam/reschedule.py`): its `schedule.json` (`start`, `fixed_events`) and the dates inside booking-link URLs.
  - No weekday labels on plan days. Write a weekday rule as a rule ("closed on Mondays", "summit trail Fri–Sun only"); the reschedule tool lists the lines to re-check after a shift.
  - Holidays and festivals by name and trip day only ("🎄 Christmas Eve, Day 15"); their dates are in `fixed_events`.
  - Price freshness: a plain ✅ in the text and one "Prices last checked: <month year>" line under each guide's header, not "✅ 6 Dec" on every line.
- **While a trip is live,** booked/pending markers are fine in the trip README. **When it ends,** rewrite the README as the record of what happened and make the guides timeless. Remove "today / tomorrow / pending / unbooked / last checked" lines. Prices stay, with the month and year they were seen.
- **New guide checklist:**
  1. Create `trips/<trip>/guides/<place>.md`.
  2. Link it from the trip README's route table and from the root `README.md` guide index.
  3. Check that no link dangles.
- **Guide sections, in order:** title + how many nights it deserves → getting around (arrive/leave, local transit app) → sights (free first; mark paid ones and say why they're worth it) → hikes/nature (AllTrails rating + review count, trailhead transport) → food (locals' price vs tourist price) → drinks (craft beer, cheap bars, wine) → where to sleep → money savers. Use Google Maps place links.
- **Vetting beds:**
  - **Location first:** Booking location score **≥ 9.2** is a hard floor (9.4+ preferred); see `AGENTS.md` → The traveller.
  - **No taxi needed:** prefer beds a walk or one public bus from the arrival terminal; taxis are a fallback only (`AGENTS.md` → The traveller).
  - Verify on at least two primary sources: Google Maps (≳4.0★ with its review count) and Booking (≳8.0 with its count), plus Hostelworld for hostels. Read the full score spread and recent 1–3★ reviews (noise, dirt, bugs).
  - Compare **checkout totals including city tax and coupons** across Booking, Agoda, Hostelworld and the property's **own booking engine**.
  - Never pick a bed on an AI summary alone.
- **Public repo:** no booking references, PNRs, check-in codes, card or personal-spending data, cookies, tokens or captured request bodies. Raw research dumps and screenshots stay out of the repo (keep them under `~/.local/share/`).

## Writing style: short and scannable

User, 19 Dec 2026, on the LatAm itinerary and guides: "reduce the verbosity and increase readability". The reader is on the road with a phone. Every line tells him what to do, when, where and what it costs.

- **Say each fact once.** A price, a timetable or a bed's details live in one section; other sections name the thing and link to it. The bed is not described again in the header, the Book table, *Getting here* and *Where to sleep*.
- **Lead with the action.** Give a reason only when it changes what he does, in one clause ("closed on Mondays", "the first bus fills: be there by 08:00").
- **Leave the research out.** No reading dates on lines ("on 19 Dec"), no price history ("was $256 four days earlier"), no "the plan until…", no source lists in brackets, no counts of reviews read, no quotes of the user. Certainty is ✅ / ≈ / 🟡 and nothing more. Git history is the research record.
- **Leave out what he won't act on.** Rejected options, properties not chosen and fallbacks to fallbacks go, or into one collapsed `<details>` list with a line each. Keep an alternative only when it is a live choice, with its price and what it trades.
- **Short cells, short sentences.** A table cell holds a line or two (about 150 characters of visible text). A sentence has one idea and at most one bracket. No paragraph inside a table.
- **Day rows are steps.** A day stays a table row, `| **Day N** (Fri) | … |`, because the reschedule tool rewrites that form. Inside the cell, one step per `<br>` line: go (bus, stop, time, fare), do, back (the last bus in bold), evening. Weather swaps go in a short list under the table.
- **One link per place per section.** A place's Maps link at its first mention in a day row, table row, card or bullet list, not at every mention. Walk-time route links (🚶 9 min) once, in the map legend or the card.
- **Beds.** One table row per bed: unit, location score, total for the stay, the channel and which price it is ("in the app", "on a phone"), the computer price beside it, the dated link. Under it, at most four short bullets on the pick: why it, who stays there (one line of figures), what he gives up, check-in. Taxes in one line.
- **Collapse reference material** he rarely needs (map legends, "how to read these tables", a car fallback, the not-chosen list) in `<details>`.
- **Keep the facts.** Every price, time, booking link, AllTrails link, photo, map and the *Hiking alone* table stays. Cut words, not facts he needs on the day. The itinerary carries the plan, one line per stop and per leg; the detail is in the guide.

## Live web research / booking automation

Start from an API, not from clicks (see `AGENTS.md`). The default browser path is Playwright over CDP (`~/.local/share/cdp-tools/pw.mjs`) in the separate agent Chrome, in background tabs (`AGENTS.md` → Browser automation). Use Google AI Mode (`skills/google-ai-mode-research/`) and Google Maps' Ask Maps (`recipes/google-maps.md`) only for leads, and confirm facts on official sites.
- **Flights:** scan every practical gateway for both cash and award fares. Rank on onward cost and time, self-transfer risk, backtracking and season before live-confirming the finalist.
- Follow the repo's Maps, AI Mode and Sheets skills before inventing a new browser workflow. Stop any booking flow before passenger or payment details unless the traveller says to go ahead.
