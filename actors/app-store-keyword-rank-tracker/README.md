# App Store Keyword Rank Tracker & iOS App Search API

**Run it on Apify:** https://apify.com/dealerstealer/app-store-keyword-rank-tracker

App Store keyword rank tracker for ASO: give keywords and your app IDs and get the position of each app in App Store search (up to the first 200 results) for every keyword and country, plus the top apps per keyword with rating, review count, price and developer. On a schedule it can return only the ranks that changed. Works for iPhone, iPad and Mac apps. Official Apple iTunes Search API, no login, no browser, no proxy.

**Price: $0.50 per 1,000 rows ($0.0005 per rank or top-app row).** Keywords without results, errors, bad input and apps that are not sold in a country are free.

## What you can use it for
- Daily or weekly keyword ranking reports for your iOS app and its competitors
- ASO keyword research: who ranks in the top 10 for a keyword and how strong they are (ratings, review counts)
- Rank checks in many countries in one run
- App search for AI agents: "which apps come up for 'habit tracker' in Germany?"

## Input
| Field | Notes |
|---|---|
| `keywords` | Search terms, e.g. `photo editor` (required, up to 500). One per line or separated by commas. `Photo Editor` and `photo editor` count as one |
| `appIds` | Apps to track: app name (`Duolingo`), numeric ID, App Store app link or bundle ID (optional, up to 50). A name without one clear match is skipped for free and the row suggests IDs. Developer page links are not accepted |
| `countries` | Country names or two-letter codes: `us`, `Germany`, `UK` (up to 60). Empty = the country of your App Store links (`apps.apple.com/de/...` = `de`), otherwise `us` |
| `topN` | Top apps returned per keyword, 0-200 (default 10; 0 = rank rows only) |
| `device` | `iphone`, `ipad` or `mac` |
| `compareWithLastCheck` | Adds the previous rank and the move to every row (default off) |
| `onlyChanges` | Returns and bills only what moved since the last check (default off) |
| `monitorName` | Separate memory for each schedule, e.g. `daily-us` (optional) |

Field names of other App Store tools work too: `searchTerms`, `queries`, `apps`, `country`, `storefront` and `maxItems` are read as the matching field here, and the last line of the run says so.

Example input:
```json
{ "keywords": ["photo editor", "collage maker"], "appIds": ["389801252", "com.duolingo.DuolingoMobile"], "countries": ["us", "gb"], "topN": 5 }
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
(Example values are illustrative.) An app that is sold in that country but is not in the results Apple returned gets a paid row with `found: false` and `rank: null`; `resultsChecked` says how many apps were checked (Apple often returns a little under 200).

Free rows have `valid: false` and an `error` text: a skipped app or country, an app that is not in that country's store, a keyword with no apps, or a search Apple did not answer. If you only want results, keep rows where `type` is set.

The same app given twice (ID and bundle ID) is checked and billed once. If a run is interrupted and restarted, finished searches are not repeated or billed again.

**How ranks are measured:** positions come from Apple's official iTunes Search API. They follow App Store search closely but can differ by a few places from what you see on a phone, because the in-app search is personalised and includes ads and editorial cards.

## Daily rank tracking: pay only for changes
Save the input as an Apify task, add a schedule and set `onlyChanges` to `true`. The first run returns every rank. Each later run returns only tracked apps whose rank moved and apps that are new in the top list. Unchanged rows are left out and are free; if nothing moved you get one free row that says so.
```json
{ "keywords": ["learn spanish", "language learning"], "appIds": ["Duolingo", "Babbel"], "countries": ["US", "Germany"], "topN": 10, "onlyChanges": true, "monitorName": "daily" }
```
Rows then carry four more fields (example values):
```json
{ "type": "rank", "keyword": "learn spanish", "country": "us", "appName": "Duolingo: Learn Languages", "rank": 2, "previousRank": 5, "rankChange": 3, "change": "up", "previousCheckedAt": "2026-12-25T08:00:00.000Z" }
```
`rankChange` is positive when the app climbed. `change` is `first check`, `up`, `down`, `same`, `entered`, `dropped out` or `still not found` for tracked apps, and `new in top` for apps that just joined the top list. Use `compareWithLastCheck` instead if you want all rows with these fields. If your max cost per run cuts a check short, the rows you already got are not billed again: the next run returns the rest. The ranks are kept in a storage named `app-store-keyword-rank-history` in your own Apify account.

## Run from code
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~app-store-keyword-rank-tracker/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["photo editor"],"appIds":["389801252"],"countries":["us"],"topN":5}'
```
```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/app-store-keyword-rank-tracker").call(run_input={"keywords": ["photo editor"], "appIds": ["389801252"], "countries": ["us"], "topN": 5})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

```js
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/app-store-keyword-rank-tracker').call({ keywords: ['photo editor'], appIds: ['389801252'], countries: ['us'], topN: 5 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP
Flat input and flat rows, so an agent can call it as a tool through the Apify MCP server: "where does Duolingo rank for 'learn spanish' in the US?" becomes `{ "keywords": ["learn spanish"], "appIds": ["570060128"], "topN": 0 }`. Keywords with no results are free; when nothing is found at all the actor returns one free row with `valid: false` and the reason.

## Pricing
Pay per result: **$0.0005 per row** ($0.50 per 1,000 rank or top-app rows). Plus Apify's standard start event ($0.00005 per run). Errors, bad input, keywords without results and apps missing from a country's store are free. Example: 20 keywords x 3 tracked apps, `topN` 0 = 60 rows = $0.03.

Apple limits the API to about 20 searches a minute, so the actor paces itself: about 3 seconds per keyword and country. A run stops after 10 minutes by default, which is enough for about 170 searches (keywords x countries). For more, raise the timeout in the run options. A run that comes close to its limit stops cleanly, tells you so and does not bill the searches it did not make.
