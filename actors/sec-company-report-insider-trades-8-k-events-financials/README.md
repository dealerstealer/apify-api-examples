# SEC Company Report: Insider Trades, 8-K Events, Financials

**Run it on Apify:** https://apify.com/dealerstealer/sec-company-report-insider-trades-8-k-events-financials (pay per result, no subscription)

**Call this when you need recent insider trades (Form 4), 8-K events and key financials for US tickers/CIKs.** Input: a list of tickers or CIKs (`companies`). Output: one JSON item per company. Cost: $0.015 per company report; unknown tickers and bad inputs are free.

Give it a list of US stock tickers (or SEC CIK numbers). For each company you get **one clean JSON report** built from official SEC EDGAR data:

- **Insider trades (Form 4)**: who traded (name and role: CEO, Director, 10% owner...), buy or sell, shares, price, dollar value, shares held afterwards, plus a quick total of open-market buys vs. sales.
- **Recent 8-K events**: every material-event filing with each item code translated into plain English (for example `5.02` becomes "Director or executive left, joined, or pay changed", `2.02` becomes "Quarterly/annual results").
- **Key financials (XBRL)**: revenue, net income, cash, debt and shares outstanding for the last 4 quarters (configurable 1-8), plus trailing-12-month revenue and net income from the newest 4 consecutive quarters.

No API key, no scraping, no parsing XML yourself. One row per company, ready for a spreadsheet, a screener, or an AI agent.

## Who is it for

- Investors and traders who want a fast "what's going on with this company" snapshot.
- Analysts building watchlists or screeners on insider buying and material events.
- Developers and AI agents that need structured SEC data without dealing with EDGAR formats.

## Input

| Field | Type | Default | What it does |
|---|---|---|---|
| `companies` | list of strings | required | Tickers (`AAPL`, `BRK.B`), CIKs (`320193`, `CIK0000320193`) or company names (`Tesla, Inc.`). `BRK/B`, `$AAPL`, `NASDAQ:AMD`, sec.gov links and comma-separated lists work too. If a name fits several companies, a free row lists them with their tickers. Up to 500 per run (extra ones are listed in a free row). Duplicates are removed. |
| `includeInsiders` | boolean | `true` | Read recent Form 4 insider filings. |
| `maxInsiderFilings` | integer 0-40 | `10` | How many of the most recent Form 4 filings to read per company. |
| `includeEvents` | boolean | `true` | List recent 8-K filings. |
| `maxEvents` | integer 0-50 | `10` | How many recent 8-K filings to list. |
| `includeFinancials` | boolean | `true` | Add key financials from XBRL. |
| `periods` | integer 1-8 | `4` | How many latest quarters (or years, for annual-only filers) to return. |

Field names common in other Actors work too: `tickers`, `ticker`, `symbols`, `cik` and `companyName` are read as `companies`. The last line of the run says how each one was read.

Example:

```json
{ "companies": ["AAPL", "TSLA", "320193"], "maxInsiderFilings": 10, "maxEvents": 10, "periods": 4 }
```

## Output (one item per company, real example)

**Shortened:** real run on 15 Dec 2026 with `maxInsiderFilings: 3, maxEvents: 2, periods: 1`. The full row had 4 open-market sales (see the totals) and 2 8-K filings; below we show one of each to keep it short. The run took 6 seconds.

```json
{
  "input": "AAPL",
  "valid": true,
  "cik": "0000320193",
  "name": "Apple Inc.",
  "tickers": [
    "AAPL"
  ],
  "exchanges": [
    "Nasdaq"
  ],
  "industry": "Electronic Computers",
  "sic": "3571",
  "stateOfIncorporation": "CA",
  "fiscalYearEnd": "0925",
  "insiderTrades": {
    "form4FilingsChecked": 3,
    "openMarketBuys": {
      "count": 0,
      "shares": 0,
      "value": 0
    },
    "openMarketSales": {
      "count": 4,
      "shares": 114796,
      "value": 40491917
    },
    "transactions": [
      {
        "filed": "2026-11-30",
        "insider": "Khan Sabih",
        "roles": [
          "COO"
        ],
        "type": "stock",
        "security": "Common Stock",
        "date": "2026-11-25",
        "code": "S",
        "meaning": "Open-market sale",
        "direction": "disposed",
        "shares": 55000,
        "pricePerShare": 349.38,
        "value": 19215900,
        "sharesOwnedAfter": 1065919,
        "filingUrl": "https://www.sec.gov/Archives/edgar/data/320193/000114036126046128/0001140361-26-046128-index.htm"
      }
    ]
  },
  "events8K": [
    {
      "filed": "2026-11-02",
      "eventDate": "2026-11-02",
      "form": "8-K",
      "items": [
        {
          "code": "2.02",
          "meaning": "Quarterly/annual results (earnings release)"
        },
        {
          "code": "9.01",
          "meaning": "Financial statements and exhibits attached"
        }
      ],
      "url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000024/aapl-20261102.htm"
    }
  ],
  "financials": {
    "available": true,
    "mode": "quarterly",
    "currency": "USD",
    "periods": [
      {
        "periodEnd": "2026-09-26",
        "revenue": 114477000000,
        "netIncome": 30711000000,
        "cash": 36305000000,
        "debt": 78114000000,
        "sharesOutstanding": 14532259000,
        "q4DerivedFromAnnual": true
      }
    ],
    "conceptsUsed": {
      "revenue": "RevenueFromContractWithCustomerExcludingAssessedTax",
      "netIncome": "NetIncomeLoss",
      "cash": "CashAndCashEquivalentsAtCarryingValue",
      "debt": "LongTermDebt"
    }
  },
  "source": "SEC EDGAR (data.sec.gov submissions & XBRL companyfacts, Form 4 XML). U.S. government public data.",
  "generatedAt": "2026-12-15T20:45:13.767Z"
}
```

