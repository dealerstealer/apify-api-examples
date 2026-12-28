# Google Ads Transparency Scraper: competitors' ads with text, dates and only-new alerts

Runs on Apify: https://apify.com/datatools_lab/google-ads-transparency-competitor-ads (pay per result).

Give a list of **websites, company names or advertiser IDs**. Get every ad they run on Google from the public Google Ads Transparency Center: **headline and description as text**, YouTube link of video ads, first and last date shown, days running, countries, impression range, picture and ad page. Turn on **only-new mode** and a daily schedule returns just the ads that appeared since the last run.

**Price: $0.79 per 1,000 ads, everything included.** Ad text and country details cost nothing extra. Errors, empty results and ads you already received in only-new mode are free. Apify adds its standard $0.00005 per run start.

No login, no API key, no Google account and no proxy needed.

## What you can do with it

- **Watch competitors.** Schedule a daily run for up to 100 competitors and get only their new ads.
- **Collect ad copy.** Headlines, descriptions and extra links of search ads come as separate columns, ready for a sheet or an AI prompt.
- **See the A/B versions.** Paste the link of one ad, or read a whole competitor. Google often runs several versions of one ad. The `variations` column lists the picture or preview of each one. With `includeAllVariations` the headline and text of the first 10 versions are added, at the same price per ad.
- **Find the ads that work.** Set `minDaysRunning` to 60: advertisers rarely keep paying for an ad that does not sell.
- **See who else advertises a website.** A search by website returns every advertiser whose ads lead there, including affiliates and resellers. The free `SUMMARY` record lists them with ad counts.
- **Check who is spending.** Run a prospect list with `onlyRunning` to see which companies advertise on Google right now. `SUMMARY` also shows about how many ads Google lists for each of them.

## Input

| Field | Type | What it does |
|---|---|---|
| `targets` | list | Websites (`hubspot.com`), company names (`Nike, Inc.`), advertiser IDs (`AR16735076323512287233`) or Transparency Center links to a website, an advertiser or one ad. Up to 100, mixed |
| `country` | text | Two-letter code where the ads were shown: `US`, `GB`, `DE`. Empty = all countries. A link with its own region keeps it |
| `format` | select | `ALL`, `TEXT`, `IMAGE` or `VIDEO` |
| `platform` | select | `ALL`, `SEARCH`, `YOUTUBE`, `SHOPPING`, `MAPS` or `PLAY` |
| `includeAdText` | yes/no | Adds headline, description, display URL, extra links, YouTube link and landing page. Default off |
| `includeAllVariations` | yes/no | Adds headline, description and text to every version of the ad (first 10). Turns on text and details. Slower. Default off |
| `includeDetails` | yes/no | Adds countries, dates and impression ranges per country, platforms and category. Default on |
| `onlyNew` | yes/no | First run: the current ads. Later runs with the same `stateKey`: only ads that started since the previous check |
| `minDaysRunning` | number | Keep ads shown for at least N days |
| `onlyRunning` | yes/no | Keep ads last shown within the past 3 days |
| `dateFrom`, `dateTo` | text | Shown on or after / on or before, `YYYY-MM-DD` |
| `maxAdsPerTarget` | number | Limit per competitor, 1 to 5,000. Default 100 |
| `maxAdvertisersPerName` | number | How many accounts to read when a company name matches several. Default 1 |
| `adTextLanguage` | select | Language of text read from pictures. Automatic, English, German, French, Spanish, Portuguese or Italian |
| `stateKey` | text | Name of the only-new memory. Use one per monitor |

```json
{ "targets": ["hubspot.com", "Nike, Inc."], "country": "US", "includeAdText": true, "onlyNew": true, "maxAdsPerTarget": 200 }
```

## Output

One row per ad. A real video ad (preview links shortened, first of six versions shown):

