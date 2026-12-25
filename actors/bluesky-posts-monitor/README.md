# Telegram Scraper API: channel posts and keyword search, $0.50 / 1,000 posts

**Run it on Apify:** https://apify.com/datatools_lab/bluesky-posts-monitor

**Two jobs in one Telegram scraper: export the posts of public channels, or search your keywords inside them. You get clean JSON with text, date, views, reactions, photo and video links, forwarded-from, channel title and subscriber count. No login, no API key, no phone number, no bot token.**

**Price: $0.50 per 1,000 posts** ($0.0005 per post). You pay only for posts that match. Filtered-out posts, error rows, private channels and "no new posts" rows are free. Apify adds its standard platform start charge ($0.00005 per run).

| | This actor | Other Telegram actors in the Apify Store (24 Dec 2026) |
|---|---|---|
| Channel posts, per 1,000 | **$0.50** | about $0.33 to $0.87, some add $0.003 to $0.01 per run |
| Keyword search, per 1,000 matches | **$0.50** | about $2.50 to $3.60 (those also discover channels for you) |
| How keywords work | **Telegram's own search first**, so the newest matches come back in seconds, then older posts page by page | Often reads all recent posts one by one |
| Keyword alerts | **Yes**: `keywords` + `onlyNew` | Varies |

## Who uses it
- **Brand, crypto and news alerts**: list your channels, add your brand or token names, schedule every hour with `onlyNew: true` and send matches to Slack, email or a webhook.
- **Research**: collect the posts of chosen channels that mention a topic, as far back as you want to read.
- **Content and competitor analysis**: export posts with views and reactions to CSV or Excel and see what performs.
- **AI agents and RAG pipelines**: give an LLM only the posts that matter instead of a whole channel.

## Note on the URL
The address `datatools_lab/bluesky-posts-monitor` comes from an earlier tool of ours. This actor works with **Telegram** only.

## Input
| Field | Type | Notes |
|---|---|---|
| `channels` | list | Usernames or links: `telegram`, `@durov`, `https://t.me/telegram` (required, up to 100) |
| `keywords` | list | Words or phrases to search inside every channel (up to 50). Empty = all posts |
| `maxPostsPerChannel` | number | Newest first. Default 20, up to 2,000 |
| `onlyNew` | checkbox | Only posts published after your previous run, remembered per channel and per keyword |
| `historyPages` | number | For keyword searches: how many older pages to read per channel after Telegram's own search (about 20 posts and 4 seconds each). Default 10, up to 200; 400 pages per run in total |
| `excludeKeywords` | list | Leave out posts that contain these words |
| `exactMatch` | checkbox | On (default): the keyword must be in the post text itself. Off: also keep word forms and link-preview matches found by Telegram |
| `lastDays` | number | Only the last N days |
| `sinceDate`, `untilDate` | text | Date range, `YYYY-MM-DD`, UTC |
| `minViews` | number | Only posts with at least this many views |
| `mediaType` | select | `any`, `text`, `photo`, `video`, `document`, `poll`, `voice` |
| `failIfEmpty` | checkbox | Fail the run instead of returning a free error row |

Keyword alerts:
```json
{ "channels": ["cointelegraph", "durov"], "keywords": ["solana", "stablecoin"], "maxPostsPerChannel": 50, "onlyNew": true }
```
Full export of the last 30 days:
```json
{ "channels": ["telegram"], "lastDays": 30, "maxPostsPerChannel": 2000 }
```

## Output
One row per post. This is a real post found with the keyword `solana` (media links shortened):
```json
{
  "channel": "cointelegraph",
  "postId": 74063,
  "url": "https://t.me/cointelegraph/74063",
  "date": "2026-12-22T09:03:37+00:00",
  "text": "JUST IN: Vietnam's $9.1B Sovico Group partners with the Solana Foundation to explore real-world asset tokenization.",
  "matchedKeywords": ["solana"],
  "views": 19700,
  "viewsText": "19.7K",
  "reactions": [{ "emoji": "🔥", "count": 35 }, { "emoji": "❤", "count": 15 }],
  "reactionsTotal": 61,
  "mediaType": "photo",
  "photos": ["https://cdn5.telesco.pe/file/..."],
  "video": null,
  "links": ["https://cointelegraph.com/"],
  "forwardedFrom": null,
  "edited": false,
  "valid": true
}
```
Every row also has `channelTitle`, `subscribers`, `linkPreviewUrl`, `linkPreviewTitle`, `linkPreviewText`, `forwardedFromUrl`, `videoThumb`, `hasMedia` and `scrapedAt`. `views` and `subscribers` are rounded the way Telegram shows them (19.7K = 19,700). Media links point to Telegram's CDN and expire after a while, so download files soon. Rows with `valid: false` explain a free error or that nothing matched.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~bluesky-posts-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"channels":["cointelegraph"],"keywords":["solana"],"maxPostsPerChannel":20}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/bluesky-posts-monitor").call(
    run_input={"channels": ["cointelegraph"], "keywords": ["solana"], "onlyNew": True})
for post in client.dataset(run["defaultDatasetId"]).iterate_items():
    if post.get("valid"):
        print(post["date"], post["views"], post["matchedKeywords"], post["url"])
```
```js
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/bluesky-posts-monitor').call({ channels: ['cointelegraph'], keywords: ['solana'], onlyNew: true });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items.filter((x) => x.valid)) console.log(p.date, p.views, p.url);
```

## Use with AI agents / MCP
Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`, actor `datatools_lab/bluesky-posts-monitor`). Tool hint: "Call this to read or search posts of public Telegram channels. Input: `channels` (usernames), optional `keywords`, `lastDays`, `maxPostsPerChannel`. Returns one JSON item per post with text, date, views, reactions and media links."

## Limits
- You choose the channels. This actor searches inside them; it does not search all of Telegram or discover channels.
- Public channels with a web preview only. Private channels, groups and channels that turned the preview off are not available, and this actor never logs in.
- No comments, no member lists, no personal contact data.

## FAQ
**How much do 10,000 posts cost?** $5.00 plus the $0.00005 platform start charge.
**Do I pay for posts that do not match?** No. Only returned posts are charged.
**How far back does the keyword search go?** Telegram's own search shows about the 20 newest matches per keyword. After that the actor reads older posts page by page, as many pages as you set in `historyPages`. To cover a big channel's older posts, raise it.
**The same post matches two keywords?** It is returned and charged once, with both in `matchedKeywords`.
**What does the first only-new run return?** The matching posts it finds, newest first, up to your limit. Later runs return only newer ones. The memory is your own key-value store `telegram-posts-last-seen`; delete it to start over.
**How does it work?** It reads the public web preview (`t.me/s/<channel>`) that anyone can open in a browser, with a pause between pages. It checks t.me's robots.txt first.

## License
Examples in this repository: MIT.