An unknown ticker returns `{ "input": "ZZZZQ", "valid": false, "error": "Unknown ticker or CIK ... Not charged." }`.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~sec-company-report-insider-trades-8-k-events-financials/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["AAPL"]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/sec-company-report-insider-trades-8-k-events-financials").call(run_input={"companies": ["AAPL"]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add this actor as a tool in any MCP client (Claude, Cursor, etc.) through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/sec-company-report-insider-trades-8-k-events-financials
```

The agent only needs one field. Example input:

```json
{ "companies": ["NVDA"] }
```

The actor runs with limited permissions, took 6 seconds for one company in our test run (start-up included), and returns compact JSON (default: 10 Form 4 filings, 10 8-K events, 4 quarters). Set `includeInsiders`, `includeEvents` or `includeFinancials` to `false` to make the output even smaller. Errors come back as data (`valid: false` + `error`), never as a failed run.

## Pay per request from AI agents

AI agents can run this Actor and pay per request **without an Apify account**. The agent buys a prepaid Apify token from [Apify AGI](https://agi.apify.com) using **x402** (USDC on Base or Solana), MPP, Skyfire or a US card (minimum $1, hard spend cap, valid 14 days), then calls this Actor like any HTTP API. This Actor runs with limited permissions, so prepaid tokens work.

The agent pays only the per-event price shown in Pricing ($0.015 per company report) plus a $0.00005 start fee. Add `maxTotalChargeUsd` to cap one run.

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~sec-company-report-insider-trades-8-k-events-financials/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_PREPAID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies":["AAPL","TSLA"]}'
```

Guide: [Apify agentic payments](https://docs.apify.com/agents/payments) and [x402 on Apify](https://docs.apify.com/integrations/x402).

## Pricing

Pay per result: **$0.015 per company report** (event `company-report`), plus Apify's standard run start fee of **$0.00005** per run.

You are **not charged** for:
- unknown tickers or CIKs,
- companies where SEC was temporarily unavailable (the row says so and you can rerun it),
- ETFs, mutual funds and CIKs of individual people (no company data to report),
- the same company entered twice in one run (for example `AAPL` and `320193`): you pay for it once.

100 companies cost $1.50 (+ $0.00005 start fee). You can set a maximum charge per run in Apify; the actor stops when it is reached.

## Data source and how it works

All data comes from the official SEC EDGAR APIs: `data.sec.gov/submissions` (filing list), `data.sec.gov/api/xbrl/companyfacts` (financials) and the Form 4 XML files in the EDGAR archive. This is US government public data. The actor follows the SEC fair-access policy: it identifies itself with a declared User-Agent and stays below 10 requests per second. Measured speed: the example run above (1 company) took 6 seconds including start-up; each extra company adds a few SEC requests.

## Good to know (honest limits)

- **Financials are "as tagged" in XBRL.** Companies label numbers differently. The `conceptsUsed` field shows which tag each value came from. If a company does not tag a single total for debt (for example Berkshire Hathaway), `debt` is `null` rather than a guess. When only the non-current and current parts are tagged, `debt` is their sum and `conceptsUsed.debt` shows both tags. When only a single instrument is tagged (for example `SeniorNotes`), `debt` can be less than total debt. Some companies tag only the non-current part, or only revenue from customer contracts: check `conceptsUsed` when a number looks lower than in the press release.
- **Q4 is often derived.** Many companies report Q4 only inside the annual report. In that case Q4 = full year minus the first three quarters, marked `q4DerivedFromAnnual: true`.
- **Foreign companies** (for example TSM) file 20-F/6-K instead of 10-Q/8-K: they may have no 8-K events, annual-only financials (`mode: "annual"`), figures in their home currency (one currency per report, see `currency`), and older XBRL data. A `staleWarning` tells you when the newest tagged data is old.
- **Insider data covers the most recent Form 4 filings** you ask for (default 10, max 40), not the full history. Option exercises, grants and tax withholding are included and labeled, so look at `code`/`meaning` (`P` = open-market buy, `S` = open-market sale) for real buying and selling. If an amended filing (4/A) repeats a trade, the older row is marked `replacedByAmendment: true` and the totals count the trade once. `withoutPrice` in the totals = trades filed without a price, so their dollar value is not included.
- **8-K items are SEC item codes**, translated into plain English. For the details, open the `url` to read the filing.
- Only companies that file with the SEC are covered. **ETFs and mutual funds** (for example SPY, VOO) and **CIKs of individual people** (insiders such as executives) have no company filings of this kind: they come back as `valid: false` and are **not charged**.
- **Nothing fetched = nothing charged.** If all sections are turned off (or the filing counts are 0 with financials off), you get one `valid: false` row. If your *max charge per run* is reached, one free row lists the companies that were not processed. If SEC is unavailable (3 errors in a row), the run stops and the remaining companies come back as free `valid: null` rows so you can rerun them later.

## Not investment advice

This actor reformats public SEC filings. It does not give buy/sell recommendations. Always check the original filing (links included) before making decisions.

## Support

Questions or a ticker that looks wrong? Open an issue on the actor page.
