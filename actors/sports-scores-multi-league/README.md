# Product Hunt Launches Monitor by Category

Runs on Apify: https://apify.com/datatools_lab/sports-scores-multi-league

**Get new Product Hunt launches as clean JSON: product name, tagline, product link, launch day, days since launch and the categories it appeared in. Read many categories in one run, merged without duplicates, and switch on only-new mode for daily alerts.**

- **Price: $0.29 per 1,000 launches** ($0.00029 per row; cheaper on Apify paid plans) plus Apify's $0.00005 start fee per run.
- **Official public feeds only.** Reads Product Hunt's public Atom feeds (`/feed` and `/feed?category=<slug>`). No login, no API key, no proxies, no browser.
- **Built for monitoring:** only-new mode remembers what it already returned, so a daily schedule gives you just the launches you have not seen.

What it does not return: upvote counts, ranks, comments or maker profiles. Those are not in the public feeds, and this actor does not open product pages.

## Who uses it

- Founders and marketers watching competitors and new tools in their category.
- Investors and scouts who want a daily list of new AI or developer-tool launches.
- Newsletter writers and AI agents that need "what launched this week in X" as data.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `categories` | list of strings | `artificial-intelligence`, `developer-tools`, `productivity` | Topic slugs from `producthunt.com/topics/<slug>` (up to 30), see the list below. |
| `includeMainFeed` | boolean | `true` | Also read the main feed (rows get category `featured`). |
| `keywords` | list of strings | empty | Keep only launches whose name or tagline contains one of the words. Whole words: `ai` does not match "email", `agent` also finds "agents". Add `*` for any ending: `automat*`. |
| `launchedWithinDays` | integer | `0` | Keep only launches from the last N days, by launch day in Pacific time. `1` = today and yesterday, `0` = no limit. |
| `onlyNew` | boolean | `false` | Return only launches not returned before with the same `stateKey`. |
| `stateKey` | string | `default` | Separate memory per monitor for only-new mode. |
| `maxResults` | integer | `500` | Upper limit of rows returned and paid per run. |

### Which category slugs work

These were checked on 28 December 2026: `artificial-intelligence`, `developer-tools`, `productivity`, `marketing`, `design-tools`, `saas`, `fintech`, `no-code`, `vibe-coding`, `open-source`, `github`, `software-engineering`, `analytics`, `chrome-extensions`, `mac`, `ios`, `android`, `web-app`, `social-media`, `seo`, `sales`, `advertising`, `email`, `messaging`, `customer-communication`, `task-management`, `writing`, `e-commerce`, `education`, `health-fitness`, `music`, `video`, `photography`, `games`, `privacy`, `hiring`, `remote-work`, `travel`, `hardware`, `wearables`, `robots`, `crypto`, `web3`, `investing`, `tech`.

For a slug without a feed (for example `ai-agents`, `api` or `iphone`) Product Hunt sends its main feed and no error. This actor notices that, skips the slug, names it in the last line of the run and charges nothing for it.

### Example input

```json
{
  "categories": ["artificial-intelligence", "developer-tools"],
  "keywords": ["agent", "api"],
  "launchedWithinDays": 7,
  "onlyNew": true,
  "stateKey": "ai-dev-daily"
}
```

## Output

One row per launch. A launch found in several category feeds is returned once, with all those categories listed.

```json
{
  "valid": true,
  "postId": "1375252",
  "name": "tastelab",
  "tagline": "Pick UI sketches before your coding agent builds them",
  "productUrl": "https://www.producthunt.com/products/tastelab-2",
  "productSlug": "tastelab-2",
  "publishedAt": "2026-12-21T18:08:38.000Z",
  "updatedAt": "2026-12-23T03:29:52.000Z",
  "categories": ["developer-tools", "artificial-intelligence"],
  "launchDate": "2026-12-22",
  "launchDateFrom": "2026-12-22",
  "launchDateTo": "2026-12-22",
  "daysSinceLaunch": 0,
  "isNew": true,
  "scrapedAt": "2026-12-23T05:10:00.000Z"
}
```

### About the launch day

- `publishedAt` is the time the Product Hunt page was **created**. Makers often do that days or months before the launch.
- The feeds do not state the launch day. The actor works it out from the order of the entries, the date of each feed and the main feed, in Pacific time.
- `launchDate` is filled only when the day is certain. Otherwise it is `null` and the launch was between `launchDateFrom` and `launchDateTo`.
- `daysSinceLaunch` and the `launchedWithinDays` filter count from `launchDateFrom`. For recent launches the range is usually 0-2 days; for old entries of quiet categories it can be months.

If nothing matches (or nothing is new), the dataset stays empty, nothing is charged, and the last line of the run says why. Feeds that could not be read are listed in the `PROBLEMS` record of the run's key-value store.

## How much does it cost?

Each feed holds the latest 50 launches. Three categories plus the main feed give up to 200 rows, usually fewer after duplicates are merged.

| Run | Rows | Cost |
|---|---|---|
| 3 categories + main feed, no filters | about 150 | about $0.04 |
| Daily only-new run, 3 categories | 10-40 | $0.003-$0.012 |
| 10 categories, keyword filter | 30-100 | $0.009-$0.029 |

Use `keywords`, `launchedWithinDays` and `maxResults` to pay only for rows you want.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~sports-scores-multi-league/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"categories":["artificial-intelligence"],"launchedWithinDays":3}'
```

**Python**

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("datatools_lab/sports-scores-multi-league").call(
    run_input={"categories": ["developer-tools", "productivity"], "onlyNew": True, "stateKey": "daily"}
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item["name"], "-", item.get("tagline"), item.get("productUrl"))
```

## Use with AI agents / MCP

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`) in Claude, Cursor or any MCP client, then ask: "List Product Hunt launches in developer-tools from the last 3 days that mention agents." The input is small and every row is flat JSON, so agents can filter and summarise it without extra parsing.

## Tips

- Schedule it daily with `onlyNew: true` and connect a webhook, Slack or Google Sheets integration for alerts.
- Each feed holds only its latest 50 launches. In busy categories run it daily so nothing is missed.
- The Store URL keeps an older name (`sports-scores-multi-league`); this is the Product Hunt launches monitor.

## FAQ

**Why are there no upvotes?** The public feeds do not include votes, and this actor only reads the feeds.

**Is this allowed?** It reads Product Hunt's public Atom feeds, which are offered for feed readers and allowed by robots.txt. It does not log in, use proxies or open blocked pages.

## Run from Node.js

Install the client with `npm install apify-client`.

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/sports-scores-multi-league').call({ categories: ['fintech'], launchedWithinDays: 2, maxResults: 20 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```
