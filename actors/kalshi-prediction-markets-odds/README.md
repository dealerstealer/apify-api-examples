# Google Trends Trending Now: many countries in one run, only new trends

**Run it on Apify:** https://apify.com/datatools_lab/kalshi-prediction-markets-odds

The Apify address keeps an older name; the actor is the Google Trends "Trending Now" tool described here. You need a free Apify account and its API token.


**Get what people are searching for right now on Google, for up to 60 countries or US states in one run. Each row has the search term, traffic, start time, linked news stories and the other places where the same search is trending.**

- **Price: $0.50 per 1,000 trends** ($0.0005 per row) plus Apify's $0.00005 start fee per run. Errors and empty results are free.
- **Only-new mode:** schedule it hourly and get only trends you have not seen, so you never pay twice for the same trend.
- **Official public feed only:** reads the RSS export of Google's Trending Now page. No login, API key, proxy or browser.

**Good to know before you run it:** Google's feed holds the 10 latest trends per place. One run over 20 countries gives up to 200 rows. To collect more per country, schedule the actor hourly with `onlyNew`. It does not return interest-over-time charts or related queries.

## Who uses it

- News and social teams that need an alert when a topic starts trending in their country.
- SEO and content teams looking for fresh topics, with the news stories behind each one.
- Marketers and analysts comparing countries: `alsoTrendingIn` shows a topic spreading across borders.
- AI agents that need "what is trending in Brazil right now" as clean JSON.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `geos` | list of strings | `US` | Country codes (`US`, `GB`, `DE`), country names (`Germany`), regions (`US-CA`) or links to the Trending Now page (its country and time window are used). Up to 60. Google has no trending feed for some places (for example China and Luxembourg); these are free and listed in `PROBLEMS`. |
| `onlyNew` | boolean | `false` | Return only trends not returned before with the same `stateKey`. |
| `keywords` | list of strings | empty | Keep trends whose term or news headline contains one of the words. |
| `minTraffic` | integer | `0` | Keep trends with at least this many searches. |
| `startedWithinHours` | integer | `0` | Keep trends that started in the last N hours. |
| `maxResults` | integer | `600` | Upper limit of rows returned and paid. |
| `stateKey` | string | `default` | Separate memory for each monitor. |

### Example input

```json
{ "geos": ["US", "GB", "CA", "AU"], "onlyNew": true, "minTraffic": 500, "stateKey": "english-hourly" }
```

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output

One row per trend and place:

```json
{
  "valid": true,
  "geo": "US-CA",
  "trend": "ana de armas",
  "approxTraffic": "100+",
  "trafficMin": 100,
  "startedAt": "2026-12-23T14:00:00.000Z",
  "minutesSinceStart": 44,
  "news": [
    { "title": "Ana De Armas' 8 R-Rated & NC-17 Movies, Ranked From Worst To Best", "source": "ScreenRant", "url": "https://screenrant.com/ana-de-armas-r-rated-nc-17-movies-ranked-worst-best/" }
  ],
  "imageUrl": "https://encrypted-tbn3.gstatic.com/images?q=...",
  "exploreUrl": "https://trends.google.com/trends/explore?q=ana%20de%20armas&geo=US-CA",
  "rankInGeo": 5,
  "alsoTrendingIn": [],
  "placesCount": 1,
  "scrapedAt": "2026-12-23T14:44:30.000Z"
}
```

`trafficMin` is Google's rounded figure as a number, so you can sort and filter. `rankInGeo` orders the trends in the feed by traffic. `alsoTrendingIn` compares the places you asked for in the same run.

If nothing matches, the run returns one free row `{"valid": false, "error": "..."}` that says why. Places that could not be read are listed in the `PROBLEMS` record of the key-value store.

## How much does it cost?

| Run | Rows, at most | Cost, at most |
|---|---|---|
| 1 country | 10 | $0.0051 |
| 20 countries | 200 | $0.100 |
| 60 countries | 600 | $0.300 |

With `onlyNew`, repeat runs cost less because known trends are skipped.

## Run it from code

**curl**

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~kalshi-prediction-markets-odds/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"geos":["US","GB"]}'
```

**Python**

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("datatools_lab/kalshi-prediction-markets-odds").call(run_input={"geos": ["US", "BR", "IN"], "onlyNew": True})
for t in client.dataset(run.default_dataset_id).iterate_items():
    print(t.get("geo"), t.get("trend"), t.get("approxTraffic"), t.get("alsoTrendingIn"))
```

**Node.js**

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('datatools_lab/kalshi-prediction-markets-odds').call({ geos: ['US', 'DE'], minTraffic: 1000 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use with AI agents / MCP

Add this actor as a tool through the Apify MCP server (`https://mcp.apify.com`) in Claude, Cursor or any MCP client, then ask: "What is trending in the UK and Ireland right now, and which news stories explain it?"

## Tips

- Schedule it hourly with `onlyNew: true` and connect Slack, a webhook or Google Sheets for alerts.
- Use a separate `stateKey` for each schedule.
- The Store URL keeps an older name (`kalshi-prediction-markets-odds`); this is the Google Trends monitor.
- This actor is not affiliated with Google.
