# Recipes: guide content: photos, maps and menus

Site-by-site recipes for [AGENTS.md](../AGENTS.md)'s **API first** rule: endpoint, payload, parsing, gotchas and the tool that runs it. Paths that start with `tpl/` are under `~/.local/share/cdp-tools/` (a private repo). Add a recipe as a new `## ` section, list it in the AGENTS.md index, and commit on `main`.

## Place photos + stop maps for the guides (visual aids)

**Photos:** `GET /maps/preview/place?authuser=0&hl=en&gl=us&pb=!1m14!1s<fid>…` from a maps tab. The captured URL is `~/.local/share/cdp-tools/tpl/maps-place-url.txt`; swap the fid. The response lists ~8–15 `https://lh3.googleusercontent.com/gps-cs-s/…` photos. Append `=w640-h400-p-k-no` (`-p` crops to the exact size; without it a tall photo fills the page). `/search?tbm=map` and the `/maps?ftid=` HTML carry no place photos. For landmarks and generic dishes, the Wikimedia Commons API (`generator=search&gsrnamespace=6&prop=imageinfo&iiurlwidth=480`) gives CC-licensed 500px thumbs; credit them in the guide. Check every photo by eye: render them as one contact sheet (HTML grid → `pw.mjs` screenshot → Read). **Tools (26 Nov):** `~/.local/share/cdp-tools/tpl/guide-places.sh IN OUT` (`[{k,q,near:[lat,lng],r,max}]` → name, fid, coords, a `FAR` flag and up to 8 photo URLs per place, ≈ 1 s each, run in the open maps tab without the pw lock) and `tpl/contact-sheet.mjs` (`IN=… OUT=….png`, via `pw.mjs`). `guide-places.sh` attaches to the everyday Chrome on :9222, so from the agent Chrome take the fids with `tpl/maps-search.sh` and the photos with `tpl/place-photos.mjs` (`IN=<json of [{k,fid,max}]> ./pwlock.sh node pw.mjs tpl/place-photos.mjs`; since 19 Dec 2026). When several agents share Chrome, wrap every `pw.mjs` run in `~/.local/share/cdp-tools/pwlock.sh` (3 slots, waits up to 900 s; since 6 Dec 2026). It replaces the single `lockf -t 900 /tmp/pw.lock`, which was needed only while tabs fought over the foreground. **Maps:** `tools/route-map/stop_map.py` + `stop_map_shot.mjs` (`WAIT=5000`) draw numbered, colour-coded pins (★ pick, yellow backups, blue arrival, orange sights, red food, purple drinks, brown hikes) on a **Google Maps** base and save `guides/img/<stop>-map.jpg`. The base is Google's own embed (`maps.google.com/maps?ll=<centre>&z=<int>&t=m|p&output=embed`) in an iframe, with the pins placed by 256-px Web Mercator at the same zoom. The Static Maps API needs a key and the raw tile servers aren't for direct use, so don't use either. `"base":"esri"` falls back to Esri tiles. tile.openstreetmap.org returns 403 to `file://` pages, and CARTO now needs an API key. GitHub's ```` ```geojson ```` blocks render, but they ignore `marker-color` and cluster the pins, so they're no good as the main map. In GitHub's HTML tables use `<b>`/`<a>`, not markdown

## Day-route maps for a guide (every day's loop drawn on the roads)

`tools/route-map/day_routes_map.py plan.json OUTDIR` (branch big-island-2026). Each day's `via` is routed with OSRM (cached), days sharing a road are drawn as parallel lanes, and stops can carry labels. A `fit` box makes close-ups. Then screenshot with `stop_map_shot.mjs`. Give each day a one-click Google Maps route as well: `https://www.google.com/maps/dir/<lat,lng>/…/data=!4m2!4m1!3e0` (10 points at most)

## Images in GitHub markdown

GitHub's image proxy (camo) **drops images over 5 MB**: wrap them as `https://images.weserv.nl/?url=<host/path>&w=400`. Inside HTML `<table>` cells, markdown `**bold**` doesn't render, so use `<b>`. The blob view caches for a few minutes, so verify via `/blob/<sha>/file.md`

## Google Maps photos by dish topic (Flatbread, Pierogi, Schnitzel…)

