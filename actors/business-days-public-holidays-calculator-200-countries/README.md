# Business Days & Public Holidays Calculator (200+ Countries)

**Run it on Apify:** https://apify.com/dealerstealer/business-days-public-holidays-calculator-200-countries (pay per result, no subscription)

Call this when you need to know a deadline or due date in working days, how many working days are between two dates, whether a date is a public holiday, or the public holidays of a country/state for a year. Input: a list of requests like `{"operation":"addBusinessDays","country":"US","date":"2026-12-24","days":5}`. Output: one JSON item per request (e.g. `"resultDate":"2027-01-04"` plus the holidays it skipped). Cost: **$0.0005 per calculation** ($0.50 per 1,000); invalid requests are free.

Works offline from two open-source calendars ([date-holidays](https://github.com/commenthol/date-holidays) and [holidays](https://github.com/vacanza/holidays)): 214 countries and territories and their states/regions (US states, German Länder, UK nations, Canadian provinces, Australian states, ...). No API key, nothing is sent anywhere, runs in seconds. Rows come back in the order of your requests.

**Working weekends are handled.** In China, Taiwan, Russia, Hungary, Vietnam and others some Saturdays and Sundays are official working days in exchange for a longer holiday. Example: 3 business days after 2026-09-30 in China is Saturday 2026-10-10, not 2026-10-07.

## What it can do

| `operation` | Needs | Returns |
|---|---|---|
| `addBusinessDays` | `date`, `days` (negative = go back) | `resultDate`, `resultWeekday`, `calendarDays`, `holidaysSkipped` |
| `businessDaysBetween` | `startDate`, `endDate` | `businessDays`, `calendarDays`, `weekendDays`, `holidaysOnWeekdays` |
| `isBusinessDay` | `date` | `isBusinessDay`, `reason` (weekend / holiday name), `makeupWorkday` (only on a working weekend day), `holidays`, `nextBusinessDay`, `previousBusinessDay` |
| `nextBusinessDay` | `date` | same as above + `nextBusinessDayOnOrAfter` (the date itself if it is a business day) |
| `previousBusinessDay` | `date` | same as `isBusinessDay` (the row has `operation: "isBusinessDay"`) |
| `subtractBusinessDays` | `date`, `days` | same as `addBusinessDays` with negative days |
| `networkDays` | `startDate`, `endDate` | `businessDaysBetween` with both ends counted, like Excel |
| `listHolidays` | `year` (default: this year) | `holidays` [{date, weekday, name, type, onWeekend}]; half-day holidays also have `partialDay` and `startTime` |

Every request can set `country` (a name like `Germany` or a code like `US`, `GB`, `DE`, `US-CA`), `region` (`Bavaria` or `BY`), `holidayTypes` and `weekend`; otherwise the run-level defaults apply. Yes/no options (`includeStartDate`, `countPartialDayHolidays`, `allTypes`) accept `true`/`false`, `"true"`/`"false"` or `1`/`0`; anything else returns a free error row instead of a guess.

## Pricing

| What | Price |
|---|---|
| One answered request (any operation) | **$0.0005** ($0.50 per 1,000) |
| Invalid request (bad date, unknown country/region, missing field) | free |
| Run start (Apify's standard start event) | $0.00005 per GB of memory, once per run |

Set a max cost per run in Apify and the Actor stops when it is reached.

## Input

```json
{
  "country": "US",
  "requests": [
    { "operation": "addBusinessDays", "date": "2026-12-24", "days": 5 },
    { "operation": "businessDaysBetween", "country": "GB", "region": "ENG", "startDate": "2026-12-01", "endDate": "2026-12-31" },
    { "operation": "isBusinessDay", "country": "DE", "region": "BY", "date": "2026-01-06" },
    { "operation": "listHolidays", "country": "CA", "region": "ON", "year": 2026 }
  ]
}
```

One question can also be sent flat, without a list: `{"country":"DE","startDate":"2026-12-01","endDate":"2026-12-31"}`. Without `operation` the fields decide: two dates = `businessDaysBetween`, `date` and `days` = `addBusinessDays`, only `date` = `isBusinessDay`, only `year` = `listHolidays`. `start` and `end` are read as `startDate` and `endDate`.

| Field | What it does |
|---|---|
| `requests` (required) | Up to 10,000 calculations per run; anything beyond is skipped and one free row says how many. Dates are best written as `YYYY-MM-DD`; `Dec 24, 2026`, `24.12.2026`, `12/24/2026`, `Thursday, December 24, 2026`, `20261224`, the day number of Excel (`46380`), `today`, `tomorrow` and `yesterday` (UTC) also work. A date that can be read two ways, such as `04/05/2026`, returns a free error instead of a guess. Years 1970–2100. `days`/`year` must be whole numbers (`5`, `"-3"`). |
| `country` | Default country, a name (`Germany`, `USA`) or an ISO code (`DE`, `US`). Default `US`. |
| `region` | Default state or region, name or code (`California` or `CA`, `BY`, `ENG`, `ON`...). An unknown code returns the list of valid ones. |
| `holidayTypes` | Which holiday types count as days off: `public` (default), `bank`, `school`, `optional`, `observance`. |
| `weekend` | Override weekend days, e.g. `["fri","sat"]` or `["friday","saturday"]` (3+ letters of the day name). The string form `"fri,sat"` works inside `requests[]` items only; the run-level field must be a list (Apify checks its type). Empty = country default. Default is the country's usual weekend (Sat+Sun; Fri+Sat in SA, IL, EG, KW, QA, BH, OM, JO and others; Fri in IR; Fri+Sat in the Malaysian states Kedah, Kelantan and Terengganu). Setting it turns official working weekends off. |
| `includeStartDate` | `businessDaysBetween` only. Default `false` = business days after the start date up to and including the end date (deadline style). `true` counts both ends, like Excel `NETWORKDAYS`. |
| `countPartialDayHolidays` | Half-day holidays (e.g. Dec 24 afternoon in Germany) stay business days by default; set `true` to treat them as days off. Either way the holiday is returned with `partialDay: true` and its `startTime` (e.g. `"13:00"`). |

## Output example

```json
{
  "inputIndex": 0, "operation": "addBusinessDays", "valid": true, "error": null,
  "country": "US", "region": null, "date": "2026-12-24", "days": 5,
  "resultDate": "2027-01-04", "resultWeekday": "Monday", "calendarDays": 11,
  "holidaysSkipped": [ { "date": "2026-12-25", "name": "Christmas Day" }, { "date": "2027-01-01", "name": "New Year’s Day" } ],
  "holidaysSkippedCount": 2, "weekend": ["Saturday", "Sunday"], "holidayTypes": ["public"]
}
```

A bad request never fails the run; it returns `{"valid": false, "error": "Unknown country \"XX\". Use a name like \"Germany\" or an ISO 2-letter code..."}` and is not charged.

## Who uses it
- Logistics and e-commerce teams calculating delivery and dispatch dates
- Payroll, HR and finance tools working out due dates and working days
- Scheduling apps and AI agents that must know whether a date is a working day in a country

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~business-days-public-holidays-calculator-200-countries/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"requests":[{"operation":"addBusinessDays","country":"US","date":"2026-12-24","days":5}]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/business-days-public-holidays-calculator-200-countries").call(run_input={"requests": [{"operation": "addBusinessDays", "country": "US", "date": "2026-12-24", "days": 5}]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add `https://mcp.apify.com?tools=dealerstealer/business-days-public-holidays-calculator-200-countries` to your MCP client. Example call input:

```json
{ "requests": [ { "operation": "addBusinessDays", "country": "US", "date": "today", "days": 10 } ] }
```

The Actor runs with limited permissions and finishes in a few seconds, so it fits agent prepaid tokens.

## Limitations (honest)

- Holidays are the statutory calendar from the two projects above. Government one-off days off announced at short notice may be missing until the data is updated. In a few small countries and territories the calendars disagree about local holidays, so check important dates there.
- **Ukraine:** under martial law (since February 2022) public holidays are not days off; results still follow the statutory calendar and include a `note`. Use `holidayTypes`/`weekend` as you need.
- **China:** days off and working weekends follow the official State Council schedule for 2024-2027. Later years are not announced yet, so only the basic holidays are used and a `note` says so.
- For 23 countries with bridge days, make-up days or moon-sighting dates (China, India, Thailand, the Philippines, the UAE, Egypt, Russia and others) those details are included for 2024-2028; other years use the basic calendar and return a `note`.
- Countries added from the second calendar (Qatar, Kuwait, Oman, Jordan, Iraq, Cambodia, Lebanon) cover 2024-2028; other years return a free error.
- India and Malaysia differ by state: set `region`. Without it you get India's central government list and Kuala Lumpur.
- Supported dates are 1970-01-01 to 2100-12-31. A result outside that range is returned as a free error; `nextBusinessDay`/`previousBusinessDay` beyond it are `null` (with `rangeNote`).
- Dates are calendar dates with no time zone; `"today"` means today in UTC.
- Islamic and Jewish holidays begin the evening before; the date returned is the main (daytime) day off. Islamic dates are calculated, so the real date can differ by a day or more from moon sighting. Dates marked `"estimated": true` are not confirmed yet.

## Data license and attribution

Calculation code: this Actor. Holiday calendar code: [date-holidays](https://github.com/commenthol/date-holidays) by commenthol, ISC license. **Holiday data: © date-holidays contributors, based on Wikipedia articles, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (some parts CC BY-SA 3.0).** Corrections and added countries: [holidays](https://github.com/vacanza/holidays), © Vacanza Team and individual contributors, MIT license. The `holidays` lists this Actor returns are a derivative of that data and are shared under the same CC BY-SA license; please keep this attribution if you republish them.

## Run from Node.js

Install the client with `npm install apify-client`.

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('dealerstealer/business-days-public-holidays-calculator-200-countries').call({ requests: [{ operation: 'addBusinessDays', country: 'US', date: '2026-12-24', days: 5 }] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```
