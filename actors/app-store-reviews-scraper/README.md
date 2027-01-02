# App Store Reviews Scraper & Monitor: iOS Reviews by Country

**Run it on Apify:** https://apify.com/datatools_lab/app-store-reviews-scraper

[![app-store-reviews-scraper actor](https://apify.com/actor-badge?actor=datatools_lab/app-store-reviews-scraper)](https://apify.com/datatools_lab/app-store-reviews-scraper)

**$0.09 per 1,000 reviews · no login, no Apple developer account · only-new mode for daily monitoring · press Start and the prefilled app returns its latest reviews in a few seconds.**

**What it does:** give it App Store app URLs or numeric app IDs, get the app's customer reviews: star rating, review title, full text, app version, reviewer nickname, date and helpful votes. Many countries in one run, filters by stars, date and keywords, and an only-new mode that returns each review once, so a daily schedule costs almost nothing.

**What it costs:** **$0.09 per 1,000 reviews** ($0.00009 per review) plus Apify's start fee of $0.00005 per run. Reviews left out by `maxRating`, `reviewsSince`, `keywords` or `onlyNew` are not billed. If a run finds nothing, no review is billed: the dataset stays empty and the reason is in the run status and the `ERRORS` record.

**Source:** Apple's official public customer-reviews feed. No login, no API key, no browser, no proxy.

## Who uses it
- App developers and product managers: find bugs and pain points after each release
- ASO and marketing teams: compare ratings and complaints across countries
- Competitor research: what users dislike about rival apps
- AI agents: review text as clean JSON for sentiment analysis and summaries

## Input
| Field | Type | Default | Notes |
|---|---|---|---|
| `apps` | array of strings | required | App Store URLs (`https://apps.apple.com/us/app/id284882215`) or numeric IDs (`284882215`), up to 100 |
| `countries` | array of strings | store in the link, else `us` | Two-letter store codes: `us`, `gb`, `de`, `fr`, `jp`... Names like `Germany` or `UK` also work; unknown countries are skipped. Reviews are per country store |
| `maxPages` | integer 1-10 | `3` | Up to 50 reviews per page, so up to 500 reviews per app and country |
| `sort` | `recent` or `helpful` | `recent` | Most recent or most helpful first |
| `maxRating` | integer 1-5 | `5` | Set `2` to get only 1-2 star reviews |
| `reviewsSince` | string | – | Only reviews from this date on: `2026-12-01` or a period such as `7 days`, `24 hours`, `2 weeks` |
| `keywords` | array of strings | – | Only reviews with one of these words in the title or text. Whole words; `crash*` also finds crashes and crashing. The words found are in `matchedKeywords` |
| `onlyNew` | boolean | `false` | Return only reviews that earlier runs of the same monitor have not returned |
| `monitorName` | string | `default` | Name of the memory for `onlyNew`. Use one name per schedule |

## Example input
```json
{
  "apps": ["https://apps.apple.com/us/app/id284882215"],
  "countries": ["us", "gb"],
  "maxPages": 2,
  "sort": "recent",
  "maxRating": 2
}
```

## Example output
One row per review:
```json
{
  "valid": true,
  "appId": "284882215",
  "country": "us",
  "reviewId": "11893456789",
  "rating": 1,
  "title": "Keeps logging me out",
  "text": "Since the last update the app logs me out every time I open it...",
  "appVersion": "512.0.0",
  "author": "nickname123",
  "date": "2026-12-14T09:12:44-07:00",
  "voteSum": 0,
  "voteCount": 0
}
```

## Monitor new reviews every day
Save this input as a task and put it on a daily or hourly schedule:
```json
{
  "apps": ["284882215", "324684580"],
  "countries": ["us", "gb"],
  "maxPages": 10,
  "maxRating": 2,
  "onlyNew": true,
  "monitorName": "bad-reviews"
}
```
The first run returns the current 1-2 star reviews, the next runs only the new ones. If your cost limit stops a run, the reviews that were not returned come in the next run. Changing `maxRating`, `keywords` or `sort` starts a fresh memory.

**Measured on 25 December 2026:** 2 apps in 2 countries with 10 pages each gave 2,000 of 2,000 possible reviews in 27 seconds. The same input again with `onlyNew` took 3 seconds and returned 0 rows, because nothing was new.

## Free summary: is the bad-review rate really rising?

Every run also saves a free summary to the key-value store record `SUMMARY_BY_VERSION` (shown in the Output tab). It counts **all** reviews the run read, before the star, keyword and only-new filters, so you get the denominator in the same run:

```json
[{
  "appId": "284882215", "country": "us", "maxRating": 2,
  "reviewsSeen": 150, "matchedCount": 41, "matchedShare": 0.2733,
  "ratings": {"1": 30, "2": 11, "3": 9, "4": 20, "5": 80},
  "byVersion": {
    "512.0.0": {"seen": 90, "matched": 32, "matchedShare": 0.3556, "avgRating": 3.1},
    "511.1.0": {"seen": 60, "matched": 9, "matchedShare": 0.15, "avgRating": 4.2}
  }
}]
```

Use `matchedShare` per version to see whether a release really made reviews worse, not only whether there are more of them. The summary is not billed: you pay only for the review rows. It covers the reviews the run read (up to 50 per page and `maxPages` pages, newest or most helpful first), not the app's whole history.

Get it by API: `https://api.apify.com/v2/key-value-stores/<storeId>/records/SUMMARY_BY_VERSION` (the store id is in the run details).

## How much does it cost to scrape App Store reviews?

You pay $0.00009 per review returned, plus Apify's start fee of $0.00005 per run (256 MB memory). Reviews left out by a filter are not billed.

| Example run | Reviews | Cost |
|---|---|---|
| Quick test (prefilled app, 3 pages) | 150 | about $0.014 |
| One app, 500 reviews in 5 countries | 2,500 | about $0.23 |
| 20 competitor apps, US + UK | 20,000 | about $1.80 |

## API: curl
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~app-store-reviews-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apps":["284882215"],"countries":["us"],"maxPages":1}'
```

## API: Python
```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/app-store-reviews-scraper").call(
    run_input={"apps": ["284882215"], "countries": ["us", "gb"], "maxRating": 2}
)
for r in client.dataset(run.default_dataset_id).iterate_items():
    print(r["rating"], r["appVersion"], r["title"])
```

## API: Node.js
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/app-store-reviews-scraper').call({ apps: ['284882215'], countries: ['us'], maxRating: 2, onlyNew: true, monitorName: 'bad-reviews' });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const r of items) console.log(r.rating, r.appVersion, r.title);
```

## Use with AI agents / MCP
Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:
`https://mcp.apify.com/?actors=datatools_lab/app-store-reviews-scraper`
Typical prompt: "Get the last 200 one- and two-star reviews of app 284882215 in the US and group the complaints by topic." Fields are stable (`rating`, `text`, `appVersion`, `date`), so the agent can filter by version or date without extra parsing.

## Pricing
- $0.09 per 1,000 reviews ($0.00009 each)
- Apify start fee: $0.00005 per run
- Reviews left out by `maxRating`, `reviewsSince`, `keywords` or `onlyNew`: free
- A run with no results, a wrong app ID or an unknown country: no review charge; the reason is in the run status

## Limits and notes
- Apple's feed gives up to 10 pages of 50 reviews (500) per app, country and sort order. Use several countries and both sort orders to get more.
- Apple often answers with an empty list even for apps with thousands of reviews (about 3 of 4 requests in our test). This Actor asks each page again up to 20 times. If a list still ends early, the run status says for which app and page.
- The feed is not live: on 25 December 2026 the newest reviews in it were about 1.5 days old.
- With `onlyNew` an app that gets more than `maxPages` × 50 reviews between two runs can lose some: raise `maxPages` to 10 or run more often.
- Only written reviews are in the feed; star-only ratings are not.
- Errors per app and country are saved to the key-value store record `ERRORS`.

## FAQ
**Where do I find the app ID?** It is the number after `id` in the App Store link, e.g. `id284882215`.
**Google Play reviews?** Not in this actor; it covers the Apple App Store only.
**Do I need an Apple developer account?** No, any public app works.
**Can I get only negative reviews?** Yes, set `maxRating: 2` to get 1-2 star reviews only (the rest are skipped for free).
**Can I get only new reviews?** Yes, switch on `onlyNew` and schedule the run.
**How many reviews per app?** Apple's feed gives up to 500 per app, country and sort order; add countries or use both sort orders for more.
**Can AI agents use it?** Yes, through the Apify MCP server; rows have stable fields for sentiment and topic grouping.

## More tools from us
- [Google News Scraper & Monitor (only new articles)](https://apify.com/datatools_lab/google-news-monitor) – $1.50 per 1,000 articles
- [Google, YouTube & Amazon Autocomplete keywords](https://apify.com/datatools_lab/keyword-suggest-expander) – $0.30 per 1,000
- [Shopify Products Scraper](https://apify.com/datatools_lab/shopify-store-products-scraper) – $0.40 per 1,000 products
