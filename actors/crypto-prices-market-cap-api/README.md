# Crypto Prices & Market Cap API (Apify actor)

Live cryptocurrency market data as clean JSON: price in USD and BTC, market cap, 24h volume, 1h/24h/7d change and supply for 10,000+ coins. Modes: top coins, top gainers, top losers, your own tickers, global market stats. No API key.

**Run it on Apify:** https://apify.com/datatools_lab/crypto-prices-market-cap-api

**Price:** $0.50 per 1,000 coins ($0.0005 per coin). Errors, unknown tickers and empty results are free.

## Who uses it
- Portfolio trackers, dashboards and spreadsheets that need a scheduled price table
- Alert bots for top gainers and losers above a market-cap floor
- AI agents and trading bots that need price and market-cap context

## Input
| Field | Notes |
|---|---|
| `mode` | `top` (default, by market cap), `gainers`, `losers`, `symbols` (your tickers) or `global` (one row of market stats) |
| `symbols` | For `symbols` mode: tickers or slugs - `BTC`, `ETH`, `SOL`, `dogecoin`. If several coins share a ticker, the highest-ranked one is returned |
| `limit` | Coins to return for top, gainers and losers. Default 100, max 5,000 |
| `scanTopN` | Gainers/losers are picked among the top N coins by market cap (default 500); for tickers, how deep to search (default 2,000) |
| `minMarketCapUsd` | Skip coins below this market cap. 0 = no limit |
| `minVolume24hUsd` | Skip coins below this 24h volume. 0 = no limit |
| `failIfEmpty` | Fail the run instead of returning a free error row (for pipelines) |

## Examples
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~crypto-prices-market-cap-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode":"symbols","symbols":["BTC","ETH","SOL"]}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/crypto-prices-market-cap-api").call(run_input={"mode": "symbols", "symbols": ["BTC", "ETH", "SOL"]})
for c in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(c["symbol"], c["priceUsd"], c["change24hPct"])
```
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/crypto-prices-market-cap-api').call({"mode": "symbols", "symbols": ["BTC", "ETH", "SOL"]});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Output
```json
{
  "rank": 1,
  "symbol": "BTC",
  "name": "Bitcoin",
  "slug": "bitcoin",
  "priceUsd": 100000.5,
  "priceBtc": 1,
  "change1hPct": 0.05,
  "change24hPct": -1.47,
  "change7dPct": -1.07,
  "marketCapUsd": 1900000000000,
  "volume24hUsd": 3997655362.95,
  "circulatingSupply": 19000000,
  "totalSupply": 19000000,
  "maxSupply": 21000000,
  "fullyDilutedUsd": 2100010500000,
  "updatedAt": "2026-12-14T19:00:00.000Z",
  "url": "https://www.coinlore.com/coin/bitcoin"
}
```
Values above illustrate the shape. `fullyDilutedUsd` is computed as price x max supply. `global` mode returns one row: `kind`, `coinsCount`, `activeMarkets`, `totalMarketCapUsd`, `totalVolume24hUsd`, `btcDominancePct`, `ethDominancePct`, `marketCapChange24hPct`, `volumeChange24hPct`. When nothing is found, the actor returns one free row with `valid: false` and the reason.

Get an Apify token at https://console.apify.com/account/integrations. Data source: CoinLore public API. Not financial advice.
