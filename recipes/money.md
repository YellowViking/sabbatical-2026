# Recipes: money: statements, card offers, past bookings, shopping

Site-by-site recipes for [AGENTS.md](../AGENTS.md)'s **API first** rule: endpoint, payload, parsing, gotchas and the tool that runs it. Paths that start with `tpl/` are under `~/.local/share/cdp-tools/` (a private repo). Add a recipe as a new `## ` section, list it in the AGENTS.md index, and commit on `main`.

## Chase statement CSV (any date range, incl. CLOSED statement cycles the JSON API can't reach)

From a signed-in `secure.chase.com` tab: (1) `POST /svc/rl/accounts/secure/v1/csrf/token/list` with headers `x-jpmc-csrf-token: NONE`, `x-jpmc-channel: id=C30` → `{csrfToken}` (401 without the `NONE` header; found in Chase's own JS, module `getCsrfToken`). (2) `GET /svc/rr/accounts/secure/gateway/credit-card/transactions/inquiry-maintenance/digital-transaction-activity/v1/transaction-activities?account-activity-download-type-code=CSV&digital-account-identifier=<id>&start-date=YYYYMMDD&end-date=YYYYMMDD&csrftoken=<t>&submit=Submit&eligibility-indicator=true` (same token also as the header). ≤1,000 rows per call. Tool: `skills/card-expense-sync/chase-csv.js`. The download page's `mds-select` dropdown resists clicks and keys, so don't drive the UI

## Chase Offers (card-linked cash back, per card)

From a signed-in `secure.chase.com` dashboard tab: `GET /svc/gw/mkt/secure/gateway/ccb/marketing/offer-management/digital-customer-targeted-offers/v3/customer-offers?offer-count=&offerStatusNameList=NEW,ACTIVATED,SERVED&source-application-system-name=CHASE_WEB&source-request-component-name=OFFERS_HUB_CAROUSELS&is-include-summary=true` (headers `x-jpmc-csrf-token: NONE`, `x-jpmc-channel: id=C30`, `x-jpmc-client-request-id: <uuid>`) → `customerOffers[0].offers[]` (`merchantDetails.merchantName`, `offerDetails.offerOptions[].{offerAmount,maximumRewardOfferAmount,offerRewardTypeCode}`, `offerStatusName` NEW/ACTIVATED, `offerDisplayDetails.rewardDescriptionText` = terms). ⚠️ **Each card has its own offers** and the API returns only the card selected in the hub: query parameters don't switch it. Load `#/dashboard/merchantOffers/offer-hub?accountId=<id>` and reload, then read that response; card ids are in `digitalProfileAccounts[]`. On 11 Dec 2026 the Viator 8% (max $10) offer was on the Amazon Visa only. Activation = the tile's "Add Offer" button

## Agoda past bookings (dates, city, phase)

`POST /api/en-us/mmbc/v2/GetBookingsList` from an agoda.com tab needs the page's own headers (`CR-Currency-Id`, `AG-Language-Id`, `AG-Language-Locale`, `X-Requested-With`, `Request-Id`, `Content-type`) and a body `token`, so capture one request with CDP `Network.requestWillBeSent` while loading `/account/bookings.html`, then replay with `bookingPhase:'Completed'` (`'Past'` gives 403). Body also has `pageSize:40, productTypes:['Hotel',…], sortBy:'BookingStartDate'`. The list has no prices; pay-at-property stays show up only as the hotel's own card charge

## Hostelworld bookings

Own bookings: `GET https://prod.apigee.hostelworld.com/legacy-hwapi-service/2.2/users/<userId>/bookings/?application=web&state=past|future|cancelled&page=1&per-page=50&sort=-arrivalDate`. (`booking-service/v2/bookings/?state=PAST|FUTURE|CANCELLED&type=EXTERNAL` holds only third-party ones and is usually empty.) Headers: `Authorization: Bearer <cookie hw_access_token>` (NOT `localStorage.token`, a stale 2023 JWT) and `api-key: <__NUXT__.config.public.APIGEE_KEY>`. CORS-blocked from the page, so use **curl**. The access token lives ~5 min, so read the cookie right before calling (the user must be signed in). The userId is in the trips page's own request URLs. Hostelworld charges the deposit on the BOOKING date, not the stay date

## Google Shopping product panel (all sellers' prices, reviews; price insights when Google has them)

From a google.com tab, load `/search?udm=28&hl=en&gl=us&q=<product>`. The organic cards carry `data-cid` (catalog), `data-gid`, `data-pid`, `data-oid`. Opening one card fires `GET /async/oapv?…&async=…oapvfc:<token>…`, whose body holds every offer as micros (`400000000,"USD"` = $400), seller links, "Usually $X" seller labels, reviews and Reddit snippets. To trigger it without clicking UI, dispatch a click event on the card's `[jsname=QS8Cxb]` child and read the response with `page.on('response')` (≈ 5 s per product; the script wasn't kept, so rebuild it from this recipe). The module list includes `PriceInsights`, but on 1 Dec 2026 it was empty for all five rain jackets checked (no 3-month chart for apparel), so don't promise a price history there
