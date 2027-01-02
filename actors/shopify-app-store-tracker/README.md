# Shopify App Store Tracker: ratings, reviews, pricing plans and category ranks

**Run it on Apify (no setup, pay per result):** https://apify.com/dealerstealer/shopify-app-store-tracker

**What it does:** give it Shopify App Store app URLs or category pages. It returns one clean row per app: rating, review count, **star breakdown (how many 5★, 4★ … 1★ reviews)**, pricing plans with prices and features, free trial, *Built for Shopify* badge, developer, launch date, languages, integrations, categories and **category rank**.
**Change tracking:** every row says what changed since your last run (rating, review count, reviews gained, pricing, badge, rank). Turn on *Only changed apps* and schedule it daily for a competitor watch list. An app that gets its first review is reported too.
**Price:** **$1.00 per 1,000 apps** ($0.001 per app row) plus Apify's standard actor start charge ($0.00005 per run). Errors, empty results, unchanged apps in only-changed mode and rows whose app page failed (`detailError`) are free.

Data comes from the public, logged-out pages of apps.shopify.com. The actor reads robots.txt first and only opens pages it allows. No login, no proxies.

## Who uses it

- **Shopify app developers:** watch competitors' ratings, review velocity, pricing changes and Built for Shopify badges.
- **Agencies and merchants:** shortlist apps in a category by rating, review count and price.
- **Investors and analysts:** review counts and star breakdowns as a growth signal; launch dates and category ranks.
- **AI agents:** one call returns structured app facts instead of a page of HTML.

## Input

| Field | Type | What it does |
|---|---|---|
| `appUrls` | list | App pages, e.g. `https://apps.shopify.com/judgeme` |
| `appHandles` | list | Just the handle, e.g. `klaviyo-email-marketing` |
| `categoryUrls` | list | Category pages or slugs, e.g. `marketing-and-conversion-social-trust-product-reviews` |
| `maxPagesPerCategory` | number | Category pages to read, 24 apps each (default 1) |
| `includeDetails` | checkbox | On: full app page (plans, star breakdown, languages). Off: faster category-card data. Same price. Does not affect `appUrls` and `appHandles`, their pages are always opened |
| `onlyChanged` | checkbox | Return only apps that changed since the last run with the same `stateKey` |
| `stateKey` | text | Name of the saved state for change tracking (one per watch list) |
| `maxApps` | number | Stop after this many app rows (default 50) |

### Example input

```json
{
  "appUrls": ["https://apps.shopify.com/judgeme"],
  "categoryUrls": ["https://apps.shopify.com/categories/marketing-and-conversion-social-trust-product-reviews/all"],
  "maxPagesPerCategory": 1,
  "maxApps": 25
}
```

## Example output

Real values from the Judge.me page (December 2026), features shortened:

```json
{
  "valid": true,
  "source": "app",
  "handle": "judgeme",
  "url": "https://apps.shopify.com/judgeme",
  "name": "Judge.me Product Reviews App",
  "developer": "Judge.me",
  "developerUrl": "https://apps.shopify.com/partners/judge-me",
  "rating": 5,
  "reviewCount": 51729,
  "ratingBreakdown": { "1": 160, "2": 41, "3": 81, "4": 842, "5": 50605 },
  "pricingSummary": "Free plan available. Free trial available.",
  "currency": "USD",
  "plans": [
    { "name": "Forever Free", "price": "Free", "freeTrial": null, "features": ["Unlimited product and store reviews", "..."] },
    { "name": "Awesome", "price": "$15/month", "freeTrial": "15-day free trial", "features": ["AI (replies, summary, translations)", "..."] }
  ],
  "builtForShopify": true,
  "launchedAt": "2015-06-25",
  "languages": ["English", "Spanish", "French", "..."],
  "worksWith": ["Checkout", "Shopify Flow", "Klaviyo: Email Marketing", "..."],
  "categories": ["marketing-and-conversion-social-trust-product-reviews", "store-design-site-optimization-seo"],
  "isNew": true,
  "changed": true,
  "changes": {},
  "checkedAt": "2026-12-20T09:00:00.000Z"
}
```

On later runs `changes` lists only what moved, in the form `{"reviewCount": {"from": <old>, "to": <new>}, "reviewsGained": <difference>}`; `isNew` is true the first time an app is seen.

Rows from a category also carry `category`, `categoryRank` (organic position, ads not counted), `categoryRanks` (position in every category you asked for where the app was seen, e.g. `{"store-design-site-optimization-seo": 1}`), `sponsored` (the app also ran as an ad there) and `categoryPage`. An app from `appUrls` gets its category fields too when it stands on a category page you asked for. If Shopify's app page fails, the row holds only the category-card data plus `detailError`; it is free, and changes are reported on the next good run.

An app without reviews has `rating: null` and `reviewCount: 0`. A failed app gives a free row like `{"valid": false, "input": "...", "error": "HTTP 404: not found on the Shopify App Store"}`.

## What it costs

| Run | Rows | Cost |
|---|---|---|
| 1 competitor app, daily for a month | 30 | $0.03 |
| Top 24 apps of one category, daily for a month | 720 | $0.72 |
| 10 category pages (240 apps) once | 240 | $0.24 |

With *Only changed apps* on, days without changes cost nothing for those apps.

## Run it by API

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~shopify-app-store-tracker/run-sync-get-dataset-items?token=YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"appUrls":["https://apps.shopify.com/judgeme"]}'
```

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_TOKEN")
run = client.actor("dealerstealer/shopify-app-store-tracker").call(run_input={
    "categoryUrls": ["marketing-and-conversion-social-trust-product-reviews"],
    "onlyChanged": True,
    "stateKey": "reviews-competitors",
})
for app in client.dataset(run.default_dataset_id).iterate_items():
    print(app.get("name"), app.get("rating"), app.get("reviewCount"), app.get("changes"))
```

## Use with AI agents / MCP

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

Add the actor to any MCP client through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/shopify-app-store-tracker
```

Then ask your agent things like "Compare pricing plans of the top 10 Shopify review apps" or "Which apps in the SEO category gained the most reviews this week?". Each row is flat JSON with stable field names, so agents can sort and compare without parsing HTML.

## FAQ

**Are prices always in US dollars?** Shopify shows prices in the currency of the visitor's country. Runs normally see US dollars; `currency` says which one was shown (`null` when the app shows no amount). The same price in another currency is not reported as a change.

**Do I pay twice if the run restarts?** No. If Apify moves the run to another server, apps already in the results are skipped.

**What if the run timeout is too short?** The run stops shortly before the timeout, keeps the rows it has, saves its memory and adds one free row that says so. Raise the timeout or split the list.

**How often can I run it?** As often as you like. For monitoring, a daily schedule with *Only changed apps* is the cheapest setup.

**Why is `rating` sometimes 5 and not 4.96?** The store shows one decimal. Use `ratingBreakdown` for exact counts per star.

**Does it scrape individual reviews?** No. It returns review counts, star breakdown and review growth; it does not collect reviewer data.

**What if Shopify changes the page?** The row comes back with `valid: false` or a `detailError` and is not charged. After 4 failed pages in a row the run stops. Tell us in the Issues tab and we fix it.

## Run from Node.js

Install the client with `npm install apify-client`.

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/shopify-app-store-tracker').call({ appUrls: ['apps.shopify.com/judgeme'], maxApps: 5 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```
