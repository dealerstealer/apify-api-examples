# Hacker News Scraper & Keyword Monitor API (only new posts)

Search Hacker News stories, Show HN, Ask HN and comments by keyword and get clean JSON. Only-new mode for scheduled alerts. Official public HN search API, no login.

**Run it on Apify:** https://apify.com/datatools_lab/hacker-news-monitor

**Price:** $0.30 per 1,000 posts ($0.0003 each). Errors and empty results are free.

## Who uses it
- Founders and marketers: brand, product and competitor mentions on Hacker News
- Launch tracking (Show HN) and hiring or market research (Ask HN)
- Feeds for Slack, email digests or LLM summaries
- AI agents that need fresh Hacker News posts on a topic

## Input
| Field | Notes |
|---|---|
| `queries` | Search terms (quotes work). Empty = all new posts. Up to 50 |
| `type` | `story`, `comment`, `show_hn`, `ask_hn` or `all` (default `story`) |
| `sort` | `date` (newest first, default) or `relevance` |
| `sinceHours` | Only posts from the last N hours (default 24, 0 = any time) |
| `minPoints` | Skip stories below this score |
| `maxItemsPerQuery` | Upper limit per keyword (default 200, max 1,000) |
| `onlyNew` | Default `true`: skip posts already returned in earlier runs |

## Examples
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~hacker-news-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries":["openai"],"type":"story","sinceHours":24,"onlyNew":false,"maxItemsPerQuery":20}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/hacker-news-monitor").call(run_input={'queries': ['openai'], 'type': 'story', 'sinceHours': 24, 'onlyNew': False, 'maxItemsPerQuery': 20})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/hacker-news-monitor').call({"queries": ["openai"], "type": "story", "sinceHours": 24, "onlyNew": false, "maxItemsPerQuery": 20});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Output
```json
{
  "query": "openai",
  "id": "42000001",
  "type": "story",
  "title": "Example story title about OpenAI",
  "url": "https://example.com/article",
  "hnUrl": "https://news.ycombinator.com/item?id=42000001",
  "author": "someuser",
  "points": 312,
  "comments": 148,
  "text": null,
  "storyId": null,
  "createdAt": "2026-12-14T09:15:00Z"
}
```
The values above illustrate the shape. `text` is filled for comments and Ask HN posts (up to 2,000 characters); `storyId` is the parent story of a comment. A row with `valid: false` explains a free error.
