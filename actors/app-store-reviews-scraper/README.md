# App Store Reviews Scraper: iOS Reviews by Country, Filter by Stars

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
