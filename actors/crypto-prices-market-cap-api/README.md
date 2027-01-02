# Google Play App Tracker API: exact installs, rating, version, changes

**Run it on Apify:** https://apify.com/datatools_lab/crypto-prices-market-cap-api (you need a free Apify account and its API token)

**Give it a list of Android apps and get one clean JSON row per app: exact installs, rating with the stars breakdown, version, last update, What's new, price, screenshots, and what changed since your last run.** Many countries in one run. No login, no proxies.

- **Price: $0.50 per 1,000 apps** ($0.0005 per app and country), plus Apify's $0.00005 run start. Not-found apps, errors and unchanged apps in only-changed mode are free.
- **Input:** package names (`com.spotify.music`) or Google Play links.
- **Exact installs, not only "5M+":** `installsExact`, plus average installs per day since release and per day since your last check.
- **Changes built in:** `changedFields` and `changes` with the old and the new value.

## Who uses it

- **App marketers and ASO teams**: when did a competitor ship an update, what does What's new say, did the rating drop, did the icon, screenshots or description change?
- **Investors and analysts**: installs per day and ratings for a portfolio of apps.
- **Agencies and app studios**: a daily or weekly report per app and country, with local prices and ratings.
- **AI agents**: fresh Google Play facts about an app in one call.

## Input

| Field | Type | Description |
|---|---|---|
| `apps` | array | Package names or Google Play links, up to 1,000 per run. Several in one line, separated by commas, work too. **Required.** |
| `countries` | array | Codes or English names: `US`, `Germany`, `UK`. Up to 50. One row (and one charge) per app and country. Empty = the country in the link (`&gl=DE`), otherwise US. |
| `onlyChanged` | boolean | Return and charge only apps that are new to the tracker or changed since they were last returned. |
| `watchFields` | array | Which fields count as a change, for example `["version", "updatedOn"]`. Empty = all except the ratings count and exact installs, which move every day. |
| `trackerName` | string | Separate memory for each schedule, for example `client-a daily`. |
| `country` | string | One country; used only when `countries` is empty. |

### Example input

```json
{
  "apps": ["com.chucklefish.stardewvalley", "https://play.google.com/store/apps/details?id=com.duolingo"],
  "countries": ["US", "Germany"],
  "onlyChanged": false
}
```

## Output

A real row from December 27, 2026 (long texts and links shortened):

```json
{
  "valid": true,
  "appId": "com.chucklefish.stardewvalley",
  "country": "DE",
  "title": "Stardew Valley",
  "developer": "ConcernedApe",
  "installs": "5M+",
  "installsExact": 7455268,
  "installsPerDayLifetime": 2620,
  "installsPerDay": null,
  "installsDelta": null,
  "rating": 4.5,
  "ratingExact": 4.526,
  "ratingsCount": 205168,
  "ratingsCountText": "190K",
  "ratingsCountDelta": null,
  "reviewsCount": 2791,
  "ratingsByStar": { "1": 13359, "2": 5116, "3": 8527, "4": 11369, "5": 166738 },
  "version": "1.6.15.3",
  "updatedOn": "2026-06-26",
  "daysSinceUpdate": 184,
  "releasedOn": "2019-03-13",
  "minAndroid": "5.0",
  "targetSdk": 35,
  "price": 4.69,
  "currency": "EUR",
  "free": false,
  "inAppPurchases": false,
  "inAppPriceRange": null,
  "containsAds": false,
  "editorsChoice": true,
  "genre": "Simulation",
  "categoryId": "GAME_SIMULATION",
  "contentRating": "USK: Ages 6+",
  "whatsNew": "-Various bug...",
  "summary": "The smash hi...",
  "description": "Stardew Vall...",
  "icon": "https://play-lh.googleusercontent.com/...",
  "screenshots": ["https://play-lh.googleusercontent.com/..."],
  "isNew": true,
  "changedFields": [],
  "changes": {},
  "previousCheckedAt": null
}
```

On a later run a change looks like this (illustration): `"changedFields": ["version"], "changes": { "version": { "from": "1.6.15.3", "to": "1.6.16" } }`.

An app that is not in the store of that country gives a free row: `{"valid": false, "appId": "...", "country": "IN", "httpStatus": 404, "error": "..."}`.

**Good to know**

- `installsExact` and `ratingsCount` are worldwide numbers. `rating`, `ratingsByStar`, `reviewsCount` and `price` belong to the country. `ratingsCountText` is the label printed on that country's page.
- `installsPerDay` needs a check made at least 12 hours earlier.
- `version` and `minAndroid` are `null` when Google Play itself says that they vary by device (Duolingo, for example).
- The page is read in English. The description is cut at 2,000 characters.

## Daily monitoring

Create a Schedule in Apify Console, turn on `onlyChanged`, set a `trackerName` and connect Slack, email, Google Sheets or a webhook. You pay only for apps that changed. The first run returns every app once.

A run stops after 10 minutes by default. Whatever was not reached is counted in a free row and not charged; for long lists raise the run timeout or split the list. The same goes for your maximum cost per run: a change that was cut off by the limit comes back in the next run.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~crypto-prices-market-cap-api/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apps":["com.spotify.music","com.duolingo"],"countries":["US"]}'
```

**Python**

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/crypto-prices-market-cap-api").call(
    run_input={"apps": ["com.spotify.music", "com.duolingo"], "onlyChanged": True, "trackerName": "daily"}
)
for app in client.dataset(run.default_dataset_id).iterate_items():
    print(app["appId"], app.get("installsExact"), app.get("rating"), app.get("changedFields"))
```

**Node.js**

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/crypto-prices-market-cap-api').call({
  apps: ['com.spotify.music', 'com.duolingo'],
  countries: ['US', 'Germany'],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((a) => [a.title, a.country, a.price, a.currency, a.installsExact]));
```

The address says "crypto-prices" because this listing used to be another tool; it is the Google Play tracker now.

## Use with AI agents / MCP

Add the actor to Claude, Cursor or any MCP client:

```
https://mcp.apify.com?tools=datatools_lab/crypto-prices-market-cap-api
```

Example prompt: *"Check com.spotify.music and com.duolingo on Google Play and tell me which one was updated this week."*

## Pricing

**$0.0005 per app and country = $0.50 per 1,000**, plus $0.00005 per run start. 100 apps in 3 countries cost $0.15. Set a maximum cost per run in Apify Console to stay in budget.

## FAQ

**Does it collect reviews?** No, only the app page. For iOS reviews see [App Store Reviews Scraper](https://apify.com/datatools_lab/app-store-reviews-scraper).

**Can I type an app name?** No. Open the app on Google Play and copy the link, so you never pay for the wrong app.

**Where does the data come from?** The public, logged-out Google Play app page. No login and no proxies.

**Is developer contact data included?** No emails, phone numbers or addresses.
