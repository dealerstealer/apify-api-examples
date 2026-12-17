# RSS Feed Reader & Scraper: RSS/Atom to JSON — $1 per 1K Feeds

**Run it on Apify:** https://apify.com/dealerstealer/rss-atom-feed-reader  
**Price:** $0.001 per feed parsed ($1.00 per 1,000), plus Apify's standard start event ($0.00005 per GB of run memory, once per run).

Call this to turn RSS, Atom, RDF or JSON feeds — or just website URLs, the feed is found for you — into clean JSON items: title, link, ISO date, author, summary, image, podcast audio. $0.001 per feed with all its items; failed and empty feeds are free.

Give it a list of feed URLs or website URLs. You get one clean row per feed item, the same shape for every feed format, ready for JSON, CSV, Excel, a database or an AI agent.

**Price: $1 per 1,000 feeds**, each feed with all its items (up to `maxItemsPerFeed`, default 50). No per-item fee. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. You are **not charged** for: download errors, HTTP errors (403/404/5xx), web pages with no feed, broken XML, empty feeds, feeds where your filters leave no items, and duplicate URLs.

## Supported

- RSS 2.0 / 0.9x, RSS 1.0 (RDF), Atom 1.0 and 0.3 (also with a prefixed `atom:` namespace), JSON Feed 1.0/1.1
- Podcast feeds: audio enclosures, `itunes:image`, `itunes:duration`, episode keywords
- Media RSS (`media:content`, `media:thumbnail`, `media:group`) — YouTube, news sites
- Any text encoding (UTF-8, Windows-1251, ISO-8859-1...), read from the HTTP header or the XML declaration
- Feed discovery: give a homepage (`theverge.com`) and it reads `<link rel="alternate">`, then tries `/feed`, `/rss`, `/rss.xml`, `/feed.xml`, `/atom.xml`, `/index.xml`, `/feed.json`. Comment feeds are used last.

## What you get for each item

| Field | What it is |
|---|---|
| `title`, `link` | Plain-text title and absolute link |
| `publishedAt`, `updatedAt` | ISO 8601 UTC dates (RFC 822 dates with named time zones like `EST` are converted) |
| `author` | Author / `dc:creator` / `itunes:author`, else the feed's author |
| `summary` | Short plain-text summary (HTML removed), cut to `maxSummaryChars` |
| `content` | Full body as text or HTML — only if you ask (`contentFormat`) |
| `categories` | Categories, tags, podcast keywords |
| `image` | Best image: media thumbnail, `itunes:image`, image enclosure, or first `<img>` in the content |
| `enclosures`, `durationSecs` | Attached audio/video files `[{url, type, length}]` and episode length |
| `id`, `commentsUrl` | guid / Atom id / JSON Feed id; comments link |
| `feedTitle`, `feedUrl` | Which feed the item came from (the URL actually read, after redirects / discovery) |
| `ok`, `error`, `httpStatus` | Status. A failed feed gives one row with `ok: false` and a plain reason |

Example item (illustrative values):

```json
{
  "inputIndex": 0,
  "inputUrl": "https://example.com/feed",
  "ok": true,
  "error": null,
  "feedTitle": "Example Blog",
  "feedUrl": "https://example.com/feed",
  "id": "https://example.com/posts/winter-update",
  "title": "Our winter product update",
  "link": "https://example.com/posts/winter-update",
  "publishedAt": "2026-12-01T09:30:00.000Z",
  "author": "Example Blog Team",
  "summary": "Three new features shipped this month: faster search, saved filters and CSV export...",
  "categories": ["product", "updates"],
  "image": "https://example.com/images/winter-update.png",
  "enclosures": [],
  "durationSecs": null
}
```

## Input

- `feedUrls` — feed or website URLs (main field for API and AI agents). Bare domains work.
- `feedUrlsText` — the same, pasted one per line (handy in the Console).
- `maxItemsPerFeed` — default 50, `0` = all.
- `publishedAfter` — `"2026-11-01"` or `"24 hours"`, `"7 days"`, `"2 weeks"`. Great for scheduled runs: every hour, only new items.
- `keywords` — keep items that mention any of these words.
- `contentFormat` — `none` (default, smallest output), `text` or `html`.
- `outputMode` — `items` (one row per item, default) or `feeds` (one row per feed with an `items` array).
- `feedXml` (+ `feedXmlBaseUrl`) — a feed you already have as text; nothing is downloaded.
- Other: `discoverFeeds`, `maxSummaryChars`, `onlyOk`, `maxFeeds`, `maxConcurrency`, `timeoutSecs`, `maxFeedSizeMb`.

