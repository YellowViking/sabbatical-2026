---
name: google-maps-saved-places
description: >
  Bulk-save Google Maps places into the signed-in user's Saved lists. For this
  user, default target list is **"Want to go"** (not "Saved places") unless they
  ask otherwise. Also supports Favorites / custom lists via Maps' internal web
  endpoint from a logged-in browser session. Use for itinerary sights without
  slow UI click-loops. Prefer createitem batch path. Runs in the signed-in
  agent Chrome (pw.mjs), in background tabs.
---

# Google Maps Saved places (internal web API)

## What this is / when to use it

Google does **not** expose a public "add to Saved places" API for personal
accounts. The Maps web app saves places via:

```
GET https://www.google.com/maps/preview/entitylist/createitem
    ?authuser=0&hl=en&gl=us&pb=...
```

From JavaScript **inside a logged-in `google.com/maps` tab**
(`credentials: "include"`), you can harvest one real save URL, then mutate only
the place fields and batch-save dozens of sights in seconds.

Use this when the user wants to:
- Dump an itinerary's sights into **Saved places** (or another list)
- Avoid per-place UI: search → open → Save → pick list
- Reuse the same path across cities on a trip

> ⚠️ **Undocumented, personal-use only.** Runs against *your* account with
> *your* session cookies. Can break when Maps ships a new build. Rate-limit
> politely (~50–100 ms between calls). Never use on accounts you don't own.

---

## Prerequisites

1. **Logged-in Chrome** with the user's Google account (Maps must show avatar,
   not "Sign in").
2. **Browser automation attached to that session:** the separate agent Chrome that
   `~/.local/share/cdp-tools/pw.mjs` attaches to, in background tabs. Its set-up on each
   machine is in the sabbatical repo's `recipes/browser.md`. Don't attach to the user's
   everyday Chrome unless they ask, and never take focus.
3. Copilot/agent built-in browser tools often open an **unsigned** session —
   do **not** use those for this skill.

[`cdp-check.mjs`](cdp-check.mjs) `<host>` prints the cookie count and the bot-fingerprint
surface a host sees, to confirm the attach carries the session.

> **Newer findings live in the repo's `recipes/google-maps.md`:** whole lists in one call
> (`getlist` with `!4i6000`), 30 notes per `updateitem`, 10 places per `createitem`,
> ⭐ Starred by API (`placeactions/writeaction`), list create / rename / icon, and the
> rate limit that tripped Google's captcha on 7 Dec 2026. Read that file first.

---

## CRITICAL: what is STABLE vs what ROTATES

**STABLE (safe to rely on):**
- Endpoint path: `/maps/preview/entitylist/createitem`
- Success body: starts with `)]}'` then `[]` (or similar empty XSSI-prefixed JSON), HTTP **200**
- Missing/invalid session tail → HTTP **400** HTML error page
- Feature id format in place URLs: `1s0xHEX1:0xHEX2`
- Decimal form in `pb`: `!1y<dec1>!2y<dec2>` where dec = `BigInt("0x"+hex).toString(10)`
- Coords in `pb`: `!3d<lat>!4d<lng>`
- Place name in `pb`: `!3s<url-encoded-name-with-+-for-space>`
- List id appears as `!1s<LIST_ID>` near the start of `pb`
- Built-in list **type labels** in client JS (for reading, not always in createitem):
  - `1` Favorites
  - `2` Want to go
  - `4` Starred places
  - `7` Travel plans
  - Custom lists / **Saved places** use a **list id string** + type code (Saved places observed as `!2e6` with id)

**ROTATES / account-specific (re-harvest every session or when 400s appear):**
- Session tail tokens in `pb` (`!3m6!1s...`, `!2z...`, `!4s...`, `!4m1!2i...`)
- Exact `pb` field ordering / extra flags (`!7e81!28e2`, etc.)
- List id for "Saved places" (**per account** — do not hardcode forever)
- Obfuscated JS action names (`pane.wfvdle53`, etc.)

**Consequence:** always **harvest one live createitem URL** from a real UI save
in the current session, then mutate place fields. Don't invent the session tail.

---

## ⭐ Fast path v2: no UI, no harvesting (verified 2026-10-06)

> ⚠️ **7 Oct 2026, "spotlight" answers:** landmark queries ("Dancing House, Prague") can return a short spotlight response whose *first* feature id is `0x0:0x<cid>`. Saving that gives a broken item (y1 = 0). `resolve()` now prefers the first id with a non-zero high part. Afterwards, check that no saved item has `y1 === '0'`.
> ⚠️ `getList` returns at most 500 items, and Want to go is past 500. A duplicate check against it only covers the first page.

