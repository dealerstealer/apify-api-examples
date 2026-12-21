# Google News Scraper & Monitor: Keyword Alerts, Only New Articles

Google News scraper: keywords → news articles with headline, source, link and publish time, in any language or country. Run it on a schedule and get only articles you have not seen before. Uses the public Google News RSS, no browser. $1.50 per 1,000 articles.

**Run it on Apify:** https://apify.com/datatools_lab/google-news-monitor

[![google-news-monitor actor](https://apify.com/actor-badge?actor=datatools_lab/google-news-monitor)](https://apify.com/datatools_lab/google-news-monitor)

**$1.50 per 1,000 articles · no start fee beyond Apify's $0.00005 · no login, no API key, no browser · press Start and the prefilled keyword returns the latest articles in a few seconds.**

**What it does:** give it keywords, get Google News articles that match them: headline, news outlet, outlet website, article link and publish time, for any language and country. Run it on a schedule with `onlyNew: true` and it returns **only articles you have not received before**, so it works as a news alert feed.

**What it costs:** **$1.50 per 1,000 articles** ($0.0015 per article) plus Apify's start fee of $0.00005 per run. Articles already returned in earlier runs (only-new mode) are skipped and not billed. If a run finds nothing at all, you get one row with `valid: false` and the reason (billed as one row).

**Source:** the public Google News RSS search feed. No login, no API key, no browser, no proxy.

## Who uses it
- PR and brand teams: alerts when a company, product or person is in the news
- Investors and analysts: news on tickers, competitors and sectors, every hour
- Newsletter and content teams: a daily digest of new articles on a topic
- AI agents: fresh, deduplicated news as JSON for summaries and research

## Input
| Field | Type | Default | Notes |
|---|---|---|---|
| `queries` | array of strings | required | Google News searches, up to 100. Quotes and `OR` work: `"Tesla" recall`, `openai OR anthropic` |
| `when` | `1h`, `1d`, `7d`, `30d` | `1d` | Only articles from this time window |
| `onlyNew` | boolean | `false` | Skip articles returned in earlier runs (per keyword, language and country) |
| `language` | string | `en-US` | Google News language, e.g. `en-US`, `en-GB`, `de`, `fr`, `es-419`, `pt-BR` |
| `country` | string | `US` | Google News edition, e.g. `US`, `GB`, `DE`, `IN`, `MX` |

## Example input
```json
{
  "queries": ["\"Tesla\" recall", "electric vehicle tariffs"],
  "when": "1d",
  "onlyNew": true,
  "language": "en-US",
  "country": "US"
}
```

## Example output
One row per article:
```json
{
  "valid": true,
  "query": "\"Tesla\" recall",
  "title": "Tesla recalls Cybertrucks over loose trim panel",
  "source": "Reuters",
  "sourceUrl": "https://www.reuters.com",
  "link": "https://news.google.com/rss/articles/CBMi...",
  "publishedAt": "2026-12-15T14:03:00.000Z",
  "guid": "CBMi..."
}
```
`link` is the Google News link; it redirects to the article on the outlet's site. Google News RSS gives about 100 articles per query; for more, split a broad query into narrower ones.

## How to run it on a schedule (news alerts)
1. Save your input as a task.
2. Add an Apify schedule, e.g. every hour with `when: "1h"` or every morning with `when: "1d"`.
3. Set `onlyNew: true`. Each run returns only new articles, and you pay only for those.
4. Connect the run to Slack, email, Google Sheets or a webhook with Apify integrations.

## How much does it cost to scrape Google News?

You pay $0.0015 per article returned, plus Apify's start fee of $0.00005 per run (256 MB memory). With `onlyNew: true`, articles you already received are skipped and not billed.

| Example run | Articles | Cost |
|---|---|---|
| Quick test (prefilled keyword, last 24 h) | ~30 | about $0.05 |
| One keyword checked hourly for a month (only new) | ~600 | about $0.90 |
| 100 keywords, one week back | ~10,000 | about $15 |

## API: curl
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~google-news-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["\"Tesla\" recall"],"when":"1d","onlyNew":false}'
```

## API: Python
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/google-news-monitor").call(
    run_input={"queries": ["\"Tesla\" recall"], "when": "1d", "onlyNew": False}
)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["publishedAt"], item["source"], item["title"])
```

## Use with AI agents / MCP
Add this actor to Claude, Cursor or any MCP client through the Apify MCP server:
`https://mcp.apify.com/?actors=datatools_lab/google-news-monitor`
The agent passes keywords and gets clean JSON back. Rows have stable fields (`title`, `source`, `publishedAt`, `link`), so the agent can summarize, filter by outlet or sort by time without extra parsing. Typical prompt: "Get today's news about our competitors and summarize what changed."

## Pricing
- $1.50 per 1,000 articles ($0.0015 each)
- Apify start fee: $0.00005 per run
- Already-seen articles in only-new mode: free
- A run with no results: one `valid: false` row explaining why

## Limits and notes
- Google News shows up to about 100 articles per search; this actor does not page beyond what the feed returns.
- Article text is not included, only headline, outlet, link and time. Open the link for the full article.
- Errors per keyword are saved to the key-value store record `ERRORS`.

## FAQ
**Do I need a Google account or API key?** No.
**Which languages work?** Any language Google News supports; set `language` and `country` together, e.g. `de` + `DE`.
**How do I get only new articles each day?** Set `onlyNew: true` and run the same task on a schedule.
**Is the first run empty if I turn on onlyNew?** No. The first run returns everything in the time window; later runs return only articles that are new since the previous run.
**Can I get the full article text?** No, this actor returns headline, outlet, link and time. Pipe the links into a Markdown/text extractor if you need the body.
**How many articles per keyword?** Up to about 100 per search (a Google News limit); split a broad keyword into narrower ones for more.

## More tools from us
- [App Store Reviews Scraper](https://apify.com/datatools_lab/app-store-reviews-scraper) – $0.09 per 1,000 reviews
- [Google, YouTube & Amazon Autocomplete keywords](https://apify.com/datatools_lab/keyword-suggest-expander) – $0.30 per 1,000
- [Shopify Products Scraper](https://apify.com/datatools_lab/shopify-store-products-scraper) – $0.40 per 1,000 products
- [Substack New Posts Monitor](https://apify.com/datatools_lab/hacker-news-monitor)
- [Telegram Channel Scraper](https://apify.com/datatools_lab/bluesky-posts-monitor)
