# Mastodon Scraper: Hashtag & Account Monitor, $0.49/1K Posts

**Run it on Apify:** https://apify.com/dealerstealer/mastodon-hashtag-posts-monitor  
**Price:** $0.00049 per post returned ($0.49 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

**What it does:** watches Mastodon hashtags, accounts and trending posts and returns only the posts you have not seen yet.
**What you get:** one JSON row per public post with text, date, author, favourites, boosts, replies, hashtags, links, media URLs and the post link.
**What it costs: $0.49 per 1,000 posts ($0.00049 per post).** Posts already returned in earlier runs, filtered-out posts and errors are free.

Data comes from the official public Mastodon API of each server. No login, no API key, no proxy, no browser.

## Why this one
- **Only-new by default.** Schedule it every hour and you get each post once. A monitor that re-sends the same 100 posts every run costs you 100x more.
- **One hashtag, many servers.** Mastodon is federated: `#rust` on mastodon.social and on fosstodon.org show different posts. Add `extraInstances` and the actor reads all of them and merges duplicates.
- **Pay per post.** $0.49 per 1,000 returned posts; errors and empty results are free.

## Who uses it
- Brand and community managers tracking a product name or hashtag across the fediverse
- PR people collecting `#journorequest` calls from journalists
- Developers following project and release accounts (for example `@Mastodon@mastodon.social`)
- AI agents that need fresh, structured social posts on a topic

## Input
| Field | What to put | Default |
|---|---|---|
| `hashtags` | `opensource`, `#rust`, `rust@fosstodon.org` or `https://fosstodon.org/tags/rust` | - |
| `accounts` | `@user@instance`, `user@instance` or a profile URL | - |
| `trending` | Also return trending posts of the instance | `false` |
| `instance` | Server used for hashtags and handles without `@instance` | `mastodon.social` |
| `extraInstances` | Also read each hashtag on these servers, e.g. `fosstodon.org`, `hachyderm.io` | - |
| `maxPostsPerSource` | Limit per hashtag, account or trending list (max 2,000) | `100` |
| `sinceHours` | Only posts from the last N hours (0 = no limit) | `0` |
| `keywords` / `excludeKeywords` | Keep posts with any of these words / drop posts with these words | - |
| `languages` | Two-letter codes, e.g. `en`, `de` | all |
| `minFavourites` | Only posts with at least this many favourites | `0` |
| `includeReplies` / `includeBoosts` / `onlyMedia` | Extra post types / only posts with media | `false` |
| `onlyNew` + `stateKey` | Return only posts not returned before (memory per key) | `true` |
| `failIfEmpty` | Fail the run when nothing is returned | `false` |

Example input:
```json
{
  "hashtags": ["opensource", "rust"],
  "extraInstances": ["fosstodon.org", "hachyderm.io"],
  "accounts": ["Mastodon@mastodon.social"],
  "sinceHours": 24,
  "languages": ["en"],
  "onlyNew": true,
  "stateKey": "dev-monitor"
}
```

## Output
One row per post (values below are illustrative):
```json
{
  "url": "https://fosstodon.org/@someone/113650000000000001",
  "uri": "https://fosstodon.org/users/someone/statuses/113650000000000001",
  "id": "113650000000000001",
  "createdAt": "2026-12-14T18:04:11.000Z",
  "text": "New release is out! Release notes: https://blog.rust-lang.org/",
  "spoilerText": null,
  "language": "en",
  "authorHandle": "someone@fosstodon.org",
  "authorName": "Someone",
  "authorUrl": "https://fosstodon.org/@someone",
  "authorFollowers": 1520,
  "authorIsBot": false,
  "repliesCount": 4,
  "boostsCount": 31,
  "favouritesCount": 87,
  "hashtags": ["rust", "opensource"],
  "mentions": [],
  "links": ["https://blog.rust-lang.org/"],
  "media": [{"type": "image", "url": "https://.../original/abc.png", "description": "Release banner"}],
  "card": {"url": "https://blog.rust-lang.org/", "title": "Announcing Rust", "description": "..."},
  "isReply": false,
  "isBoost": false,
  "boostedBy": null,
  "sensitive": false,
  "visibility": "public",
  "instance": "fosstodon.org",
  "source": "hashtag:#rust",
  "isNew": true
}
```
If a hashtag, account or server cannot be read (for example a server that requires sign-in for public timelines), you get a free row `{"valid": false, "source": "...", "error": "..."}` and the run continues.

## Run it from code
curl (returns the posts directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~mastodon-hashtag-posts-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hashtags": ["opensource"], "sinceHours": 24, "maxPostsPerSource": 50}'
```

Python:
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/mastodon-hashtag-posts-monitor").call(run_input={
    "hashtags": ["opensource"],
    "extraInstances": ["fosstodon.org"],
    "sinceHours": 24,
})
for post in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(post.get("createdAt"), post.get("authorHandle"), post.get("text", "")[:80])
```

Node.js (`npm install apify-client`):
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/mastodon-hashtag-posts-monitor').call({"hashtags":["opensource"],"accounts":["Mastodon@mastodon.social"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP
MCP server URL with this actor preselected: `https://mcp.apify.com?tools=dealerstealer/mastodon-hashtag-posts-monitor`.

Add this actor as a tool in the Apify MCP server (`https://mcp.apify.com`) or call it from LangChain, n8n, Make or Zapier. Good agent prompts: "What are people on Mastodon saying about #kubernetes in the last 24 hours?" or "Collect new #journorequest posts in English". The output is flat JSON with short field names, so an agent can read it without post-processing. Keep `maxPostsPerSource` small (20-50) for chat use.

## Pricing
- **$0.00049 per returned post** ($0.49 per 1,000).
- Free: posts already returned in earlier runs (only-new mode), filtered-out posts, error rows.
- Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies.
- Example: hourly monitor of 3 hashtags that finds 40 new posts per hour costs about $0.47 per day.

## Notes
- Public posts only. Each Mastodon server decides what it shows without login; if one blocks it, the error row tells you and other servers still work.
- Keyword search over all of Mastodon needs a signed-in account, so this actor filters hashtag, account and trending posts by your `keywords` instead.
- Mentions are Mastodon handles shown publicly in the post; no emails or phone numbers are collected.