```json
{
  "valid": true,
  "target": "hubspot.com",
  "country": "US",
  "advertiserName": "Hubspot, Inc.",
  "advertiserId": "AR10072600183532683265",
  "creativeId": "CR12577402304283541505",
  "domain": "hubspot.com",
  "format": "VIDEO",
  "firstShown": "2026-02-17",
  "lastShown": "2026-12-25",
  "daysRunning": 312,
  "stillRunning": true,
  "imageUrl": null,
  "previewUrl": "https://displayads-formats.googleusercontent.com/ads/preview/content.js?...",
  "adUrl": "https://adstransparency.google.com/advertiser/AR10072600183532683265/creative/CR12577402304283541505",
  "countries": ["CA", "US"],
  "countryCount": 2,
  "platforms": [],
  "impressionsMin": null,
  "impressionsMax": null,
  "category": null,
  "variationCount": 6,
  "variations": [{ "imageUrl": null, "width": null, "height": null, "previewUrl": "https://displayads-formats.googleusercontent.com/ads/preview/content.js?..." }],
  "videoUrl": "https://www.youtube.com/watch?v=zvHTQH1Vdmw",
  "landingUrl": "https://www.hubspot.com/crm/e010a",
  "scrapedAt": "2026-12-25T15:21:23.656Z"
}
```

The text columns of a HubSpot search ad:

```json
{
  "headline": "No CC Required - Free Landing Page Builder",
  "description": "Attract more visitors and convert them into qualified business leads. Create custom landing pages with our free tool. No Coding Required. Free To Start.",
  "displayUrl": "www.hubspot.com/",
  "sitelinks": ["Create Your Own Landing Page", "Free Landing Page Templates", "Free Online Form Builder", "Free Content Tools"],
  "adTextSource": "picture"
}
```

Versions of one HubSpot ad, read with `includeAllVariations` on 2026-12-26 (3 of its 8, sizes and links left out):

```json
[
  { "headline": "Turn Leads Into Customers - No Contract Needed", "description": "Track deals, book meetings, and send follow-ups from one place. Get started with HubSpot." },
  { "headline": "Set Up Fast and Start Selling - Free To Start", "description": "Track deals, book meetings, and send follow-ups from one place. Get started with HubSpot." },
  { "headline": "Set Up Fast and Start Selling", "description": "Generate leads, close deals and create experiences." }
]
```

The key-value store also holds `SUMMARY` (ads, advertisers and the approximate number of ads on Google per target) and `PROBLEMS` (targets with no ads or errors).

## Use it from code

curl:

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~google-ads-transparency-competitor-ads/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"targets":["hubspot.com"],"country":"US","includeAdText":true,"maxAdsPerTarget":30}'
```

Python:

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/google-ads-transparency-competitor-ads").call(
    run_input={"targets": ["hubspot.com"], "country": "US", "includeAdText": True, "onlyRunning": True}
)
for ad in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(ad.get("headline"), "|", ad.get("description"), "|", ad.get("daysRunning"))
```

Node.js:

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/google-ads-transparency-competitor-ads').call({
  targets: ['hubspot.com', 'monday.com'], country: 'US', includeAdText: true, onlyNew: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((ad) => [ad.target, ad.headline, ad.videoUrl]));
```

The address keeps an older name of this actor. It is the Google Ads scraper described here.

## Use with AI agents / MCP

Add `https://mcp.apify.com?tools=datatools_lab/google-ads-transparency-competitor-ads` to Claude, Cursor or any MCP client and ask: "Which new Google ads did my competitors start this week, and what do the headlines promise?"

## Limits

- The data is what Google publishes. It has no spend, clicks or keywords.
- Impression ranges and platforms are often empty: Google publishes them only for some countries, mostly in the EU.
- Google shows most text ads as a picture, so the text is read from it by OCR on our side. In our tests the text was mostly exact, but small mistakes happen, mainly in ads with icons or ratings. `imageUrl` lets you check.
- Reading pictures takes about 1 to 3 seconds per ad. For more than 200 ads with text raise the run timeout, or leave `includeAdText` off. `includeAllVariations` reads up to ten times more.
- Sometimes Google asks to slow down. The run then waits, up to 4 minutes in total, and goes on. If that does not help, it stops, keeps the rows it has and lists the reason in `PROBLEMS`. Run it again a few minutes later.
- Not affiliated with Google.
