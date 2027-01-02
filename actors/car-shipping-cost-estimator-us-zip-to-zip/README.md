# Car Shipping Cost Estimator (US, ZIP to ZIP)

**Run it on Apify:** https://apify.com/dealerstealer/car-shipping-cost-estimator-us-zip-to-zip (pay per result, no subscription)

Call this when you need a ballpark cost and transit time to ship a car between two US ZIPs/cities. Input: list of routes `{from, to, vehicleType, running, trailer}`. Output: one JSON item per route (miles, priceLow/Typical/High USD, days). $0.01 per estimate; invalid and repeated routes free. Estimate, not a quote.

> **This is an ESTIMATE, not a quote.** Real prices depend on carrier availability, fuel, exact pickup and delivery points, and timing. Always get real quotes before booking. We are not a broker or carrier and we do not book shipments.

Built for car buyers, small dealers, auction buyers, marketplaces, spreadsheets and AI agents that need a ballpark shipping number for one route or a thousand.

## Input

```json
{
  "routes": [
    { "from": "29418", "to": "07102" },
    { "from": "Miami, FL", "to": "Dallas, TX", "vehicleType": "suv", "running": false }
  ],
  "vehicleType": "sedan",
  "trailer": "open",
  "running": true,
  "shipDate": "2027-01-15"
}
```

- `routes` (**required**, max 1,000; extra routes are skipped and reported in one extra free row): each item has `from` and `to`, a 5-digit ZIP (best) a big city alone (`"Chicago"`, `"NYC"`), or a city or town as `"City, ST"` (about 16,000 US places, e.g. `"Greenville, SC"`; `"Dallas, Texas"` and `"Dallas, TX 75201"` work too). A ZIP that lost its leading zero in a spreadsheet (`7102`, or `7102.0` from an Excel number cell) is read as `07102`; a ZIP+4 with or without the dash (`29418-1234`, `294181234`) uses its first 5 digits; `"Dallas TX"` without a comma also works. Each route may set its own `vehicleType`, `trailer`, `running`, `shipDate`.
- `vehicleType` (default for all routes): `sedan` (default), `suv`, `pickup`, `van`. Inside a route, `car`, `coupe`, `crossover`, `truck` and `minivan` are understood too.
- `trailer`: `open` (default) or `enclosed`.
- `running`: `true` (default). `false` (or `"no"`, `0`) = inoperable, needs a winch. Only `true`/`false`, `"yes"`/`"no"` and `1`/`0` are accepted; any other value (e.g. `"maybe"`) returns a free error row.
- `shipDate` (optional, `YYYY-MM-DD`): turns on the seasonal adjustment.

## Output (one flat item per route, same fields every time)

Example for North Charleston, SC 29418 -> Newark, NJ 07102, sedan, open, running:

```json
{
  "valid": true, "error": null,
  "origin": "29418", "destination": "07102",
  "originZip": "29418", "originState": "SC", "destinationZip": "07102", "destinationState": "NJ",
  "vehicleType": "sedan", "trailer": "open", "running": true, "shipDate": null,
  "straightLineMiles": 632, "roadMiles": 739, "routeVia": null,
  "priceLowUsd": 770, "priceTypicalUsd": 900, "priceHighUsd": 1130, "perMileTypicalUsd": 1.22,
  "transitDaysMin": 2, "transitDaysMax": 4, "pickupBusinessDaysMin": 1, "pickupBusinessDaysMax": 5,
  "openSedanBaseUsd": 900, "vehicleMultiplier": 1, "enclosedPremiumPct": 0, "inoperableSurchargeUsd": 0,
  "seasonalAdjustment": null,
  "estimatedAt": "2026-12-02T12:00:00.000Z", "modelVersion": "0.4.0",
  "disclaimer": "Estimate, not a quote. Get real carrier quotes before booking."
}
```

