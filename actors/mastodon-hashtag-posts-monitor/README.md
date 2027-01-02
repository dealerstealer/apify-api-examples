# Mastodon Scraper: Hashtag & Account Monitor, $0.49/1K Posts

**$0.49 per 1,000 posts · already-seen posts, filtered posts and errors are free · no login, no API key · press Start: the prefilled example returns fresh #opensource posts in a few seconds.**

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
| `accounts` | `@user@instance`, `user@instance` or a profile URL. A link to one post returns only that post, a `/tagged/...` link only the account's posts with that hashtag | - |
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

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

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
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/mastodon-hashtag-posts-monitor").call(run_input={
    "hashtags": ["opensource"],
    "extraInstances": ["fosstodon.org"],
    "sinceHours": 24,
})
for post in client.dataset(run.default_dataset_id).iterate_items():
    print(post.get("createdAt"), post.get("authorHandle"), post.get("text", "")[:80])
```

## Use with AI agents / MCP
Add this Actor as a tool to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=dealerstealer/mastodon-hashtag-posts-monitor
```

Example tool input for "What are people on Mastodon saying about #kubernetes today?":

```json
{ "hashtags": ["kubernetes"], "extraInstances": ["hachyderm.io"], "sinceHours": 24, "maxPostsPerSource": 30, "onlyNew": false }
```

Add this actor as a tool in the Apify MCP server (`https://mcp.apify.com`) or call it from LangChain, n8n, Make or Zapier. Good agent prompts: "What are people on Mastodon saying about #kubernetes in the last 24 hours?" or "Collect new #journorequest posts in English". The output is flat JSON with short field names, so an agent can read it without post-processing. Keep `maxPostsPerSource` small (20-50) for chat use.

## Pricing
- **$0.00049 per returned post** ($0.49 per 1,000).
- Free: posts already returned in earlier runs (only-new mode), filtered-out posts, error rows.
- Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies.
- Example: hourly monitor of 3 hashtags that finds 40 new posts per hour costs about $0.47 per day.

## How much does it cost to monitor Mastodon?

You pay $0.00049 per post returned, plus Apify's start fee of $0.00005 per GB of memory, once per run. With only-new mode on (the default), posts you already received cost nothing on the next run.

| Example run | Posts | Cost |
|---|---|---|
| Quick test (prefilled input) | about 100 | about $0.05 |
| Hourly monitor of 3 hashtags, one day | about 1,000 | about $0.50 |
| One-off research pull, 10 hashtags on 3 servers | 10,000 | $4.90 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~mastodon-hashtag-posts-monitor/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hashtags":["opensource"],"maxPostsPerSource":20,"onlyNew":false}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Notes
- Public posts only. Each Mastodon server decides what it shows without login; if one blocks it, the error row tells you and other servers still work.
- Keyword search over all of Mastodon needs a signed-in account, so this actor filters hashtag, account and trending posts by your `keywords` instead.
- Mentions are Mastodon handles shown publicly in the post; no emails or phone numbers are collected.

## FAQ

**Do I need a Mastodon account or API key?** No. The Actor reads the public API that every Mastodon server offers without login.

**Can I search all of Mastodon by keyword?** Not without signing in, Mastodon does not allow it. Use hashtags, accounts or trending posts and narrow them with `keywords`.

**Why did my second run return nothing?** Only-new mode is on by default: posts from earlier runs are skipped (and free). Set `onlyNew: false` or use a new `stateKey` to get everything again.

**Which servers can I read?** Any public Mastodon-compatible server, e.g. mastodon.social, fosstodon.org, hachyderm.io. If a server blocks public timelines you get a free error row and the others continue.

**How do I get alerts?** Schedule the Actor (for example hourly) and connect the dataset to Slack, email, Make, n8n or Zapier via Apify integrations.

## More tools from us
- [RSS & Atom Feed Reader to JSON](https://apify.com/dealerstealer/rss-atom-feed-reader) – $1 per 1,000 feeds
- [URL & HTML to Markdown for LLMs](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Page Metadata Extractor](https://apify.com/dealerstealer/page-metadata-extractor) – $0.50 per 1,000 pages

## Repository layout

```
.actor/actor.json          Actor name, title, SEO texts, schemas
.actor/input_schema.json   Input form (every field has title, description, editor)
.actor/dataset_schema.json Output fields
.actor/output_schema.json  Run output links
.actor/pay_per_event.json  Event "post" ($0.00049)
src/main.js                Sources, only-new state, filters, charging
src/core.js                Mastodon API client and post mapping
Dockerfile, package.json   apify/actor-node:20, apify ^3.4.0
```

## Run locally

```bash
npm install -g apify-cli
apify run --input '{"hashtags":["opensource"],"maxPostsPerSource":10,"onlyNew":false}'
```