`POST /maps/_/MapsWizUi/data/batchexecute?rpcids=hspqX` from a maps tab. Template: `~/.local/share/cdp-tools/tpl/maps-hspqX-place.json`, whose `f.req` starts `[2,null,["<fid>",…,[[null,null,null,"/g/<mid>"]]],…`. Swap in the place's `0x…:0x…` fid and `/g/` id from `/search?tbm=map`. A last element of `[null,1,null,1]` returns the topic list (`"Cg…" id, ved, "Name", [[photo…["https://lh3…"]]]`); `[["<topicId>"],1,null,1]` returns that topic's photos. The `at=` token comes from the capture and is session-bound, so re-capture if you get a 400. Google's topic names are generic ("Sauerbraten" = Targowa's roulade), so check the photo before captioning. The **coordinate-only** hspqX variant (`[3,…,[null,lng,lat],25]`) returns Street View, not dishes

## Dish photos when Maps has no exact match

Order: (1) the restaurant's own menu data (Restaumatic API, Next.js chunks, PDFs); (2) **zjedz.my/<slug>**, a Polish booking site whose SSR page pairs each menu item with an official photo (`storage/images/food/<hash>.webp`; parse in order: image → UPPERCASE name → `NN.00 zł`), found via Google Images; (3) **Google Images** via `fetch('/search?udm=2&q=…')` from a google.com tab, with originals as `["https://…jpg",h,w]` in the HTML. Check every candidate by eye before captioning. If nothing exact turns up, say so in the caption

## Restaurant menus

Prefer the restaurant's own published file: Next.js sites keep the menu in `/_next/static/chunks/*.js` (`title:"…",price:"…"`; Konspira), WordPress sites link a PDF (`wp-content/uploads/…/Menu*.pdf`; Szynkarnia), some post one `menu.jpg` (Targowa). Read PDFs with `pypdf`, not the UI

## Restaumatic restaurant menus (many Polish takeaway sites, "Zamów online")

`curl https://<site>/api/v1/sites/restaurant_menu/<restaurantId>/pl` returns JSON: every item with `name.pl`, a price under `price.values`, and a `photo.url`. Prefix the photo with `https://restaumatic-production.imgix.net` and add `?w=400&h=300&fit=crop`. The restaurant id is in the logo URL `uploads/restaurants/<id>/logo` (Ze Smakiem 288936)

## Multitap tap lists, beers + prices (Poland)

**`curl https://<pub>.ontap.pl/`** works without a browser (the age gate is client-side). City index `ontap.pl/<city>` gives tap counts. Each beer row reads `0.15l: Xzł · 0.3l: Yzł · 0.5l: Zzł`

## Happy hours and craft houses in a region (index, price, cross-check)

The user wants beer deals with a dated price from the place's own page and a review that agrees (Big Island, 29 Dec 2026). Four steps:

1. **Index twice, because each misses places.** The Maps area sweep (`tpl/maps-area-list.mjs`, queries `brewery`, `distillery`, `taproom`, `bar`, `happy hour`, `winery`) finds producers and bars, but not a deli or restaurant whose draw is a beer deal: it missed Poi Dog Deli ($3 craft beers, the best deal in Kailua-Kona). One Google AI Mode prompt (`tpl/ai-mode.mjs`, `LINKS=1`) that asks for "every happy hour with days, hours, the beer price and the source" fills that gap and names local aggregators. In Hawaiʻi, `https://alohacalendar.com/happy-hours/<island>` is a plain `curl` and lists ≈ 30 per island with hours. Both are leads only: AI Mode listed a bar that had since been renamed and rated 4.1.
2. **Status and hours by feature id:** `F_FILE=<[[key,"0x…:0x…"]]> ./pwlock.sh node pw.mjs tpl/maps-place-panel.mjs` (≈ 3 s a place) gives rating, "Permanently closed", category, address, the week's hours with holiday notes, and the website. It is how a guidebook's brewery was found closed for good.
3. **Price on the own site.** `curl` first; Wix and Squarespace sites answer 403, so read those in the agent browser. Look in three places: the page text, the menu PDFs (fetch in the page, `pypdf`, or `sips` a page to PNG and read it), and **graphics**. Kona Brewing shows "Happy hour weekdays 3–5, $2 off pints" only as an inline SVG whose `<title>` says "happy hour $2 off pints" with no days or hours: remove the fixed overlays (age gate, cookie banner) with `page.evaluate`, screenshot the block, and read the picture. A search of the page text for "happy hour" had found nothing, and the place was nearly written up as having none.
4. **Cross-check:** `FID=… KW='happy.hour|\$\d' tpl/maps-reviews-read.mjs` (≈ 20 s a place). Keep a deal when a review from the past year agrees. No posted price, or only a third-party page: leave it out and say so.

Then tag them (bars, taprooms and producers to Craft beer 🍺, sit-down restaurants to Restaurants), with days, hours, prices and the source in the note.
