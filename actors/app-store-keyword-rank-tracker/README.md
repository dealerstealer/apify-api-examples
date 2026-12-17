# App Store Keyword Rank Tracker & iOS App Search API

**Run it on Apify:** https://apify.com/dealerstealer/app-store-keyword-rank-tracker

App Store keyword rank tracker for ASO: give keywords and your app IDs and get the position of each app in App Store search (top 200) for every keyword and country, plus the top apps per keyword with rating, review count, price and developer. Works for iPhone, iPad and Mac apps. Official Apple iTunes Search API, no login, no browser, no proxy.

**Price: $0.50 per 1,000 rows ($0.0005 per rank or top-app row).** Keywords without results, errors and bad input are free.

## What you can use it for
- Daily or weekly keyword ranking reports for your iOS app and its competitors
- ASO keyword research: who ranks in the top 10 for a keyword and how strong they are (ratings, review counts)
- Rank checks in many countries in one run
- App search for AI agents: "which apps come up for 'habit tracker' in Germany?"

## Input
| Field | Notes |
|---|---|
| `keywords` | Search terms, e.g. `photo editor` (required) |
| `appIds` | Apps to track: numeric ID, App Store URL or bundle ID (optional) |
| `countries` | Two-letter store codes, default `us` |
| `topN` | Top apps returned per keyword, 0-200 (default 10; 0 = rank rows only) |
| `device` | `iphone`, `ipad` or `mac` |

Example input:
```json
{ "keywords": ["photo editor", "collage maker"], "appIds": ["389801252", "com.burbn.instagram"], "countries": ["us", "gb"], "topN": 5 }
```

## Output
One `rank` row per tracked app, keyword and country:
```json
{ "type": "rank", "keyword": "photo editor", "country": "us", "device": "iphone", "appId": "389801252", "bundleId": "com.burbn.instagram", "appName": "Instagram", "found": true, "rank": 14, "resultsChecked": 200, "rating": 4.7, "ratingCount": 28000000, "url": "https://apps.apple.com/us/app/instagram/id389801252", "checkedAt": "2026-12-14T20:00:00.000Z" }
```
One `top` row per app in the keyword's top list:
```json
{ "type": "top", "keyword": "photo editor", "country": "us", "device": "iphone", "rank": 1, "appId": "123456789", "appName": "Example Photo Editor", "bundleId": "com.example.photo", "developer": "Example Inc.", "genre": "Photo & Video", "price": 0, "currency": "USD", "rating": 4.8, "ratingCount": 150000, "version": "5.2", "updatedAt": "2026-12-01T08:00:00Z", "url": "https://apps.apple.com/us/app/example/id123456789" }
```
(Example values are illustrative.) An app that is not in the first 200 results gets `found: false` and `rank: null`.

**How ranks are measured:** positions come from Apple's official iTunes Search API. They follow App Store search closely but can differ by a few places from what you see on a phone, because the in-app search is personalised and includes ads and editorial cards.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~app-store-keyword-rank-tracker/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["photo editor"],"appIds":["389801252"],"countries":["us"],"topN":5}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/app-store-keyword-rank-tracker").call(run_input={"keywords": ["photo editor"], "appIds": ["389801252"], "countries": ["us"], "topN": 5})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/app-store-keyword-rank-tracker').call({ keywords: ['photo editor'], appIds: ['389801252'], countries: ['us'], topN: 5 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP
Flat input and flat rows, so an agent can call it as a tool through the Apify MCP server: "where does Duolingo rank for 'learn spanish' in the US?" becomes `{ "keywords": ["learn spanish"], "appIds": ["570060128"], "topN": 0 }`. Keywords with no results are free; when nothing is found at all the actor returns one free row with `valid: false` and the reason.

## Pricing
Pay per result: **$0.0005 per row** ($0.50 per 1,000 rank or top-app rows). Plus Apify's standard start event ($0.00005 per run). Errors, bad input and keywords without results are free. Example: 20 keywords x 3 tracked apps, `topN` 0 = 60 rows = $0.03.

Apple limits the API to about 20 searches a minute, so the actor paces itself: about 3 seconds per keyword and country.
