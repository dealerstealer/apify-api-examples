# App Store Top Charts Tracker: Ranks & Daily Changes

> Run it on Apify: https://apify.com/dealerstealer/app-store-top-charts-tracker (pay per result, no subscription). This repository holds usage examples and the output format.

**What it does:** reads Apple App Store top charts (top free, top paid, top grossing, new) for any country and category, and tells you what moved since your last run.
**What you get:** one JSON row per chart position: rank, previous rank, rank change, new entry flag, app name, App Store ID, bundle ID, developer, category, price, icon and app link.
**What it costs: $0.30 per 1,000 rows ($0.0003 per row). Apify start fee is tiny ($0.00005 per run).** Empty charts, errors and "app not in chart" rows are free.

Data comes from Apple's official public App Store RSS feeds. No login, no API key, no proxy, no browser.

## Why this one
- **Rank changes built in.** Every run remembers the last ranks, so each row has `previousRank`, `rankChange` (+5 = moved up five places) and `isNewEntry`. Turn on `onlyMovers` and you pay only for apps that moved.
- **Watch your own apps.** Put your app and your competitors in `watchApps` and get their positions across 20 countries and 3 charts in one run, plus a free row when an app drops out of a chart.
- **Cheap at scale.** Top 100 of 3 charts in 10 countries is 3,000 rows = $0.90.

## Who uses it
- App marketers and ASO teams checking daily chart positions
- Mobile game studios watching the games / top grossing charts in many countries
- Investors and analysts tracking which apps are rising
- AI agents answering "which finance apps are trending in Germany this week?"

## Input
| Field | What to put | Default |
|---|---|---|
| `countries` | Names or 2-letter codes: `us`, `UK`, `Germany`, `jp`, `br` ... Empty = the country of the links in `watchApps`, otherwise `us` | `["us"]` |
| `charts` | `top-free`, `top-paid`, `top-grossing`, `top-free-ipad`, `top-paid-ipad`, `top-grossing-ipad`, `new`, `new-free`, `new-paid`, `top-free-mac`, `top-paid-mac`, `top-grossing-mac` | `["top-free"]` |
| `genres` | `all` or names such as `games`, `finance`, `productivity`, `health-fitness`, `photo-video`, or Apple genre ids like `6014` | `["all"]` |
| `limit` | Positions per chart, 1-200 | `100` |
| `watchApps` | App Store IDs, `apps.apple.com` links or bundle IDs: only these apps are returned | - |
| `onlyMovers` / `minRankChange` | From the 2nd run: only new entries and apps that moved at least N places | `false` / `1` |
| `reportDropouts` | Add a row for each app that left the chart since last run | `false` |
| `stateKey` | Name of the rank memory; one per tracker | `default` |
| `failIfEmpty` | Fail the run when nothing is returned | `false` |

Example input (daily games tracker in 3 countries):
```json
{
  "countries": ["us", "gb", "de"],
  "charts": ["top-free", "top-grossing"],
  "genres": ["games"],
  "limit": 100,
  "onlyMovers": true,
  "minRankChange": 5,
  "stateKey": "games-daily"
}
```

Example input (watch your apps):
```json
{
  "countries": ["us", "gb", "fr", "de", "jp"],
  "charts": ["top-free", "top-grossing"],
  "genres": ["all", "productivity"],
  "limit": 200,
  "watchApps": ["https://apps.apple.com/us/app/notion/id1232780281", "com.todoist.ios"]
}
```

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`): they are read as the matching field here, and the last line of the run says how each one was read.

## Output
```json
{
  "country": "us",
  "chart": "top-grossing",
  "category": "games",
  "rank": 4,
  "previousRank": 9,
  "rankChange": 5,
  "isNewEntry": false,
  "appId": "1482155847",
  "bundleId": "com.example.game",
  "name": "Example Game",
  "developer": "Example Studio",
  "developerUrl": "https://apps.apple.com/us/developer/example/id123456789",
  "genre": "Games",
  "genreId": 6014,
  "price": 0,
  "currency": "USD",
  "releaseDate": "2025-03-12T00:00:00-07:00",
  "iconUrl": "https://is1-ssl.mzstatic.com/image/thumb/.../100x100bb.png",
  "appUrl": "https://apps.apple.com/us/app/example-game/id1482155847",
  "summary": "First 500 characters of the store description...",
  "source": "itunes-rss",
  "checkedAt": "2026-12-15T06:00:00.000Z"
}
```
On the first run `previousRank`, `rankChange` and `isNewEntry` are `null` (nothing to compare yet). A watched app that is not in a chart gives a free row with `"inChart": false`. A chart that cannot be read gives a free row `{"valid": false, "source": "...", "error": "..."}`.

## Run it from code
curl (returns rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~app-store-top-charts-tracker/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"countries": ["us"], "charts": ["top-free"], "genres": ["finance"], "limit": 25}'
```

Python:
```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/app-store-top-charts-tracker").call(run_input={
    "countries": ["us", "gb"],
    "charts": ["top-grossing"],
    "genres": ["games"],
    "limit": 50,
})
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(row.get("country"), row.get("rank"), row.get("rankChange"), row.get("name"))
```

## Use with AI agents / MCP
Add the actor as a tool in the Apify MCP server (`https://mcp.apify.com`) or call it from LangChain, n8n, Make or Zapier. Agent prompts that work well: "Which apps entered the US top 25 free games chart today?", "Where does app 1232780281 rank in productivity in the UK, Germany and Japan?". Keep `limit` at 25-50 for chat use; rows are flat JSON.

## Pricing
- **$0.0003 per chart row** ($0.30 per 1,000). Apify start fee is tiny ($0.00005 per run).
- Free: watched apps not in a chart, empty or unavailable charts, error rows.
- Example: daily top 100 of top free + top grossing in 5 countries = 1,000 rows = $0.30 per day.

## Notes
- Charts are Apple's own public feeds; they update several times a day. Apple's feeds go up to 200 positions per chart.
- Category charts use Apple genre ids (games 6014, finance 6015, productivity 6007, health-fitness 6013, education 6017, business 6000, entertainment 6016, social-networking 6005, photo-video 6008, shopping 6024, travel 6003, music 6011, utilities 6002, lifestyle 6012, news 6009, food-drink 6023, sports 6004, medical 6020, navigation 6010, weather 6001, reference 6006, books 6018, developer-tools 6026, graphics-design 6027).
- Need keyword search positions instead of charts? See our App Store Keyword Rank Tracker.