```json
{ "feedUrls": ["https://hnrss.org/frontpage", "github.blog"], "publishedAfter": "24 hours", "keywords": ["AI"] }
```

## How it works and honest limits

- Plain HTTP download, **no browser and no proxy** — fast and cheap (300 feeds / 7,000 items in about 3 seconds in our tests).
- Sites that block bots (403/429, Cloudflare challenge) return `ok: false` and are **free**.
- Feeds only contain what the publisher puts in them — usually the latest 10–100 items, not the full archive.
- An item with no date is dropped when `publishedAfter` is set. Dates that can't be read are `null`.
- Feeds larger than `maxFeedSizeMb` (default 10 MB) are skipped for free.
- Your "maximum cost per run" is respected exactly: the run stops before it would go over.
- The Actor reads public feeds that sites publish for readers and apps. It does not collect personal data.

## All input fields
| Field | Type | Description |
|---|---|---|
| `feedUrls` | array | RSS, Atom, RDF or JSON Feed URLs, or website URLs (the feed is found automatically). Bare domains like "example.com" work. Example: ["https://hnrss.org/frontpage", "theverge.com"]. Duplicates are skipped for free. |
| `feedUrlsText` | string | Alternative to "feedUrls" for pasting: one URL per line (or comma-separated). API users should use "feedUrls". |
| `maxItemsPerFeed` | integer | Newest items first, as ordered by the feed. 0 = all items. Default 50. |
| `publishedAfter` | string | A date ("2026-11-01", "2026-11-01T12:00:00Z") or a period back from now ("24 hours", "7 days", "2 weeks"). Items without a date are dropped when this is set. Empty = no date filter. |
| `keywords` | array | Keep only items whose title, summary, content or categories contain at least one of these words (case-insensitive). Example: ["AI", "Nvidia"]. Empty = no filter. |
| `contentFormat` | string | Include the full item body (content:encoded / Atom content / JSON Feed content). Default "none": only a short "summary" is returned. |
| `maxSummaryChars` | integer | Cut "summary" to this many characters (0 = no limit). Default 500. |
| `outputMode` | string | "items" (default): one dataset row per feed item, with feedTitle/feedUrl on each row. "feeds": one row per feed with feed info and an "items" array. |
| `discoverFeeds` | boolean | If a URL is a web page, look for its feed (<link rel="alternate"> first, then /feed, /rss, /rss.xml, /feed.xml, /atom.xml, /index.xml, /feed.json). |
| `feedXml` | string | A feed you already have, pasted as text. Processed without downloading. |
| `feedXmlBaseUrl` | string | Used to turn relative links in "feedXml" into absolute ones. Example: "https://example.com/feed". |
| `onlyOk` | boolean | Do not output rows for failed or empty feeds (they are free either way). |
| `maxFeeds` | integer | Upper limit of feeds processed in one run. Default 1000. |
| `maxConcurrency` | integer | How many feeds to download at the same time. Default 10. |
| `timeoutSecs` | integer | Give up on a feed after this many seconds (free). Default 20. |
| `maxFeedSizeMb` | integer | Feeds larger than this are skipped (free). Default 10 MB; huge podcast archives may need more memory too. |

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~rss-atom-feed-reader/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"feedUrls":["https://hnrss.org/frontpage","https://github.blog/feed/"]}'
```

Python (`pip install apify-client`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/rss-atom-feed-reader").call(run_input={"feedUrls": ["https://hnrss.org/frontpage", "https://github.blog/feed/"]})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/rss-atom-feed-reader').call({"feedUrls":["https://hnrss.org/frontpage","https://github.blog/feed/"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

This Actor works as a tool in Claude, Cursor and other MCP clients via the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/rss-atom-feed-reader
```

Example tool input: `{ "feedUrls": ["https://news.ycombinator.com/rss"], "maxItemsPerFeed": 10 }`. Rows are self-describing (see the dataset schema), dates are ISO, and failed feeds explain why in `error`.

## Typical uses

- News and blog monitoring on a schedule (`publishedAfter: "1 hour"` + keywords) into Slack, Sheets or a database.
- Podcast catalogs: episodes, audio URLs, durations, artwork.
- Content for AI / RAG pipelines: fresh articles with clean text.
- Check which sites publish a feed and what is in it.