Evaluate [`maps-lists.js`](maps-lists.js) in a signed-in `google.com/maps` tab. It builds every request from scratch:

| Call | Endpoint | Notes |
|---|---|---|
| Read a list | `GET /maps/preview/entitylist/getlist?pb=!1m4!1s<LIST>!2e<TYPE>!3m1!1e1!2e2!3e2!4i500!6m3!1s<kEI>!15i<ms>!28e2!16b1` | Response `[0][4]` = list name, `[0][8]` = items, each `[null,[…,address,[null,null,lat,lng],[y1_signed,y2_signed],"/g/…"],name,…]`. **No XSRF token needed.** 500 items per page; pagination for bigger lists is not worked out yet |
| Add | `GET …/entitylist/createitem?pb=<head><tail>` | head = `!1m6!1s<LIST>!2e<TYPE>!3m1!1e1!3m1!1e9!2m14!2m6!6m2!3d<lat>!4d<lng>!7m2!1y<y1>!2y<y2>!3s<name+>!9m5!1m1!1e1!2m2!1y<y1>!2y<y2>`. **Idempotent** (re-adding is a no-op) |
| Remove | `GET …/entitylist/deleteitem?pb=<same head><tail>` | Removing a place that isn't in the list returns 200 and changes nothing, so it's a safe token probe |
| Resolve a place | `GET /search?tbm=map&q=<name street city>` | First `0x…:0x…` and first `[null,null,lat,lng]` |