| Field | Meaning |
|---|---|
| `valid`, `error` | `true` = estimate made and charged. `false` = bad input; `error` says why in plain English; not charged |
| `originZip`, `originState`, `destinationZip`, `destinationState` | The ZIPs actually used (city names map to a central ZIP) |
| `straightLineMiles` | Great-circle distance between the two ZIP areas |
| `roadMiles` | Straight line x road factor (1.25 up to 200 mi, sliding smoothly to 1.17 from 400 mi). Not GPS routing |
| `routeVia` | Set when the road has to go around water (Lake Michigan, Lake Erie, Long Island Sound) or down the Florida Keys; those miles are included. Otherwise `null` |
| `priceLowUsd`, `priceTypicalUsd`, `priceHighUsd` | USD range for this route and vehicle |
| `perMileTypicalUsd` | Typical price divided by road miles |
| `transitDaysMin`, `transitDaysMax` | Days on the truck after pickup |
| `pickupBusinessDaysMin`, `pickupBusinessDaysMax` | Usual wait for pickup (1-5 business days) |
| `openSedanBaseUsd`, `vehicleMultiplier`, `enclosedPremiumPct`, `inoperableSurchargeUsd`, `seasonalAdjustment` | Every adjustment that was applied |
| `estimatedAt`, `modelVersion`, `disclaimer` | ISO timestamp, model version, reminder |

Missing values are always `null`, never left out.

## Pricing

Pay per event: **one `shipping-estimate` event per successful route** ($0.01). Routes with an unknown ZIP, an unknown city, the same origin and destination, an ocean leg (Alaska, Hawaii, Puerto Rico, US Virgin Islands, Guam, Northern Mariana Islands, American Samoa), a `running` value that is not clearly yes or no, or a `shipDate` that is not a real `YYYY-MM-DD` date return a row with `valid: false` and are **not charged**. The same route listed twice in one run is charged once, and a run that Apify restarts continues where it stopped without charging again. The run still succeeds. An empty input returns one invalid row and costs nothing.

## All input fields
| Field | Type | Description |
|---|---|---|
| `routes` (required) | array | List of routes to estimate, max 1000. Each item: {"from": ZIP or "City, ST", "to": ZIP or "City, ST"} plus optional vehicleType, trailer, running, shipDate that override the defaults below. Example:… |
| `vehicleType` | string | Used for routes that do not set their own. One of: sedan, suv, pickup, van. Example: "suv". Default: "sedan". |
| `trailer` | string | "open" (standard car hauler) or "enclosed" (covered, about 21-39% more). Example: "enclosed". Default: "open". |
| `running` | boolean | true = the car runs and drives. false = inoperable, needs a winch (adds about $150-$350). Example: false. Default: true. |
| `shipDate` | string | ISO date YYYY-MM-DD, e.g. "2027-01-15". Only used for the seasonal adjustment (summer peak, Florida snowbird lanes). Default: empty = no seasonal adjustment. |

One route can also be sent without a list: `{"from": "90210", "to": "10001"}`. `origin` and `destination`, `originZip` and `destinationZip`, `pickupZip` and `deliveryZip` work too.

## Run it from code
curl (returns the result rows directly):
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~car-shipping-cost-estimator-us-zip-to-zip/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"routes":[{"from":"29418","to":"07102"}]}'
```

Python (`pip install "apify-client>=3"`):
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/car-shipping-cost-estimator-us-zip-to-zip").call(run_input={"routes": [{"from": "29418", "to": "07102"}]})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

## Use with AI agents (MCP)

Add the actor as a tool through the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/car-shipping-cost-estimator-us-zip-to-zip
```

Then the agent calls it with:

```json
{ "routes": [ { "from": "Los Angeles, CA", "to": "Chicago, IL", "vehicleType": "suv" } ] }
```

and gets back one flat item per route as shown above. The actor runs with limited permissions, needs no proxy or browser, and usually finishes in a few seconds.

## How the price is calculated (the whole model)

