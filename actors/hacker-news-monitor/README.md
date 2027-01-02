# Chrome Web Store Tracker: Users, Rating & Version Changes

Track any list of Chrome extensions straight from the public Chrome Web Store page: **users, rating, ratings count, version, last update date, size, publisher and category** as clean JSON, plus **what changed since your previous run**. Paste extension IDs or store URLs, schedule it daily, and get only the extensions that changed.

**Price: $0.30 per 1,000 extensions.** Errors, not-found IDs and unchanged extensions in only-changed mode are free.

**Run it on Apify:** https://apify.com/datatools_lab/hacker-news-monitor (the address keeps an older name; the actor is the Chrome Web Store Tracker)

## Who uses it

- Extension developers watching competitors' user growth, ratings and release cadence
- Product and market researchers comparing extensions in a category
- Security and IT teams alerted when an extension installed in the company ships a new version
- Newsletter writers and investors tracking fast-growing extensions

## What you get

| Field | Meaning |
|---|---|
| extensionId | 32-letter Chrome Web Store ID |
| name | Extension name |
| url | Store page link |
| type | Extension or Theme |
| category | Store category, e.g. Privacy & Security |
| summary | Short description from the store |
| rating | Average rating (0-5) |
| ratingsCount / ratingsCountText | Number of ratings (number and store text, e.g. 4K) |
| users / usersText | Users (number and store text, e.g. 23M) |
| version | Current version |
| updated | Last update date (YYYY-MM-DD) |
| offeredBy | Publisher shown in "Offered by" (null when the page has none) |
| size | Package size, e.g. 8.98MiB |
| languagesCount | Number of supported languages |
| featured | Has the Featured badge |
| icon | Extension icon URL |
| isNew | First time this tracker sees the extension |
| changedFields | Fields that changed since the last run |
| changes | `{field: {from, to}}` for each change |
| usersDelta | Users gained or lost since the previous check (null on the first one) |
| daysSinceUpdate | Days since the extension was last updated: spot abandoned extensions |
| previousCheckedAt / checkedAt | Time of the previous and current check |

Tracked for changes: version, users, rating, ratingsCount, updated, name, category.

## Input

| Field | Type | Description |
|---|---|---|
| extensions | array of strings (required) | Extension IDs or detail URLs like `https://chromewebstore.google.com/detail/ublock-origin-lite/ddkjiahejlhfcafbddmgiahcphecmpfh`. Up to 1,000 per run. |
| onlyChanged | boolean (default false) | Return and pay only for extensions that are new to the tracker or changed since the previous run. |

## Example input

```json
{
  "extensions": ["ddkjiahejlhfcafbddmgiahcphecmpfh", "nngceckbapebfimnlniiiahkandclblb"],
  "onlyChanged": false
}
```

## Example output

```json
{
  "valid": true,
  "extensionId": "ddkjiahejlhfcafbddmgiahcphecmpfh",
  "name": "uBlock Origin Lite",
  "url": "https://chromewebstore.google.com/detail/ddkjiahejlhfcafbddmgiahcphecmpfh",
  "type": "Extension",
  "category": "Privacy & Security",
  "summary": "An efficient content blocker. Blocks ads, trackers, miners, and more immediately upon installation.",
  "rating": 4.5,
  "ratingsCount": 4000,
  "ratingsCountText": "4K",
  "users": 23000000,
  "usersText": "23M",
  "version": "2026.1218.1630",
  "updated": "2026-12-18",
  "offeredBy": "Raymond Hill (gorhill)",
  "size": "8.98MiB",
  "languagesCount": 60,
  "featured": false,
  "isNew": false,
  "changedFields": ["version"],
  "changes": { "version": { "from": "2026.1216.1200", "to": "2026.1218.1630" } },
  "usersDelta": 0,
  "daysSinceUpdate": 1,
  "previousCheckedAt": "2026-12-18T12:00:00.000Z",
  "checkedAt": "2026-12-19T12:00:00.000Z"
}
```

Store values are from the uBlock Origin Lite page on 19 Dec 2026; the `changes` part is illustrative.

Bad IDs, removed extensions and HTTP errors come back as free rows: `{"valid": false, "extensionId": "...", "error": "..."}`.

## Track changes on a schedule

1. Run once with your list (every extension is `isNew: true`).
2. Turn on `onlyChanged` and create an Apify Schedule (for example daily at 08:00).
3. Each run returns only extensions whose version, users, rating, ratings count, update date, name or category changed. Unchanged extensions cost nothing.

Connect the dataset to Slack, email, Google Sheets or a webhook through Apify integrations to get alerts.

## Run it from the API

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~hacker-news-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"extensions":["ddkjiahejlhfcafbddmgiahcphecmpfh","nngceckbapebfimnlniiiahkandclblb"]}'
```

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/hacker-news-monitor").call(
    run_input={"extensions": ["ddkjiahejlhfcafbddmgiahcphecmpfh"], "onlyChanged": False}
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item["name"], item.get("users"), item.get("version"), item.get("changedFields"))
```

### Node.js

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/hacker-news-monitor').call({
  extensions: ['ddkjiahejlhfcafbddmgiahcphecmpfh', 'nngceckbapebfimnlniiiahkandclblb'],
  onlyChanged: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const x of items.filter((i) => i.valid)) console.log(x.name, x.users, x.usersDelta, x.changedFields);
```

## Use with AI agents / MCP

Add this actor to the Apify MCP server (`https://mcp.apify.com`) as `datatools_lab/hacker-news-monitor`, and an agent in Claude, Cursor or any MCP client can ask "what changed in these extensions since yesterday?" and get structured JSON back.

## Pricing

One event = one extension row. Apify also adds its standard actor-start charge of $0.00005 per run.


| Event | Price |
|---|---|
| Extension checked (one row returned) | $0.0003 |

That is **$0.30 per 1,000 extensions**. Example: 50 extensions checked daily for 30 days = 1,500 rows = about $0.45, less with `onlyChanged`.

## Limits and notes

- Four extensions are read in parallel. If the run reaches your cost limit or its time limit, a free row says how many were not returned, and their changes are kept for the next run.
- Reads only public, logged-out store detail pages. It does not read review pages or store search, which the store's robots.txt disallows.
- For large extensions the store shows rounded numbers (23M users, 4K ratings); `usersText` and `ratingsCountText` keep the exact store text. Small extensions show exact numbers.
- No login, no proxy, no developer e-mails.

## FAQ

**Where do I find an extension ID?** It is the 32-letter part at the end of the store URL. You can also paste the whole URL.

**Why did a row come back with `valid: false`?** The ID is wrong, the extension was removed or unlisted, or the store returned an error. These rows are free.

**Does only-changed mode work across runs?** Yes. The tracker stores the last seen values in a named key-value store in your account, so scheduled runs compare against the previous run.
