# Shopify App Store Tracker: ratings, reviews, pricing plans and category ranks

**Run it on Apify (no setup, pay per result):** https://apify.com/dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword

> The Apify store address keeps an older slug (`federal-register-watch-new-us-rules-notices-by-keyword`) from a previous version of this actor. It is the Shopify App Store Tracker; the slug does not change what it does.

**What it does:** give it Shopify App Store app URLs or category pages. It returns one clean row per app: rating, review count, **star breakdown (how many 5★, 4★ … 1★ reviews)**, pricing plans with prices and features, free trial, *Built for Shopify* badge, developer, launch date, languages, integrations, categories and **category rank**.
**Change tracking:** every row says what changed since your last run (rating, review count, reviews gained, pricing, badge, rank). Turn on *Only changed apps* and schedule it daily for a competitor watch list.
**Price:** **$1.00 per 1,000 apps** ($0.001 per app row) plus Apify's standard actor start charge ($0.00005 per run). Errors, empty results and unchanged apps in only-changed mode are free. On the pricing card the per-row event still carries its older title "New document delivered"; it is charged once per app row.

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
| `includeDetails` | checkbox | On: full app page (plans, star breakdown, languages). Off: faster category-card data. Same price |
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

Rows from a category also carry `category`, `categoryRank` (organic position, ads not counted), `sponsored` and `categoryPage`. A failed app gives a free row like `{"valid": false, "input": "...", "error": "HTTP 404: not found on the Shopify App Store"}`.

## What it costs

| Run | Rows | Cost |
|---|---|---|
| 1 competitor app, daily for a month | 30 | $0.03 |
| Top 24 apps of one category, daily for a month | 720 | $0.72 |
| 10 category pages (240 apps) once | 240 | $0.24 |

With *Only changed apps* on, days without changes cost nothing for those apps.

## Run it by API

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~federal-register-watch-new-us-rules-notices-by-keyword/run-sync-get-dataset-items?token=YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"appUrls":["https://apps.shopify.com/judgeme"]}'
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_TOKEN")
run = client.actor("dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword").call(run_input={
    "categoryUrls": ["marketing-and-conversion-social-trust-product-reviews"],
    "onlyChanged": True,
    "stateKey": "reviews-competitors",
})
for app in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(app.get("name"), app.get("rating"), app.get("reviewCount"), app.get("changes"))
```

### Node.js

```bash
npm install apify-client
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword').call({
  "appUrls": ["https://apps.shopify.com/judgeme"],
  "categoryUrls": ["https://apps.shopify.com/categories/marketing-and-conversion-social-trust-product-reviews/all"],
  "maxPagesPerCategory": 1,
  "maxApps": 25
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP

Add the actor to any MCP client through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/federal-register-watch-new-us-rules-notices-by-keyword
```

Then ask your agent things like "Compare pricing plans of the top 10 Shopify review apps" or "Which apps in the SEO category gained the most reviews this week?". Each row is flat JSON with stable field names, so agents can sort and compare without parsing HTML.

## FAQ

**How often can I run it?** As often as you like. For monitoring, a daily schedule with *Only changed apps* is the cheapest setup.

**Why is `rating` sometimes 5 and not 4.96?** The store shows one decimal. Use `ratingBreakdown` for exact counts per star.

**Does it scrape individual reviews?** No. It returns review counts, star breakdown and review growth; it does not collect reviewer data.

**What if Shopify changes the page?** The row comes back with `valid: false` or a `detailError` and is not charged. Tell us in the Issues tab and we fix it.