1. **Base price, open carrier, running sedan.** Per-mile consumer prices by distance band from SGT Auto Transport, *The State of Auto Transport 2026* (trailing 12 months, Aug 2025 - Jul 2026): 100-499 mi $2.04/mi, 500-749 $1.30, 750-999 $1.11, 1,000-1,499 $0.89, 1,500-1,999 $0.75, 2,000-2,499 $0.63, 2,500+ $0.55. We interpolate between the band averages so the price never jumps at a band edge. The total price never goes down as the distance grows. Below ~330 miles we use a square-root curve with a $300 minimum (loading and pickup are fixed costs).
2. **Vehicle size.** SUV x1.13, pickup x1.20, van x1.20, derived from the 2026 sedan / SUV / truck price table published by FreightWaves.
3. **Enclosed trailer.** +21.3% (under 500 mi), +28.0% (500-999), +34.1% (1,000-1,499), +38.9% (1,500-1,999), +37.3% (2,000+), from the SGT 2026 report. Just past 2,000 miles the price is held at the level just under 2,000 so a longer trip never costs less.
4. **Inoperable vehicle.** +$150 (low) / +$225 (typical) / +$350 (high), from the FreightWaves 2026 range ($150-$300, up to $350).
5. **Season (only if `shipDate` is given).** Summer +5%, winter -3%; Florida "snowbird" lanes +10% in the busy direction (into Florida Oct-Jan, out of Florida Mar-May) and -8% in the empty direction. These are our labeled assumptions, based on SGT's Florida inbound/outbound ratios and the public notes that summer is the peak season.
6. **Range.** Low = 85% of typical, high = 125% of typical (our assumption; it matches the spread seen in published multi-quote examples).
7. **Transit days.** Under 500 mi 1-2 days, 500-999 2-4, 1,000-1,499 4-6, 1,500-1,999 5-7, 2,000+ 7-10 (FreightWaves 2026). Pickup usually takes 1-5 business days on top.

## Data

- **ZIP coordinates:** US Census Bureau 2025 ZCTA Gazetteer (internal points), public domain, bundled with the actor through the npm package `us-zip-centroids` 1.2.0 (MIT; data is the unmodified Census file). No external geocoding calls. ZIPs that are only PO boxes or a single building have no ZCTA; use a nearby ZIP.
- **City names:** GeoNames (https://www.geonames.org), licensed CC BY 4.0, through the npm package `all-the-cities` 3.1.0 (MIT). A city is matched to its nearest ZIP area in the same state.
- No broker or load-board site is scraped. No personal data is collected.

## Limits

- Road transport only. Any trip between the contiguous US and Alaska, Hawaii or Puerto Rico is refused (not charged); so is any trip to or from the US Virgin Islands, Guam, the Northern Mariana Islands or American Samoa.
- Places without a road link are refused (not charged): Alaska towns off the connected road system (e.g. Juneau, Nome), Nantucket, Martha's Vineyard, Block Island, Catalina, the San Juan Islands, Mackinac Island, Vieques and Culebra.
- Trips that stay inside Alaska, inside Puerto Rico, or on one Hawaiian island (e.g. within Oahu) are priced as ordinary road trips with the same model; the model was built on mainland data, so treat those numbers as rough.
- Road miles are an approximation (usually within ~5% of real highway miles on interstate routes).
- Very large rural ZIP areas (e.g. in Alaska, Nevada, Montana) use the Census internal point of the whole area, which can be far from the actual town; use a town-center ZIP for better distances.
- Hawaii: trips between different islands need a barge and are not estimated.
- Market prices move with diesel. The base data covers Aug 2025 - Jul 2026; we will refresh it when newer public data comes out.

## Sources

- SGT Auto Transport, *The State of Auto Transport 2026*: https://sgtautotransport.com/autoblog/car-shipping-trends/the-state-of-auto-transport-2026
- FreightWaves, *How Much Does It Cost To Ship a Car in 2026?*: https://www.freightwaves.com/checkpoint/cost-to-ship-car/
- Commercial Carrier Journal, 2026 rates and trends (SGT study summary): https://www.ccjdigital.com/economic-trends/freight-demand/article/15834395/how-much-does-it-cost-to-ship-a-car-in-2026-rates-trends
- ConsumerAffairs, *How Much Does It Cost to Ship a Car?* (route quote examples used for sanity checks): https://www.consumeraffairs.com/auto/cost-to-ship-a-car.html
- US Census Bureau, ZCTA Gazetteer files: https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html
