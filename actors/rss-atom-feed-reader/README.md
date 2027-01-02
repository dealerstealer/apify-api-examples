# RSS Feed Reader & Scraper: RSS/Atom to JSON — $1 per 1K Feeds

Run it on Apify: https://apify.com/dealerstealer/rss-atom-feed-reader

**$1 per 1,000 feeds, all items included, no per-item fee · failed, empty and duplicate feeds are free · no login, no API key · press Start: the prefilled example returns the latest Hacker News and GitHub Blog items in a few seconds.**

Call this to turn RSS, Atom, RDF or JSON feeds — or just website URLs, the feed is found for you — into clean JSON items: title, link, ISO date, author, summary, image, podcast audio. $0.001 per feed with all its items; failed and empty feeds are free.

Give it a list of feed URLs or website URLs. You get one clean row per feed item, the same shape for every feed format, ready for JSON, CSV, Excel, a database or an AI agent.

**Watching feeds on a schedule?** Turn on `onlyNew`: each run returns only the items you have not received yet, and feeds with nothing new are free. No database or duplicate check on your side.

**Price: $1 per 1,000 feeds**, each feed with all its items (up to `maxItemsPerFeed`, default 50). No per-item fee. Apify's standard start event ($0.00005 per GB of run memory, once per run) also applies. You are **not charged** for: download errors, HTTP errors (403/404/5xx), web pages with no feed, broken XML, empty feeds, feeds where your filters leave no items, feeds with nothing new (`onlyNew`), and duplicates (also when a website and its own feed URL are both in the list).

## Supported

- RSS 2.0 / 0.9x, RSS 1.0 (RDF), Atom 1.0 and 0.3 (also with a prefixed `atom:` namespace), JSON Feed 1.0/1.1
- Podcast feeds: audio enclosures, `itunes:image`, `itunes:duration`, episode keywords
- Media RSS (`media:content`, `media:thumbnail`, `media:group`) — YouTube (video descriptions become the summary), news sites
- Code in titles and texts stays readable: `Vec<T>` or "center a <div>" is not cut out as HTML
- Any text encoding (UTF-8, Windows-1251, ISO-8859-1...), read from the HTTP header or the XML declaration (and corrected when a server announces the wrong one)
- Feed discovery: give a homepage (`theverge.com`), a blog page or a category page, and the feed of exactly that page is looked for first: the ones the page advertises, then `/feed`, `/rss.xml`, `/feed.xml`, `/atom.xml`, `/index.xml`, `/feed.rss` under it. Then come the site's usual addresses, feed links on the page, and its blog, news or changelog page. A feed of another section (press releases for a `/blog` page) is not returned or charged: you get a free row with its address. Comment feeds and feeds with nothing new for a year are used last.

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
- `opmlUrl` — public link to an OPML file, the subscription list you export from Feedly, Inoreader or NetNewsWire: all its feeds are read.
- `csvUrl` — public link to a Google Sheet, or a CSV, TSV or TXT file (also Dropbox, GitHub), with one feed or website per row. `datasetId` does the same with the output of another Actor.
- `keepColumns` — your own columns to copy into every item, as `source`. `urlField` names the address column if the wrong one is read.
- `feedUrlsText` — the same, pasted one per line (handy in the Console).
- `onlyNew` — return only items that earlier runs have not returned (see below).
- `maxItemsPerFeed` — default 50, `0` = all. Counted after the filters.
- `publishedAfter` — `"2026-11-01"` or `"24 hours"`, `"7 days"`, `"2 weeks"`. For a schedule, `onlyNew` is safer: it does not miss items when a run is late.
- `keywords` — keep items that mention any of these words in the title, summary, full text or categories. Whole words: `AI` does not match "said"; `econom*` matches "economy" and "economic".
- `excludeKeywords` — drop items that mention any of these words.
- `stateKey` — a name for the `onlyNew` memory, needed when two schedules read the same feeds with different filters.
- `contentFormat` — `none` (default, smallest output), `text` or `html`.
- `outputMode` — `items` (one row per item, default) or `feeds` (one row per feed with an `items` array).
- `feedXml` (+ `feedXmlBaseUrl`) — a feed you already have as text; nothing is downloaded.
- Other: `discoverFeeds`, `maxSummaryChars`, `onlyOk`, `maxFeeds`, `maxConcurrency`, `timeoutSecs`, `maxFeedSizeMb`.

```json
{ "feedUrls": ["https://hnrss.org/frontpage", "github.blog"], "publishedAfter": "24 hours", "keywords": ["AI"] }
```

## Read feeds from a Google Sheet or CSV

Keep the list in a sheet and edit it there: every run reads the current version.

```json
{ "csvUrl": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit", "keepColumns": ["Company", "Owner"], "onlyNew": true }
```