**Tail** = `!3m6!1s<kEI>:<n>!2z<base64("1i:2,t:<ms>,e:1,p:<kEI>:<n>")>!4m1!2i<ms>!7e81!28e2!4s<XSRF>`.
- `kEI` is `window.kEI`; `n` and `ms` can be anything.
- **XSRF is per action.** The page HTML holds an ordered array of `AMAbHI…:<ms>` tokens. **Index 8 = createitem, index 6 = deleteitem**; every other token returns HTTP 400. If a build reshuffles them, `probeDeleteToken()` finds the delete token with a no-op remove; for create, re-add something already in the list (that's idempotent).
- A captured tail stays valid across page loads, so harvesting still works as a fallback.

The type codes in `!2e` are list-specific: Want to go `3`, Restaurants `1`, Saved places `6`. Read them off a `getlist` call or a captured request.

Verified with remove → 446 → re-add → 447 on Restaurants (Enklawa).

### Encoding `pb` properly: [`pb.js`](pb.js)

Decode, edit and re-encode `pb` strings instead of using regex. It round-trips captured createitem, deleteitem, getlist and place-URL `data=` strings byte for byte.

```js
const n = PB.decode(pb);              // tree of {f,t,v} / {f,'m',c:[…]}
PB.get(n,[1,1]).v                     // list id      (createitem: 1m → 1s)
PB.set(n,[2,3],'New name')            // place name   (2m → 3s); "!" and "*" are escaped for you
PB.get(n,[2,2,6,3]).v                 // lat          (2m → 2m → 6m → 3d)
PB.encode(n)                          // m-counts recomputed
JSON.stringify(PB.toJSON(n))          // readable dump
```

Prior art (checked 2026-10-06). Google publishes **no official documentation** for this format.
- `david-r-edgar/google-maps-data-parameter-parser`: JS, decode only, last updated 2021, not on npm.
- `MrDebugger/deproto`: Python, `pip install deproto`, actively maintained.
- `serpapi/google-maps-pb-decoder`: Ruby.
- `richardDobron/google-maps-data-parameter-parser`: PHP, parse and build.

**pblite** (positional JSON arrays, as in `getlist` responses) is a different format. Libraries for it include `beeper/libgmessages/pblite` (Go) and `@sv-tools/protoc-gen-ts-pblite`.

Field map:
- **createitem / deleteitem:**
  - `1m{1s list, 2e type, 3m…}`
  - `2m{2m{6m{3d lat, 4d lng}, 7m{1y,2y feature}}, 3s name, 9m{…}}`
  - `3m{1s kEI:n, 2z b64, 4m{2i ms}, 7e 81, 28e 2}` (the tail)
  - `4s` XSRF
- **deleteitem** uses a shorter `1m4{1s,2e,3m{1e1}}` head in the UI. The createitem-style head also works.

## Recipe (fast path)

### Step 0 — Open Maps signed in

```js
// In chrome-devtools MCP / page evaluate:
location.href = 'https://www.google.com/maps';
// Confirm avatar present, no Sign-in link
```

### Step 1 — Harvest a template `createitem` URL

1. Open any real place card (must show **Save**, not a broken empty place).
2. Install an XHR/fetch hook **before** clicking Save.
3. Click **Save** → choose target list (**Saved places** unless user says otherwise).
4. Capture the request URL containing `entitylist/createitem`.

```js
const captured = [];
const xo = XMLHttpRequest.prototype.open;
XMLHttpRequest.prototype.open = function (m, u, ...r) {
  if (String(u).includes('entitylist/createitem')) captured.push(String(u));
  return xo.call(this, m, u, ...r);
};
// …click Save → "Saved places"…
// template = captured[0]  (may be path-only; prefix location.origin if needed)
```

**Example shape (tokens redacted):**
```
/maps/preview/entitylist/createitem?authuser=0&hl=en&gl=us&pb=
  !1m8!1s<LIST_ID>!2e6!3m1!1e1!3m1!1e9!3m1!1e15
  !2m14!2m6!6m2!3d<LAT>!4d<LNG>!7m2!1y<Y1>!2y<Y2>!3s<NAME>
  !9m5!1m1!1e1!2m2!1y<Y1>!2y<Y2>
  !3m6!1s<SESSION>!2z<SESSION>!4m1!2i<N>!7e81!28e2!4s<SESSION>
```

Parse out:
- `LIST_ID` from `!1s...`
- Keep the **entire** `pb` as template (including session tail)

### Step 2 — Resolve each place → `{name, lat, lng, y1, y2}`

**Preferred:** place URL already known:
```
.../place/Name/@LAT,LNG,17z/data=!...!1s0xHEX1:0xHEX2!8m2!3dLAT!4dLNG...
```

```js
function parseFeature(hexPair /* "0xAAA:0xBBB" or "1s0xAAA:0xBBB" */) {
  const m = hexPair.match(/0x([0-9a-fA-F]+):0x([0-9a-fA-F]+)/i);
  return {
    y1: BigInt('0x' + m[1]).toString(10),
    y2: BigInt('0x' + m[2]).toString(10),
  };
}
```

**Search fallback** (from the Maps tab):
```js
async function resolvePlace(query) {
  const url = `https://www.google.com/s?tbm=map&gs_ri=maps&suggest=p&authuser=0&hl=en&gl=us&q=${encodeURIComponent(query)}`;
  const t = await (await fetch(url, { credentials: 'include' })).text();
  const feat = t.match(/0x[0-9a-fA-F]+:0x[0-9a-fA-F]+/);
  const coord = t.match(/\[null,null,(-?\d+\.\d+),(-?\d+\.\d+)\]/);
  // parse feature → y1/y2; coord → lat/lng; name from query or suggest blob
  return { query, lat, lng, ...parseFeature(feat[0]), name };
}
```

If suggest is messy, navigate once to the place UI and read `location.href` + `h1`.

### Step 3 — Mutate template and batch save

```js
function buildCreateItemUrl(templateUrl, { lat, lng, y1, y2, name, listId }) {
  let url = templateUrl;
  // optional: force list id
  if (listId) url = url.replace(/(!1m8!1s)[^!]+/, `$1${listId}`);
  url = url.replace(/!3d-?\d+(?:\.\d+)?!4d-?\d+(?:\.\d+)?/, `!3d${lat}!4d${lng}`);
  url = url.replace(/!1y\d+!2y\d+/g, `!1y${y1}!2y${y2}`);
  url = url.replace(
    /!3s[^!]+!9m5/,
    `!3s${encodeURIComponent(name).replace(/%20/g, '+')}!9m5`
  );
  return url;
}

async function savePlace(templateUrl, place) {
  const url = buildCreateItemUrl(templateUrl, place);
  const res = await fetch(url, {
    credentials: 'include',
    headers: { accept: '*/*', 'x-same-domain': '1' },
  });
  const text = await res.text();
  const ok = res.status === 200 && text.includes(")]}'");
  return { name: place.name, status: res.status, ok, resp: text.slice(0, 80) };
}

