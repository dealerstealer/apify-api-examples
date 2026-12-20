# Google Play App Tracker API (installs, rating, update date, What's new)

Track Android apps on Google Play from code: installs tier, rating, ratings count, last update date, What's new, category, price, ads and Editors' Choice, with **changes since your last run**.

**Run it on Apify:** https://apify.com/datatools_lab/crypto-prices-market-cap-api
**Price:** $0.50 per 1,000 apps (+$0.00005 per run start). The Apify URL slug is historical; the actor is the Google Play tracker. You need a free Apify account and its API token.

**Track any list of Android apps on Google Play and get clean JSON: installs, rating, ratings count, last update date, What's new text, category, price, ads, in-app purchases and Editors' Choice — plus exactly what changed since your last run.**

- **Price: $0.50 per 1,000 apps** ($0.0005 per app checked) plus a $0.00005 start event. Not-found apps, errors and unchanged apps in only-changed mode are free.
- **Input:** package names like `com.spotify.music` or Google Play URLs.
- **Output:** one row per app with `changedFields` and `changes` (old → new) for scheduled monitoring.

## Who uses it

- **App marketers and ASO teams** watching competitors: when did they ship an update, what did they write in What's new, did their rating drop?
- **Investors and analysts** tracking install tiers (1M+ → 5M+) and ratings of a portfolio of apps.
- **Agencies and app studios** that report on their own apps every day or week.
- **AI agents** that need fresh Google Play facts about an app in one call.

## Why this tracker

| | This actor | Typical Google Play scrapers |
|---|---|---|
| Price per app | **$0.0005** | $0.0003 – $0.0007 |
| Start fee | **$0.00005** | up to $0.01 per run |
| Change tracking (`changedFields`, `changes`) | **yes, built in** | usually not |
| Only-changed mode (pay only for apps that changed) | **yes** | usually not |

## Input

| Field | Type | Description |
|---|---|---|
| `apps` | array of strings | Package names (`com.duolingo`) or Google Play app URLs. Up to 1,000 per run. **Required.** |
| `country` | string | Two-letter Google Play country (US, GB, DE, IN...). Default `US`. |
| `onlyChanged` | boolean | Return and charge only apps that are new to the tracker or changed since the previous run. Default `false`. |

### Example input

```json
{
  "apps": ["com.spotify.music", "https://play.google.com/store/apps/details?id=com.duolingo"],
  "country": "US",
  "onlyChanged": false
}
```

## Output

Real row from a check on Dec 19, 2026 (description shortened):

```json
{
  "valid": true,
  "appId": "com.spotify.music",
  "url": "https://play.google.com/store/apps/details?id=com.spotify.music",
  "title": "Spotify: Music and Podcasts",
  "developer": "Spotify AB",
  "rating": 4.3,
  "ratingsCount": 36794172,
  "ratingsCountText": "36.8M",
  "installs": "1B+",
  "installsMin": 1000000000,
  "updatedOn": "2026-12-15",
  "genre": "Music & Audio",
  "categoryId": "MUSIC_AND_AUDIO",
  "contentRating": "Teen",
  "free": true,
  "price": 0,
  "containsAds": true,
  "inAppPurchases": true,
  "editorsChoice": true,
  "summary": "Listen to songs, play podcasts, create playlists and discover music you'll love",
  "whatsNew": "We're always making changes and improvements to Spotify. To make sure you don't miss a thing, just keep your Updates turned on.",
  "descriptionLength": 3856,
  "description": "With the Spotify music and podcast app, you can play millions of songs...",
  "icon": "https://play-lh.googleusercontent.com/...",
  "country": "US",
  "isNew": false,
  "changedFields": ["rating", "updatedOn"],
  "changes": { "rating": { "from": 4.4, "to": 4.3 }, "updatedOn": { "from": "2026-12-08", "to": "2026-12-15" } },
  "previousCheckedAt": "2026-12-18T12:00:00.000Z",
  "checkedAt": "2026-12-19T12:00:00.000Z"
}
```

On the first check of an app `isNew` is `true` and `changes` is empty. The `changes` values above illustrate a second run.

A failed lookup returns a free row like `{"valid": false, "appId": "com.example.missing", "httpStatus": 404, "error": "App not found in Google Play for country US ..."}`.

`ratingsCount` is the exact ratings count from the page data when Google Play includes it (36,794,172 for Spotify on Dec 19, 2026); otherwise the rounded number shown on the page (36.8M → 36,800,000). `installs` is Google Play's public install tier (for example `1B+`); `installsMin` is that tier as a number.

## Run it with the API

### curl

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~crypto-prices-market-cap-api/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apps":["com.spotify.music","com.duolingo"],"country":"US"}'
```

### Python

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/crypto-prices-market-cap-api").call(
    run_input={"apps": ["com.spotify.music", "com.duolingo"], "onlyChanged": True}
)
for app in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(app["appId"], app.get("installs"), app.get("rating"), app.get("changedFields"))
```

### Node.js

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/crypto-prices-market-cap-api').call({
  apps: ['com.spotify.music', 'com.duolingo'],
  onlyChanged: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const app of items) console.log(app.appId, app.installs, app.rating, app.changedFields);
```

### Daily monitoring

Create a Schedule in Apify Console (for example every day at 08:00), turn on `onlyChanged`, and connect a webhook, Slack, Google Sheets or email integration. You only pay for apps that actually changed.

## Use with AI agents / MCP

This actor works as a tool in the Apify MCP server, so Claude, Cursor or any MCP client can call it:

```
https://mcp.apify.com?tools=datatools_lab/crypto-prices-market-cap-api
```

Example prompt: *"Check com.spotify.music and com.duolingo on Google Play and tell me which one updated this week."*

## Pricing

Pay per event: **$0.0005 per app checked = $0.50 per 1,000 apps**, plus $0.00005 per run start. 10,000 app checks cost $5.00. Errors, not-found apps and unchanged apps in only-changed mode are free. Set a maximum cost per run in Apify Console to stay in budget.

## FAQ

**Does it scrape reviews?** No. It reads only the public app detail page, which Google Play's robots.txt allows. Review pages and search are not used.

**Which data source?** The public, logged-out Google Play app page (`play.google.com/store/apps/details`). No login, no proxies.

**Why is `version` missing?** Google Play does not show the version number in the page HTML any more; `updatedOn` and `whatsNew` tell you when and what changed.

**Is developer contact data included?** No. The actor does not collect emails, phone numbers or addresses.

---
Made by Micro-API Lab. Issues and ideas welcome.
