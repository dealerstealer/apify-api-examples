# Apple Podcasts Scraper API: search, episodes and top charts

Search Apple Podcasts by keyword, list the latest episodes of any show, or read a country's top-100 chart. Returns RSS feed URLs, publishers, genres, episode audio links. Apple's official public endpoints, no login.

**Run it on Apify:** https://apify.com/datatools_lab/apple-podcasts-search-episodes-charts

**Price:** $1 per 1,000 results ($0.001 per podcast or episode). Errors and empty results are free.

## Who uses it
- Podcast guest booking and PR: find shows in a niche with publisher and RSS feed URL
- Ad sales and sponsorship research: shows by genre, episode count and last release date
- New-episode alerts for a list of shows (only-new mode)
- Daily top-100 chart tracking per country
- AI agents that need podcast or episode data

## Input
| Field | Notes |
|---|---|
| `mode` | `search` (shows by keyword, default), `episodes` (latest episodes of given shows) or `charts` (top chart of a country) |
| `searchTerms` | Mode `search`: keywords, up to 50 |
| `podcasts` | Mode `episodes`: Apple Podcasts URLs (`.../id1200361736`) or numeric ids, up to 100 |
| `country` | Two-letter store country code: `us`, `gb`, `de`, `ca`... (default `us`) |
| `genre` | Mode `search`: keep shows whose genre contains this word, e.g. `Business` |
| `publishedAfter` | Mode `episodes`: ISO date like `2026-12-01` |
| `maxResults` | Per search term, per podcast, or chart size (default 50, max 200; charts up to 100) |
| `onlyNew` | Return only shows or episodes not returned in earlier runs (default `false`) |

## Examples
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~apple-podcasts-search-episodes-charts/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode":"search","searchTerms":["true crime"],"country":"us","maxResults":10}'
```
```python
from apify_client import ApifyClient
client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/apple-podcasts-search-episodes-charts").call(run_input={'mode': 'search', 'searchTerms': ['true crime'], 'country': 'us', 'maxResults': 10})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```
```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('datatools_lab/apple-podcasts-search-episodes-charts').call({"mode": "search", "searchTerms": ["true crime"], "country": "us", "maxResults": 10});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Output
Podcast rows:
```json
{
  "kind": "podcast",
  "podcastId": "1200361736",
  "title": "Example Show",
  "publisher": "Example Network",
  "genre": "True Crime",
  "genres": ["True Crime", "Podcasts"],
  "episodeCount": 412,
  "lastReleaseDate": "2026-12-10T08:00:00Z",
  "explicit": false,
  "feedUrl": "https://feeds.example.com/show.rss",
  "appleUrl": "https://podcasts.apple.com/us/podcast/id1200361736",
  "artworkUrl": "https://is1-ssl.mzstatic.com/image/thumb/example/600x600bb.jpg",
  "country": "USA",
  "query": "true crime"
}
```
Episode rows (mode `episodes`):
```json
{
  "kind": "episode",
  "podcastId": "1200361736",
  "podcastTitle": "Example Show",
  "episodeId": "1000680000001",
  "title": "Episode 412: Example",
  "description": "Episode description, up to 2,000 characters",
  "releaseDate": "2026-12-10T08:00:00Z",
  "durationSec": 3120,
  "audioUrl": "https://traffic.example.com/episode412.mp3",
  "appleUrl": "https://podcasts.apple.com/us/podcast/example/id1200361736?i=1000680000001",
  "genres": ["True Crime"]
}
```
The values above illustrate the shape. Chart rows are podcast rows with `chartRank`. A row with `valid: false` explains a free error (for example missing input).