- Share the sheet as "Anyone with the link". A title line above the header is fine.
- The feed column is found by its name or its links (`RSS`, `Feed URL`, `https://.../feed.xml`). A row without a feed address uses its website, and the feed is looked for there.
- With `keepColumns` every item carries your own columns: `"source": { "Company": "Example Inc", "Owner": "Jane" }`. `["*"]` copies all of them.
- A sheet that is not public, or a file without addresses, gives one free row that says what to change.
- One run reads up to `maxFeeds` feeds (default 1,000).

## Only new items on a schedule

```json
{ "feedUrls": ["https://hnrss.org/frontpage", "github.blog"], "onlyNew": true, "keywords": ["AI"], "stateKey": "ai-news" }
```

- The first run returns the current items and remembers everything that is in the feed now.
- Every next run returns only items that were not returned before. If more than `maxItemsPerFeed` are new, the rest come with the next run.
- A feed with nothing new costs nothing and gives no row. If no feed has anything new, you get one free row that says so (`onlyOk: true` removes it).
- The memory is a small list of hashed item ids in your own Apify storage (`rss-reader-seen`). To start over, use another `stateKey`.

## Pricing: you pay only for feeds that returned items

| What | Price |
|---|---|
| Feed parsed, with all its returned items | **$0.001** |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |
| Download error, timeout, HTTP 403/404/5xx | free |
| Web page without a feed, broken XML | free |
| Empty feed, or your filters leave no items | free |
| Feed with nothing new (`onlyNew`) | free |
| Duplicate URL in the same run | free |

A failed feed looks like this and is not charged:

```json
{ "inputIndex": 2, "inputUrl": "https://example.com/", "ok": false, "error": "Web page without an RSS/Atom/JSON feed (none advertised, none at /feed, /rss.xml, /atom.xml..., none on a blog or news page).", "httpStatus": 200, "title": null, "link": null }
```

## How much does it cost to read RSS feeds?

You pay $0.001 per feed that returned items, whether it has 5 or 500 items, plus Apify's start fee of $0.00005 per run (256 MB memory is enough).

| Example run | Feeds | Cost |
|---|---|---|
| Quick test (prefilled input) | 2 | about $0.002 |
| Hourly news monitor, 50 feeds, one day | 1,200 | $1.20 at most; with `onlyNew` you pay only for feeds that had something new |
| Podcast catalog refresh | 10,000 | $10.00 |

Add `maxTotalChargeUsd` to any API call to cap what one run can cost.

## How it works and honest limits

- Plain HTTP download, **no browser and no proxy** — fast and cheap (300 feeds / 7,000 items in about 3 seconds in our tests).
- Sites that block bots (403/429, Cloudflare challenge) return `ok: false` and are **free**.
- Feeds only contain what the publisher puts in them — usually the latest 10–100 items, not the full archive.
- An item with no date is dropped when `publishedAfter` is set. Dates that can't be read are `null`.
- Feeds larger than `maxFeedSizeMb` (default 10 MB) are skipped for free.
- Your "maximum cost per run" is respected exactly: the run stops before it would go over. It also stops at once: when the last feed your limit can pay for is delivered, it does not wait for slow sites.
- The Actor reads public feeds that sites publish for readers and apps. It does not collect personal data.

