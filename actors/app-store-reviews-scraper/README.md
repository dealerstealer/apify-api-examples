# App Store Reviews Scraper: iOS Reviews by Country, Filter by Stars

App Store reviews scraper: app ID or URL → recent or most helpful iOS reviews with rating, title, text, app version, author and date. Many countries in one run, filter low ratings to find pain points. $0.09 per 1,000 reviews.

**Run it on Apify:** https://apify.com/datatools_lab/app-store-reviews-scraper

[![app-store-reviews-scraper actor](https://apify.com/actor-badge?actor=datatools_lab/app-store-reviews-scraper)](https://apify.com/datatools_lab/app-store-reviews-scraper)

**$0.09 per 1,000 reviews · no login, no Apple developer account · press Start and the prefilled app returns its latest reviews in a few seconds.**

**What it does:** give it App Store app URLs or numeric app IDs, get the app's customer reviews: star rating, review title, full text, app version, reviewer nickname, date and helpful votes. Many countries in one run, most recent or most helpful first, and a star filter to pull only 1-2 star complaints.

**What it costs:** **$0.09 per 1,000 reviews** ($0.00009 per review) plus Apify's start fee of $0.00005 per run. Reviews filtered out by `maxRating` are not billed. If a run finds nothing, you get one row with `valid: false` and the reason (billed as one row).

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
| `countries` | array of strings | `["us"]` | Two-letter store codes: `us`, `gb`, `de`, `fr`, `jp`... Reviews are per country store |
| `maxPages` | integer 1-10 | `3` | Up to 50 reviews per page, so up to 500 reviews per app and country |
| `sort` | `recent` or `helpful` | `recent` | Most recent or most helpful first |
| `maxRating` | integer 1-5 | `5` | Set `2` to get only 1-2 star reviews |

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

## How much does it cost to scrape App Store reviews?

You pay $0.00009 per review returned, plus Apify's start fee of $0.00005 per run (256 MB memory). Reviews filtered out by `maxRating` are not billed.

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
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/app-store-reviews-scraper").call(
    run_input={"apps": ["284882215"], "countries": ["us", "gb"], "maxRating": 2}
)
for r in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(r["rating"], r["appVersion"], r["title"])
```

## Use with AI agents / MCP
Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:
`https://mcp.apify.com/?actors=datatools_lab/app-store-reviews-scraper`
Typical prompt: "Get the last 200 one- and two-star reviews of app 284882215 in the US and group the complaints by topic." Fields are stable (`rating`, `text`, `appVersion`, `date`), so the agent can filter by version or date without extra parsing.

## Pricing
- $0.09 per 1,000 reviews ($0.00009 each)
- Apify start fee: $0.00005 per run
- Reviews above `maxRating`: skipped, free
- A run with no results: one `valid: false` row explaining why

## Limits and notes
- Apple's feed gives up to 10 pages of 50 reviews (500) per app, country and sort order. Use several countries and both sort orders to get more.
- Only written reviews are in the feed; star-only ratings are not.
- Errors per app and country are saved to the key-value store record `ERRORS`.

## FAQ
**Where do I find the app ID?** It is the number after `id` in the App Store link, e.g. `id284882215`.
**Google Play reviews?** Not in this actor; it covers the Apple App Store only.
**Do I need an Apple developer account?** No, any public app works.
**Can I get only negative reviews?** Yes, set `maxRating: 2` to get 1-2 star reviews only (the rest are skipped for free).
**How many reviews per app?** Apple's feed gives up to 500 per app, country and sort order; add countries or use both sort orders for more.
**Can AI agents use it?** Yes, through the Apify MCP server; rows have stable fields for sentiment and topic grouping.

## More tools from us
- [Google News Scraper & Monitor (only new articles)](https://apify.com/datatools_lab/google-news-monitor) – $1.50 per 1,000 articles
- [Google, YouTube & Amazon Autocomplete keywords](https://apify.com/datatools_lab/keyword-suggest-expander) – $0.30 per 1,000
- [Shopify Products Scraper](https://apify.com/datatools_lab/shopify-store-products-scraper) – $0.40 per 1,000 products
- [Substack New Posts Monitor](https://apify.com/datatools_lab/hacker-news-monitor)
- [Telegram Channel Scraper](https://apify.com/datatools_lab/bluesky-posts-monitor)
