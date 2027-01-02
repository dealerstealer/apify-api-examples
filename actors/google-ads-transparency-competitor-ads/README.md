# Google Ads Transparency Scraper: see every new ad your competitors run

**Run it on Apify:** https://apify.com/datatools_lab/google-ads-transparency-competitor-ads (pay per result, no subscription)

Enter a competitor's website. Get their ads from the Google Ads Transparency Center (Google's ads library) as rows: **headline, description, video link, first and last date, days running, countries**. Turn on **only-new mode** and a daily run returns just the ads that were not there yesterday.

- **One price:** $0.79 per 1,000 ads. Ad text and country details are included, not extra. Apify adds its standard $0.00005 per run start and GB of memory.
- **No repeat charges:** in only-new mode an ad you already received is not returned and not charged. Errors and empty results are free too.
- **No silent gaps:** every run says if each competitor was read to the end, and why a result is empty. See [Did you get every ad?](#did-you-get-every-ad)
- **No setup:** no Google account, no API key, no proxy.

## Try it in three clicks

1. Click **Try for free**. Apify's free plan needs no card.
2. Keep `hubspot.com` or type a competitor's website.
3. Click **Start**. The form is set to ten ads with text.

```json
{ "targets": ["hubspot.com"], "country": "US", "includeAdText": true, "maxAdsPerTarget": 10 }
```

## Set up a daily competitor alert

1. List up to 100 competitors in `targets`.
2. Set `onlyNew` to true and give the list its own `stateKey`.
3. Add a daily schedule in Apify. The first run returns the current ads, later runs only the new ones.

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
| `country` | text | Where the ads were shown: `US`, `GB`, `DE` or the English name, `Germany`. Empty = all countries. A link with its own region keeps it |
| `format` | select | `ALL`, `TEXT`, `IMAGE` or `VIDEO` |
| `platform` | select | `ALL`, `SEARCH`, `YOUTUBE`, `SHOPPING`, `MAPS` or `PLAY` |
| `includeAdText` | yes/no | Adds headline, description, display URL, extra links, YouTube link and landing page. Default off |
| `includeAllVariations` | yes/no | Adds headline, description and text to every version of the ad (first 10). Turns on text and details. Slower. Default off |
| `includeDetails` | yes/no | Adds countries, dates and impression ranges per country, platforms and category. Default on |
| `onlyNew` | yes/no | First run: the current ads. Later runs with the same `stateKey`: only ads that started since the previous check. See below |
| `minDaysRunning` | number | Keep ads shown for at least N days |
| `onlyRunning` | yes/no | Keep ads last shown within the past 3 days |
| `dateFrom`, `dateTo` | text | Shown on or after / on or before, `YYYY-MM-DD` |
| `maxAdsPerTarget` | number | Limit per competitor and run, 1 to 5,000. Default 100 |
| `maxAdvertisersPerName` | number | How many accounts to read when a company name matches several, biggest first. Default 1 |
| `adTextLanguage` | select | Language of text read from pictures. Automatic, English, German, French, Spanish, Portuguese or Italian |
| `continueLast` | yes/no | Reads a long list in parts: each run returns the next ads you do not have yet and charges only for them |
| `stateKey` | text | Name of the memory for `onlyNew` and `continueLast`. Use one per monitor |

```json
{ "targets": ["hubspot.com", "Nike, Inc."], "country": "US", "includeAdText": true, "onlyNew": true, "maxAdsPerTarget": 200 }
```

Field names of other ad tools (`region`, `maxItems`, `resultsLimit`, `startDate`) are read as ours. A field we do not have is named in the run status, so a filter is never dropped in silence.

## How only-new mode decides what is new

- The **first run** returns the ads running now, up to `maxAdsPerTarget`. It is the starting point.
- **Every later run** returns only ads that started since the previous check and were not returned before. An old ad that did not fit into the limit the first time is not sold to you as new. `SUMMARY` shows how many were left out (`olderAdsNotReturned`).
- In case Google publishes an ad late, a check looks 7 days further back than the previous one. Ads you already have are skipped.
- With `minDaysRunning` an ad counts as new on the day it reaches that age.
- If a run stops early (limit, budget, rate limit), the next one still picks up the new ads that were left out.
- A new competitor, country, format or platform starts with its own first run.

## Read a long list in parts, without paying twice

A competitor with 5,000 ads does not have to be one big bill. Set `continueLast` to true, give the list a `stateKey` and a limit you like, for example 200. Every run with that key returns the next 200 ads you do not have yet. The same works after a run that stopped early because of your cost limit, the timeout or a slow-down by Google. When nothing is left, the run says so and is free.

## Company name or website?

A website is the most exact target. Many small accounts use famous names: Google's first suggestion for "Nike" is an account in Kenya with one ad. The actor therefore takes the account with the closest name **and the most ads** (Nike, Inc. with about 9,000) and lists the rest in `SUMMARY` as `otherMatches`. If only similar names exist, nothing is returned or charged. If the best match has fewer than 10 ads, `PROBLEMS` warns you and lists the websites Google suggests.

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

The key-value store also holds `COVERAGE` (see below), `SUMMARY` (ads, advertisers and the approximate number of ads on Google per target) and `PROBLEMS` (targets with no ads or errors).

## Did you get every ad?

Every run answers this. The run status reads "Complete" or "Not complete" with the reason, and the free record `COVERAGE` has one line per competitor:

- `status`: `complete` (read to the end of Google's list, or, with `olderAdsNotRead`, up to the point where all further ads are too old for your settings), `nothing` (read to the end, no ad to return), `partial` or `notRead`. If Google's list breaks off well before Google's own count, the page is asked for again, and if that does not help the line is `partial` with `stoppedBy: short`, never "complete";
- `adsRead`, `adsReturned`, and `leftOut` with a count for each of your settings: not running now, too few days, outside your dates, returned in an earlier run;
- `reason` in plain words, and `next`: what to change to get the rest.

A competitor without ads gives one free row with `"valid": false` and the reason. If you set a country, format or platform and nothing is found, the actor looks once more without them. So you can tell "this company does not advertise" from "this company does not advertise in Germany":

```json
{
  "valid": false,
  "target": "example.com",
  "country": "DE",
  "error": "Google lists no ads for this website with your filters (country DE). Without these filters it lists about 200 to 300 ads. Remove or change the filters. Nothing was charged."
}
```

In only-new mode competitors without new ads give no rows, so daily results stay short. Their reasons are in `COVERAGE`. A competitor that could not be checked, for example because Google asked to slow down, always gives a free row that says so: "not checked" never looks like "no new ads". If the very first only-new run is cut short by Google, the timeout or your cost limit, the next run returns the ads that are still missing. "Complete" means that the list Google gives for your settings was read to its end. If the details, the text or a version of an ad could not be read, the status is "Not complete" and says how many. Ads read without an error but with no words in them are counted in `adsWithoutWords`. The number in `googleEstimate` is Google's own rough estimate.

## Use it from code

curl:

```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~google-ads-transparency-competitor-ads/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"targets":["hubspot.com"],"country":"US","includeAdText":true,"maxAdsPerTarget":30}'
```

Python:

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/google-ads-transparency-competitor-ads").call(
    run_input={"targets": ["hubspot.com"], "country": "US", "includeAdText": True, "onlyRunning": True}
)
for ad in client.dataset(run.default_dataset_id).iterate_items():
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

## Use with AI agents / MCP

Add `https://mcp.apify.com?tools=datatools_lab/google-ads-transparency-competitor-ads` to Claude, Cursor or any MCP client and ask: "Which new Google ads did my competitors start this week, and what do the headlines promise?"

## Limits

- The data is what Google publishes. It has no spend, clicks or keywords.
- Impression ranges and platforms are often empty: Google publishes them only for some countries, mostly in the EU.
- Google shows most text ads as a picture, so the text is read from it by OCR on our side. In our tests the text was mostly exact, but small mistakes happen, mainly in ads with icons or ratings. `imageUrl` lets you check.
- Text in pictures is read in Latin letters only. Ads in Japanese, Chinese, Korean, Russian, Greek, Arabic or Hindi come back with all other data, but without the text, and the run says how many. Polish, Turkish and similar languages can lose their accents.
- Reading pictures takes about 1 to 3 seconds per ad. For more than 200 ads with text raise the run timeout, or leave `includeAdText` off. `includeAllVariations` reads up to ten times more.
- Sometimes Google asks to slow down. The run then waits, up to 4 minutes in total, and goes on. If that does not help, it stops, keeps the rows it has and lists the reason in `PROBLEMS`. Ads without the data you asked for are not charged then. Run it again a few minutes later.
- Use the main website: `hubspot.com` finds ads, `blog.hubspot.com` finds none.
- One search checks up to 10,000 ads per target, newest activity first. With `continueLast` it goes on past that, up to 50,000 ads over several runs.
- Not affiliated with Google.

## Questions

**Is the ad text exact?** Google publishes most text ads as pictures, so we read the words from the picture. Small mistakes happen, mostly with icons, ratings and look-alike letters. The picture link is in every such row, so you can check.

**Can I see spend, clicks or keywords?** No. Google does not publish them.

**Why are impressions empty?** Google publishes ranges only for some countries, mostly in the EU.
