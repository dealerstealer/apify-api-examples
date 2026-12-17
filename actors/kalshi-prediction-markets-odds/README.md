# Kalshi Prediction Market Odds (Apify actor)

Get Kalshi prediction markets by category, keyword or ticker as clean JSON: implied probability, yes/no bid and ask, last price, 24h move, volume, open interest, close time and result. Uses Kalshi's official public market-data API - no API key, no login.

**Run it on Apify:** https://apify.com/datatools_lab/kalshi-prediction-markets-odds

**Price:** $0.50 per 1,000 markets ($0.0005 per market). Errors and empty results are free.

## Who uses it
- Traders and researchers taking daily snapshots of implied probabilities
- Newsletter and dashboard authors tracking election, Fed, crypto and sports odds
- Developers giving live event odds to AI agents; backtests on settled markets

## Input
| Field | Notes |
|---|---|
| `categories` | Words matched against the event category: Economics, Politics, Sports, Crypto, Climate. Empty = all |
| `keywords` | Words matched against title, outcome and tickers: Fed, Bitcoin, election |
| `seriesTickers` | Kalshi series, e.g. `KXFED`, `KXBTC`, `KXHIGHNY` - the fastest way to get one market family |
| `eventTickers` | Exact event tickers, returned with all their markets |
| `marketTickers` | Exact market tickers |
| `status` | `open` (default, live odds), `closed`, `settled` or `all` |
| `minVolume` | Skip markets with fewer contracts traded. 0 = no limit |
| `onlyPriced` | Skip markets with no bid/ask and no last trade |
| `sortBy` | `volume24h` (default), `volume`, `openInterest`, `closeTime` |
| `maxMarkets` | Limit of rows returned. Default 100, max 20,000 |
| `maxPages` | Pages of 200 events to scan. Default 40; raise it for a full scan |
| `failIfEmpty` | Fail the run instead of returning a free error row (for pipelines) |

## Examples
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~kalshi-prediction-markets-odds/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"seriesTickers":["KXFED"],"maxMarkets":20}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/kalshi-prediction-markets-odds").call(run_input={"seriesTickers": ["KXFED"], "maxMarkets": 20})
for m in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(m["ticker"], m["outcome"], m["impliedProbability"], m["volume24h"])
```
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/kalshi-prediction-markets-odds').call({"seriesTickers": ["KXFED"], "maxMarkets": 20});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Output
```json
{
  "ticker": "KXFED-27JAN-T4.25",
  "eventTicker": "KXFED-27JAN",
  "seriesTicker": "KXFED",
  "category": "Economics",
  "eventTitle": "Fed decision in January?",
  "title": "Will the Fed cut rates in January?",
  "outcome": "Cut 25bps",
  "status": "active",
  "impliedProbability": 0.57,
  "yesBid": 0.56,
  "yesAsk": 0.58,
  "noBid": 0.42,
  "noAsk": 0.44,
  "lastPrice": 0.57,
  "change24h": 0.07,
  "volume": 1200,
  "volume24h": 300,
  "openInterest": 900,
  "liquidityUsd": 15000,
  "openTime": "2026-12-01T15:00:00Z",
  "closeTime": "2027-01-27T19:00:00Z",
  "expirationTime": "2027-01-27T19:00:00Z",
  "result": null,
  "rules": "...",
  "url": "https://kalshi.com/markets/kxfed"
}
```
Values above illustrate the shape. Prices are in dollars from 0 to 1, so `0.57` = 57 cents = 57% implied. `impliedProbability` is the bid/ask midpoint when the spread is 10 cents or less, otherwise the last traded price. `change24h` is last price minus the previous price. When nothing matches, the actor returns one free row with `valid: false` and the reason.

Get an Apify token at https://console.apify.com/account/integrations. Not affiliated with Kalshi; not financial advice.
