# Mastodon Hashtag & Account Monitor (Apify actor) - examples

Watch Mastodon hashtags on several instances and accounts, get only new posts as clean JSON.
Actor page: https://apify.com/dealerstealer/mastodon-hashtag-monitor
Price: **$0.49 per 1,000 posts**, no start fee. Errors and already-seen posts are free.


**What it does:** watches Mastodon hashtags (on several instances in one run) and accounts, and returns **only the posts you have not seen yet**.
**What it returns:** one clean JSON row per post: plain text, author, date, language, hashtags, link card, media, replies / boosts / favourites and a total `engagement` score.
**What it costs:** **$0.49 per 1,000 posts** ($0.00049 per post). No start fee. Errors, blocked instances and posts already returned in earlier runs are free.

It reads the official, documented Mastodon REST API that every instance offers to logged-out visitors. No login, no token, no proxy. The instance's robots.txt is checked before reading.

## Why this one

- **Several instances in one run.** Hashtag timelines differ per server. Read `#opensource` on mastodon.social, fosstodon.org and hachyderm.io at once; the same post seen twice is returned once.
- **Only-new mode (on by default).** Schedule it every hour and you pay only for posts that are new since the last run. Ideal for alerts into Slack, Discord, n8n, Make or Zapier.
- **Clean output.** HTML is stripped to readable text, boosts are unwrapped, `engagement` = replies + boosts + favourites.
- **Free filters:** keywords, languages, last N hours, minimum engagement, media only, replies and boosts on/off.

## Who uses it

- PR people and founders watching **#journorequest** and similar hashtags for media requests.
- Open-source projects and brands tracking their name or hashtag across the fediverse.
- Researchers and newsletter writers collecting posts on a topic.
- Developers feeding AI agents or dashboards with fresh fediverse posts.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `hashtags` | array | – | Hashtags to watch, with or without `#` |
| `accounts` | array | – | `user@instance`, `@user@instance` or a profile URL |
| `instances` | array | `["mastodon.social"]` | Servers whose hashtag timelines are read |
| `onlyNew` | boolean | `true` | Return and charge only posts not returned before |
| `maxPostsPerSource` | integer | `40` | Max posts per hashtag-and-instance pair or per account (max 400) |
| `keywords` | array | – | Keep posts containing any of these words |
| `languages` | array | – | Keep posts in these languages (`en`, `de`, ...) |
| `sinceHours` | integer | `0` | Only posts from the last N hours (0 = no limit) |
| `minEngagement` | integer | `0` | Minimum replies + boosts + favourites |
| `onlyWithMedia` | boolean | `false` | Only posts with images, video or audio |
| `includeReplies` | boolean | `false` | Also return replies |
| `includeBoosts` | boolean | `false` | Also return boosted posts (`boostedBy` is set) |

## Example input

```json
{
  "hashtags": ["journorequest", "opensource"],
  "instances": ["mastodon.social", "fosstodon.org"],
  "onlyNew": true,
  "maxPostsPerSource": 40,
  "languages": ["en"]
}
```

## Example output (one post)

```json
{
  "valid": true,
  "source": "#opensource@fosstodon.org",
  "instance": "fosstodon.org",
  "url": "https://fosstodon.org/@someone/113000000000000000",
  "createdAt": "2026-12-21T09:14:03.000Z",
  "language": "en",
  "text": "We just released v2.0 of our CLI. Changelog: example.com/changelog… #opensource",
  "hashtags": ["opensource"],
  "linkUrl": "https://example.com/changelog",
  "media": [],
  "repliesCount": 2,
  "boostsCount": 11,
  "favouritesCount": 25,
  "engagement": 38,
  "isReply": false,
  "boostedBy": null,
  "authorHandle": "someone@fosstodon.org",
  "authorName": "Someone",
  "authorFollowers": 1520,
  "wordCount": 12,
  "isNew": true
}
```

Rows with `"valid": false` explain a problem (unknown account, instance that does not allow logged-out API access, rate limit) and are never charged.

## Call it from your code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~mastodon-hashtag-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hashtags":["journorequest"],"instances":["mastodon.social"],"onlyNew":true}'
```

**Python**

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/mastodon-hashtag-monitor").call(run_input={
    "hashtags": ["journorequest"],
    "instances": ["mastodon.social", "journa.host"],
    "onlyNew": True,
})
for post in client.dataset(run["defaultDatasetId"]).iterate_items():
    if post.get("valid"):
        print(post["createdAt"], post["authorHandle"], post["url"])
```

**Node.js**

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/mastodon-hashtag-monitor').call({
  hashtags: ['opensource'],
  instances: ['mastodon.social', 'fosstodon.org'],
  onlyNew: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.filter((p) => p.valid).map((p) => `${p.createdAt} ${p.authorHandle} ${p.url}`).join('\n'));
```

## Use as an alert

Create an Apify **Schedule** (for example every hour) with `onlyNew: true`. Each run returns only fresh posts; connect the run to a webhook, Slack, Google Sheets, n8n, Make or Zapier.

## Use with AI agents / MCP

The actor works as a tool in the Apify MCP server: `https://mcp.apify.com?tools=dealerstealer/mastodon-hashtag-monitor`. An agent can ask for "new #journorequest posts in English from the last 24 hours" and gets clean JSON back.

## Notes

- Only-new memory is kept in a named key-value store (`mastodon-posts-seen`) in your account. If a run cannot open it, the run still returns the latest posts and says so in the log; then set `sinceHours` to your schedule interval.
- Only public posts that the instance shows to logged-out visitors are returned. Some instances turn logged-out API access off; you then get a free `valid: false` row and can use another instance.
- No private data, no login, no direct messages. Author fields are the public profile fields shown on every post.