## All input fields
| Field | Type | Description |
|---|---|---|
| `feedUrls` | array | RSS, Atom, RDF or JSON Feed URLs, or website URLs (the feed is found automatically). Bare domains like "example.com" work. Example: ["https://hnrss.org/frontpage", "theverge.com"]. Duplicates are skipped for free. |
| `opmlUrl` | string | Public link to an OPML file exported from a feed reader. All feeds in it are read. A link ending in .opml also works in "feedUrls"; the text of the file can be pasted into "feedXml". |
| `csvUrl` | string | Public link to a Google Sheet or a CSV, TSV or TXT file with feeds or websites, up to 25 MB. |
| `datasetId` | string | Output of another Actor with feed or website addresses. |
| `urlField` | string | Column or field with the addresses. Empty = found automatically. |
| `keepColumns` | array | Columns of your file, sheet or dataset to copy into `source` of every item. `["*"]` = all. |
| `feedUrlsText` | string | Alternative to "feedUrls" for pasting: one URL per line (or comma-separated). API users should use "feedUrls". |
| `onlyNew` | boolean | Return only items that earlier runs with this option have not returned yet. Feeds with nothing new are free. Default false. |
| `maxItemsPerFeed` | integer | The first N items that pass your filters, in the order of the feed (usually newest first). 0 = all items. Default 50. |
| `publishedAfter` | string | A date ("2026-11-01", "2026-11-01T12:00:00Z") or a period back from now ("24 hours", "7 days", "2 weeks"). Items without a date are dropped when this is set. Empty = no date filter. |
| `keywords` | array | Keep only items that mention at least one of these words in the title, summary, full text or categories. Whole words, any case; `*` at the end matches word beginnings. Example: ["AI", "Nvidia"]. |
| `excludeKeywords` | array | Drop items that mention any of these words. Example: ["sponsored", "webinar"]. |
| `stateKey` | string | Name of the `onlyNew` memory, for two schedules on the same feeds. |
| `contentFormat` | string | Include the full item body (content:encoded / Atom content / JSON Feed content). Default "none": only a short "summary" is returned. |
| `maxSummaryChars` | integer | Cut "summary" to this many characters (0 = no limit). Default 500. |
| `outputMode` | string | "items" (default): one dataset row per feed item, with feedTitle/feedUrl on each row. "feeds": one row per feed with feed info and an "items" array. |
| `discoverFeeds` | boolean | If a URL is a web page, look for the feed of that page first, then for the feed of the site and its blog or news page. |
| `feedXml` | string | A feed you already have, pasted as text. Processed without downloading. |
| `feedXmlBaseUrl` | string | Used to turn relative links in "feedXml" into absolute ones. Example: "https://example.com/feed". |
| `onlyOk` | boolean | Do not output rows for failed or empty feeds (they are free either way). |
| `maxFeeds` | integer | Upper limit of feeds processed in one run. Default 1000. |
| `maxConcurrency` | integer | How many feeds to download at the same time. Default 10. |
| `timeoutSecs` | integer | Give up on a feed after this many seconds (free). Default 20. |
| `maxFeedSizeMb` | integer | Feeds larger than this are skipped (free). Default 10 MB; huge podcast archives may need more memory too. |

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~rss-atom-feed-reader/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"feedUrls":["https://hnrss.org/frontpage","https://github.blog/feed/"]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/rss-atom-feed-reader").call(run_input={"feedUrls": ["https://hnrss.org/frontpage", "https://github.blog/feed/"]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

Node.js (`npm install apify-client`):
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/rss-atom-feed-reader').call({ feedUrls: ['https://hnrss.org/frontpage', 'https://github.blog/feed/'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents (MCP)

This Actor works as a tool in Claude, Cursor and other MCP clients via the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/rss-atom-feed-reader
```

Then ask, for example: *"What did the GitHub Blog publish this week?"* The agent calls the Actor with:

```json
{ "feedUrls": ["github.blog"], "publishedAfter": "7 days", "maxItemsPerFeed": 20 }
```

Rows are self-describing (see the dataset schema), dates are ISO, and failed feeds explain why in `error` (free).

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API.

The agent pays only the per-event price ($0.001 per feed parsed) plus the start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~rss-atom-feed-reader/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"feedUrls":["https://hnrss.org/frontpage"],"maxItemsPerFeed":10}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Typical uses

- News and blog monitoring on a schedule (`onlyNew` + `keywords`) into Slack, Sheets or a database.
- Podcast catalogs: episodes, audio URLs, durations, artwork.
- Content for AI / RAG pipelines: fresh articles with clean text.
- Check which sites publish a feed and what is in it.

## FAQ

**Do I need the exact feed URL?** No. Give a homepage or a bare domain like `theverge.com` and the feed is found automatically.

**Can I import my Feedly or Inoreader subscriptions?** Yes. Export them as OPML and give a public link in `opmlUrl`, or paste the text of the file into `feedXml`. Each feed that returns items costs $0.001.

**Can I keep my list of feeds in Google Sheets?** Yes. Put the link of the sheet into `csvUrl`. Companies with only a website work too: their feed is looked for.

**Am I charged per item?** No. One feed costs $0.001 with all its items (up to `maxItemsPerFeed`, default 50).

**How do I get only new items on a schedule?** Set `onlyNew: true`, optionally with `keywords`. Each run then returns only what you have not received yet, and feeds with nothing new are free.

**Can I get the full article text?** Feeds often include the body: set `contentFormat` to `text` or `html`. If a feed only has a summary, use our HTML to Markdown Actor on the `link`.

**Can I send it a feed I already downloaded?** Yes, paste it into `feedXml` (with `feedXmlBaseUrl` for relative links).

## More tools from us
- [URL & HTML to Markdown for LLMs](https://apify.com/dealerstealer/html-to-markdown) – $0.30 per 1,000 pages
- [Mastodon Scraper: hashtag & account monitor](https://apify.com/dealerstealer/mastodon-hashtag-posts-monitor) – $0.49 per 1,000 posts
- [Sitemap URL Extractor](https://apify.com/dealerstealer/sitemap-url-extractor) – $0.20 per 1,000 URLs
- [Page Metadata Extractor](https://apify.com/dealerstealer/page-metadata-extractor) – $0.50 per 1,000 pages