// Serial with small delay (safer than huge parallel)
for (const p of places) {
  await savePlace(template, p);
  await new Promise((r) => setTimeout(r, 60));
}
```

**Do not strip the session tail.** A minimal `pb` with only list+coords+feature
returns **400**.

### Step 4 — Verify

UI: left rail **Saved** → open **Saved places** → confirm names + count.

Or search page text:
```js
const t = document.body.innerText;
places.every((p) => t.toLowerCase().includes(p.name.toLowerCase()));
```

---

## Choosing the list

| User intent | What to click when harvesting | Notes |
|---|---|---|
| Default for this user | **Want to go** | Preferred trip list (large); harvest that row |
| Explicit "Saved places" | **Saved places** | Only if user asks |
| Favorites / Starred / custom | That list name | Template's `!1s` becomes that list's id |

**Observed list ids (this account, 2026-07 — re-harvest if stale):**
- Want to go: `VRmowV-NH-2D2_4w7nZiG3xnMt49fg` (`!2e3`)
- Saved places: `14fdX2NB-Kkhll4HZWj2rM2vxYgI3A` (`!2e6`)

**Do not create a new list** unless the user asks. Empty "Untitled list" leftovers
should be deleted if accidentally created.

---

## Small batches / Starred places (observed 2026-09-30)

> **7 Oct 2026, UI recipe that works (Playwright MCP):**
> 1. ~~Foreground the tab first~~ (6 Dec 2026: never take focus). Run through `pw.mjs`, whose background tab has focus emulation, so the place panel settles and clicks work without activating anything.
> 2. Click the place's `button[aria-label=Save|Saved]` (x > 80, i.e. not the left rail).
> 3. The menu rows are `[role=menuitemradio]` with `aria-checked`. Find each row via its leaf text (`Favorites`, `Starred places`) and use `closest('[role=menuitemradio]')`, because the row's innerText has icon glyphs, so `^Favorites` regexes miss.
> 4. Clicking a row saves and **closes the menu**. Reopen it for the next list, then reopen again to verify `aria-checked=true`.

> (Food/drink places go to **Restaurants only**, never Starred, even when the user says "star".)
> **7 Oct 2026, batch-starring script (14 places in ~4 min):** `~/.local/share/cdp-tools/tpl/maps-star.mjs` via `HARD=480000 node ~/.local/share/cdp-tools/pw.mjs` (the runner's default 90 s limit is too short). Resolve each place with `/search?tbm=map&q=<name street city>`, then open **`/maps?ftid=<0x…:0x…>&hl=en`**: a plain `/maps/search/<name street>` URL can land on a generic results list. Click `button[data-value="Save"], button[aria-label^="Save"]`. Read each row's state by its **exact leaf text** (`Starred places`, `Restaurants`) → `closest(row).aria-checked`. ⚠️ **The rows are toggles.** If the state read fails, a "click if unchecked" loop *un*-saves places, so only click when the state is explicitly `false`. Starring fires no replayable request that a `page.on('request')` hook can see, so there was no API path then (since 7 Dec 2026 there is one: `placeactions/writeaction`, see `recipes/google-maps.md`; this UI script is the fallback).

- For 1–5 places the **UI path is faster than harvesting**: open the place, click `button[data-value="Save"]` (NOT the left-rail "Saved" button, which just opens your lists), then click the menu item filtered by the list name, e.g. `[role="menuitemradio"]` with text `Starred places`. Confirm with a button whose text contains `Saved in Starred places`.
- Saving to **Starred places** did **not** fire an `entitylist/createitem` XHR/fetch that the hook could see, so the harvest recipe may not work for Starred. Use the UI path.
- **Vacation-rental cards** (Booking-sourced apartments such as "Ieva's PEARL in Riga heart") have **no Save button**, and some Booking properties have no Maps listing at all. Save the **street address** instead (`/maps/search/<street, city, postcode>` → the address card has Save), and tell the user which address stands for which property.

## Updates (observed 2026-10-06)

- The `/s?tbm=map&suggest=p` resolver now returns **HTTP 500**. Use **`/search?tbm=map&authuser=0&hl=en&gl=us&q=<name + street + city>`** from the Maps tab instead. Its first `0x…:0x…` is the top result's feature id, and the first `[null,null,lat,lng]` is its coordinates. Put the street address in the query to pin the right place. A batch of 19 Białystok places came back 200 OK and matched in spot checks.
- **Hotel cards** have no `button[data-value="Save"]`. The control is a button whose label is `Save`, or `Saved (N)` when the place is already in lists. Click it and read `[role=menuitemcheckbox]` `aria-checked` to see which lists already hold it (Starred places, Favorites, …).
- ⚠️ **Mis-clicks in the save menu.** The menu animates open, and Favorites is its first row. A coordinate click fired too early landed on **Favorites** instead of *Want to go* (Branicki Palace, 2026-10-06). After any UI save:
  1. Wait at least 1.5 s after opening the menu.
  2. Tag the target row by its text and click it.
  3. **Reopen the menu and check each row's `aria-checked`.**
  4. Use the place card's own button (`button[jsaction^="pane.wfvdle"]`, label `Save` / `Saved (N)`), not the left-rail `navigationrail.saved` button.
  Favorites' displayed count updates late, so trust `aria-checked`, not the count.

## Moving places between lists (observed 2026-10-06)

- **Remove** = `GET /maps/preview/entitylist/deleteitem?…&pb=…`. It has the same `pb` layout as `createitem`, so the same place-field mutation works. To move a place, send `createitem` for the new list and `deleteitem` for the old one.
- **Target any list** by rewriting the `!1s<LIST_ID>!2e<TYPE>` pair in a captured template. The templates are list-agnostic otherwise.
- List ids for this account (2026-10-06):
  - Want to go `VRmowV-NH-2D2_4w7nZiG3xnMt49fg` / `!2e3`
  - **Restaurants (shared) `eya0DZB-Ox3M1Em6KkvdIeHM5IhXMw` / `!2e1`**
  - **Food and drink places go in Restaurants, not Want to go** (the user asked for this).
- ⚠️ **Clicking a place card's `Saved` button can quick-save to the last-used list without opening the menu.** This re-added a place to Want to go by itself. Prefer the API path once you have templates. Store captured templates in `localStorage`, because a page reload wipes `window` hooks.
- **The UI shows stale membership right after API calls**, so reload before trusting it.
- **Verify by opening the list itself:** `https://www.google.com/maps/@<lat>,<lng>,14z/data=!4m3!11m2!2s<LIST_ID>!3e3`. Its header shows the live count ("447 places"), and the panel lists recent items.

