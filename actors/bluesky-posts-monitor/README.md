# Bluesky Posts Scraper (Apify actor)

Read public Bluesky posts by handle, thread URL or keyword and get clean JSON: text, date, author, likes, reposts, replies, quotes, hashtags, links and images. Uses the official public Bluesky API - no login, no API key, no proxy.

**Run it on Apify:** https://apify.com/datatools_lab/bluesky-posts-monitor

**Price:** $0.50 per 1,000 posts ($0.0005 per post). Errors and filtered-out posts are free.

## Who uses it
- Brand and competitor monitoring (only-new mode returns each post once)
- Researchers collecting reply threads for sentiment analysis
- Developers feeding Bluesky posts to AI agents, Slack or dashboards

## Input
| Field | Notes |
|---|---|
| `handles` | Bluesky handles or profile URLs: `bsky.app`, `https://bsky.app/profile/nytimes.com` |
| `keywords` | Search all public posts for these words. If Bluesky asks for sign-in on search, you get a free row that explains it |
| `postUrls` | `bsky.app` post URLs: returns the post and its replies (up to 6 levels) |
| `maxPostsPerSource` | Limit per handle, keyword or thread. Default 100, max 2,000 |
| `sinceHours` | Only posts from the last N hours. 0 = no limit |
| `minLikes` | Only posts with at least this many likes |
| `excludeReplies` | Skip replies, keep top-level posts |
| `languages` | Two-letter codes, e.g. `en`, `de`. Empty = all |
| `sort` | Keyword search order: `latest` (default) or `top` |
| `onlyNew` | Return only posts not returned in earlier runs with the same `stateKey` |
| `stateKey` | Name of the memory used by only-new mode. Default `default` |

## Examples
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~bluesky-posts-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"handles":["bsky.app"],"maxPostsPerSource":20}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/bluesky-posts-monitor").call(run_input={"handles": ["bsky.app"], "maxPostsPerSource": 20})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["createdAt"], item["authorHandle"], item["text"][:80])
```
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/bluesky-posts-monitor').call({"handles": ["bsky.app"], "maxPostsPerSource": 20});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Output
```json
{
  "url": "https://bsky.app/profile/nytimes.com/post/3lxyzabc2def",
  "uri": "at://did:plc:example/app.bsky.feed.post/3lxyzabc2def",
  "cid": "bafyreiexample",
  "text": "Breaking: ...",
  "createdAt": "2026-12-13T18:04:11.000Z",
  "langs": ["en"],
  "authorHandle": "nytimes.com",
  "authorName": "The New York Times",
  "authorDid": "did:plc:example",
  "likeCount": 412,
  "repostCount": 96,
  "replyCount": 33,
  "quoteCount": 12,
  "isReply": false,
  "replyToUri": null,
  "hashtags": [],
  "links": ["https://nyti.ms/abc"],
  "images": [],
  "hasVideo": false,
  "source": "handle:nytimes.com",
  "isNew": true
}
```
Values above illustrate the shape. Thread rows also carry `threadDepth` (0 = the post itself). Rows with `valid: false` explain a free error, for example a handle that does not exist.

Get an Apify token at https://console.apify.com/account/integrations. Not affiliated with Bluesky.
