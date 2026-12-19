# Substack Scraper: New Posts Monitor (only new posts, full text of free posts)

Run it on Apify: **https://apify.com/datatools_lab/hacker-news-monitor** · $0.30 per 1,000 posts · no login, no proxy

Substack scraper built for monitoring. Give it a list of newsletters (Substack names, `name.substack.com` or custom domains) and each run returns **only the posts you have not seen yet** as clean JSON: title, subtitle, author, date, link, free/paid flag, word count, reading time and the full text of free posts as plain text. It reads each newsletter's public RSS feed - no login, no API key, no proxy - and respects the site's robots.txt.

**Price: $0.30 per 1,000 posts ($0.0003 per post).** Posts already returned in an earlier run, newsletters that are not found and errors are free.

## What you can use it for
- Daily or hourly digest of new posts from the newsletters you follow (Slack, email, Notion, Airtable)
- Competitor and industry tracking: who published what, how long, free or paid
- Fresh long-form text for AI summaries, RAG and research agents
- Content calendars and posting-cadence analysis across many newsletters

## Why this one
- **Only-new mode is the default.** Schedule it and pay only for posts published since the previous run - not for the same archive again and again.
- **One flat price**, text included. No extra charge for the post text.
- **Ready-to-use fields:** `isPaid`, `wordCount`, `readingMinutes`, `textIsFull` are computed for you.

## Input
| Field | Notes |
|---|---|
| `publications` | Newsletters to watch (required): `astralcodexten`, `name.substack.com`, `https://www.lennysnewsletter.com` |
| `onlyNew` | Default `true`: the first run returns the latest posts and remembers them; later runs return only posts not returned before |
| `maxPostsPerPublication` | Default 20 (the public feed holds about the 20 latest posts) |
| `sinceDays` | Only posts from the last N days; `0` = no limit |
| `includeContent` | Default `true`: add the post body as plain text |
| `freeOnly` | Skip posts marked as paid |
| `failIfEmpty` | Mark the run as failed when no post was returned (for tests and alerts) |

Example input:
```json
{ "publications": ["https://www.lennysnewsletter.com", "https://newsletter.pragmaticengineer.com"], "onlyNew": true, "sinceDays": 7 }
```

## Output
One row per post (values below show the shape):
```json
{
  "publication": "www.lennysnewsletter.com",
  "publicationTitle": "Lenny's Newsletter",
  "id": "https://www.lennysnewsletter.com/p/example-post",
  "slug": "example-post",
  "title": "Example post title",
  "subtitle": "One-line summary of the post",
  "url": "https://www.lennysnewsletter.com/p/example-post",
  "author": "Author Name",
  "publishedAt": "2026-12-14T13:03:11.000Z",
  "type": "newsletter",
  "isPaid": false,
  "wordCount": 2150,
  "readingMinutes": 9,
  "reactions": null,
  "comments": null,
  "coverImage": "https://substackcdn.com/image/example.jpg",
  "audioUrl": null,
  "text": "Full plain text of the post...",
  "textIsFull": true,
  "source": "rss",
  "isNew": true
}
```
- `isPaid` is `true` when the post is for paid subscribers; then `text` holds only the public preview and `textIsFull` is `false`. This actor never reads content behind the paywall.
- `reactions`, `comments` and an exact `wordCount` are filled only when the newsletter's public archive endpoint answers (`source` is then `rss+archive`); otherwise they are `null` and `wordCount` is counted from the text.
- `isNew` is `null` on the first run for a newsletter (the baseline), `true` on later runs.
- Rows with `valid: false` explain a free error, for example a site that is not a Substack newsletter.

## How only-new mode works
The links of returned posts are kept per newsletter in the named key-value store `substack-monitor-seen-v2` in your Apify account. Schedule the actor (hourly or daily) and every run returns - and charges for - only posts that appeared since the previous run. The feed holds about the 20 latest posts, so for very active newsletters run it at least daily. Set `onlyNew` to `false` to get the latest posts every time.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~hacker-news-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"publications":["https://www.lennysnewsletter.com"],"onlyNew":false,"maxPostsPerPublication":5}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/hacker-news-monitor").call(run_input={"publications": ["https://www.lennysnewsletter.com"], "onlyNew": False, "maxPostsPerPublication": 5})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["publishedAt"], item["title"], item["url"])
```

```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/hacker-news-monitor').call({ publications: ['https://www.lennysnewsletter.com'], onlyNew: false, maxPostsPerPublication: 5 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach((p) => console.log(p.publishedAt, p.title, p.url));
```

## Who uses it
Newsletter readers who want one daily digest, marketers and analysts tracking competitors' newsletters, and builders feeding fresh long-form text to AI summarizers and RAG pipelines.

## Use with AI agents / MCP
Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`, actor `datatools_lab/hacker-news-monitor`). Tool hint for the agent: "Call this to get the latest or only-new posts of Substack newsletters. Input: `publications` (newsletter names or URLs), `onlyNew`, `sinceDays`. Returns one JSON item per post with title, author, date, link, isPaid, wordCount and plain text of free posts."

## Pricing
Note: the pricing card on Apify names the event "Hacker News post" (the page was a Hacker News monitor before); it is charged once per Substack post returned.

$0.0003 per post returned ($0.30 per 1,000), plus Apify's standard start event ($0.00005 per run). Already-seen posts in only-new mode, newsletters that are not found or blocked, and errors are free. Set a maximum charge per run in Apify to cap spending.

## Limits, honestly
- Latest posts only (about 20 per newsletter, what the public feed holds). It is a monitor, not a full-archive downloader.
- Paid posts: title, date, link and the public preview only.
- No comments, Notes or subscriber counts.