## Failure modes & fixes

| Symptom | Likely cause | Fix |
|---|---|---|
| HTTP 400 HTML | Session tail missing/expired | Re-harvest createitem from UI |
| HTTP 200 but place missing | Wrong list id / wrong feature id | Verify feature from place URL; re-open Saved places list |
| Save menu only "New list" | Place card empty / no feature | Open a full `/maps/place/...!1s0x...` URL first |
| Suggest has no `0x…:0x…` | Ambiguous query | Add city name; or open place UI once |
| Tools on signed-out Maps | Wrong browser context | Use the agent Chrome (`pw.mjs`), not the built-in unsigned browser |
| `Illegal invocation` on XHR hook | Bad prototype patch | Patch carefully; prefer capturing URL from one UI save only |

---

## Discovery (if endpoint moves)

1. Open DevTools Network on maps.google.com while saving a place.
2. Filter: `createitem`, `entitylist`, `placelist`, `shortlist`.
3. Note method (currently GET), query param name (`pb`), and which fields change
   when saving two different places (those are place fields; the rest is session/list).
4. Optionally search loaded `maps.m.*.js` for `entitylist/createitem`,
   `Saved places`, `Want to go` to confirm list-type enums.

Client JS (observed) builds batchexecute URLs under
`` `${WIZ_global_data.eptZe}data/batchexecute` `` (`eptZe` ≈ `/maps/_/MapsWizUi/`)
for some list operations; **createitem preview** is the fast save path that
worked for bulk add.

---

## Worked example (Copenhagen first days, 2026-07)

Account Saved places list id (snapshot): `14fdX2NB-Kkhll4HZWj2rM2vxYgI3A`

Saved via batch createitem:
- Nyhavn
- Tivoli Gardens
- Rosenborg Castle
- Freetown Christiania
- Louisiana Museum of Modern Art
- Turning Torso (Malmö)
- Lund Cathedral

Count moved **3 → ~9–10**; all names visible under Saved places.

---

## Agent checklist

- [ ] Agent Chrome is up and signed in to Google (`cdp-check.mjs google.com`)
- [ ] User confirmed target list (default **Saved places**)
- [ ] Harvest fresh createitem template this session
- [ ] Resolve feature ids + coords for each place
- [ ] Batch fetch with session tail preserved
- [ ] Verify names in Saved places UI
- [ ] Don't leave accidental Untitled lists
- [ ] Don't print full session tokens into git commits / public logs
