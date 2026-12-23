# Telegram Channel Scraper API (public posts, views, media) - $0.50 / 1,000 posts

> The Apify address keeps an older slug (`bluesky-posts-monitor`); the actor is the Telegram channel scraper described here.

Scrape public Telegram channel posts without login, phone number or bot token. Only-new mode for monitoring.

**Run it on Apify:** https://apify.com/datatools_lab/bluesky-posts-monitor


**Give public Telegram channel usernames or t.me links → get their posts as clean JSON: text, date, views, photo and video URLs, links, forwarded-from, channel title and subscriber count. Only-new mode returns just the posts you have not seen yet. No login, no API key, no phone number, no bot token.**

**Price: $0.50 per 1,000 posts** ($0.0005 per post). Error rows, private or missing channels and "no new posts" rows are free. Apify adds its standard platform start charge ($0.00005 per run).

| | This actor | Typical alternatives |
|---|---|---|
| Price per 1,000 posts | **$0.50** | $0.39 – $0.87 + $0.005 per run |
| Only-new mode for monitoring | **Yes, built in** (`onlyNew`) | You track post IDs yourself |
| Free rows for errors and "no new posts" | **Yes** | Varies |

## Who uses it
- **Brand, crypto and news monitoring**: schedule every hour with `onlyNew: true` and send new posts to Slack, email or a webhook.
- **Content and competitor research**: export a channel's posts with views to CSV or Excel and see what performs.
- **AI agents and RAG pipelines**: feed fresh channel posts to an LLM for summaries, signals or alerts.

## How it works
It reads the same public web preview (`t.me/s/<channel>`) anyone can open in a browser, newest posts first, page by page. It checks t.me's robots.txt before each run and never logs in.

## Input
| Field | Type | Notes |
|---|---|---|
| `channels` | list | Usernames or links: `telegram`, `@durov`, `https://t.me/telegram` (required, up to 100) |
| `maxPostsPerChannel` | number | Newest first. Default 20, up to 2,000 |
| `sinceDate` | text | Optional `YYYY-MM-DD`; stops at older posts |
| `onlyNew` | checkbox | Return only posts newer than the last run (state kept in your named key-value store `telegram-posts-last-seen`) |
| `failIfEmpty` | checkbox | Fail the run instead of returning a free error row |

Example input:
```json
{ "channels": ["telegram", "@durov"], "maxPostsPerChannel": 50, "onlyNew": true }
```

## Output
One row per post (values show the shape):
```json
{
  "channel": "telegram",
  "postId": 401,
  "url": "https://t.me/telegram/401",
  "date": "2026-12-01T10:00:00+00:00",
  "text": "Post text with line breaks kept",
  "views": 1500000,
  "viewsText": "1.5M",
  "photos": ["https://cdn4.telesco.pe/file/example.jpg"],
  "video": null,
  "hasMedia": true,
  "links": ["https://example.com/page"],
  "forwardedFrom": null,
  "edited": false,
  "channelTitle": "Telegram News",
  "subscribers": 11200000,
  "valid": true,
  "scrapedAt": "2026-12-14T22:00:00.000Z"
}
```
`views` and `subscribers` are rounded the way Telegram shows them (1.5M = 1,500,000). Media URLs point to Telegram's CDN and expire after a while, so download files soon if you need them. Rows with `valid: false` explain a free error or "no new posts" in only-new mode.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~bluesky-posts-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"channels":["telegram"],"maxPostsPerChannel":20}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/bluesky-posts-monitor").call(
    run_input={"channels": ["telegram"], "maxPostsPerChannel": 20, "onlyNew": True})
for post in client.dataset(run["defaultDatasetId"]).iterate_items():
    if post.get("valid"):
        print(post["date"], post["views"], post["text"][:80])
```

## Node.js
```js
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/bluesky-posts-monitor').call({
  channels: ['telegram', 'durov'], maxPostsPerChannel: 20, onlyNew: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items.filter((x) => x.valid)) console.log(p.date, p.views, p.url);
```

## License
Examples in this repository: MIT. The actor reads only public channel previews (t.me/s/) and respects t.me robots.txt.

## Use with AI agents / MCP
Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`, actor `datatools_lab/bluesky-posts-monitor`). Tool hint: "Call this to read the latest posts of public Telegram channels. Input: `channels` (usernames), `maxPostsPerChannel`, optional `onlyNew`. Returns one JSON item per post with text, date, views and media URLs."

## Limits
- Public channels with a web preview only. Private channels, groups, user profiles and channels that disabled the preview are not available without login, and this actor never logs in.
- Post text, media and counters only: no comments, no member lists, no personal contact data.

## FAQ
**How much does 10,000 posts cost?** $5.00 plus the $0.00005 platform start charge per run.
**Does only-new work across scheduled runs?** Yes. The newest post ID per channel is saved in your own named key-value store; delete that store to start over.
**What if a channel is private?** You get one free row with `valid: false` and the reason.
