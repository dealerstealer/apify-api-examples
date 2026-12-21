# YouTube Channel New Videos Monitor: Latest Uploads as JSON

Give it a list of YouTube channels (URL, @handle or UC... channel ID) or playlist IDs and get their latest uploads as clean JSON: title, URL, publish date, views, likes, description, thumbnail and a Shorts flag. Turn on **Only new videos** and schedule it: each run returns just the videos posted since the last run. **Price: $0.29 per 1,000 videos.** Rows with `valid:false` are free.

**Run it on Apify:** https://apify.com/datatools_lab/youtube-channel-new-videos-monitor

## What you get

One row per video:

- `videoId`, `title`, `url`, `isShort`
- `channelId`, `channelTitle`, `channelUrl`
- `publishedAt`, `updatedAt`
- `views`, `likes` (the values in YouTube's public feed at the time of the run)
- `description`, `thumbnail`
- `isNew` (not returned by an earlier only-new run), `checkedAt`
- `valid`, `input`, and `error` when something went wrong

## Who uses it

- Marketers and agencies tracking competitor or client channels
- Newsrooms, researchers and analysts watching channels for new uploads
- Slack, Make, Zapier and n8n flows that post new videos somewhere
- AI agents that need fresh uploads from a channel as JSON

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `channels` | array of strings | required | Channel URLs, @handles, UC... channel IDs or playlist IDs. Up to 1,000 per run. |
| `onlyNew` | boolean | `false` | Return only videos that earlier runs have not returned yet. |
| `includeShorts` | boolean | `true` | Include YouTube Shorts. |
| `maxVideosPerChannel` | integer | `15` | Latest videos per channel, 1 to 15. |
| `publishedWithinDays` | integer | `0` | Only videos from the last N days. 0 = no limit. |

## Example input

```json
{
  "channels": ["https://www.youtube.com/@GoogleDevelopers", "UC_x5XG1OV2P6uZZ5FSM9Ttw"],
  "onlyNew": true,
  "maxVideosPerChannel": 5
}
```

## Example output

```json
{
  "valid": true,
  "input": "UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "videoId": "abc123DEF45",
  "title": "Example video title",
  "url": "https://www.youtube.com/watch?v=abc123DEF45",
  "isShort": false,
  "channelId": "UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "channelTitle": "Google for Developers",
  "channelUrl": "https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "publishedAt": "2026-12-18T17:00:00+00:00",
  "updatedAt": "2026-12-19T01:00:00+00:00",
  "views": 56789,
  "likes": 1234,
  "description": "...",
  "thumbnail": "https://i1.ytimg.com/vi/abc123DEF45/hqdefault.jpg",
  "isNew": true,
  "checkedAt": "2026-12-20T05:00:00.000Z"
}
```

When a channel cannot be read you get a free row such as `{"valid": false, "input": "@nope", "error": "Channel not found on YouTube."}`.

## Pricing

- **$0.29 per 1,000 videos** ($0.00029 per video row).
- 100 channels x 15 videos = 1,500 rows = **$0.44**.
- A daily only-new check of 50 channels that post about one video a day = about 50 rows = **$0.015 per day**.
- Rows with `valid:false` (bad input, channel not found, no new videos) are free. Apify's small actor start charge applies as on every actor.

## Run it via API

```bash
curl -X POST 'https://api.apify.com/v2/acts/datatools_lab~youtube-channel-new-videos-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"channels":["@GoogleDevelopers"],"maxVideosPerChannel":5}'
```

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/youtube-channel-new-videos-monitor").call(
    run_input={"channels": ["@GoogleDevelopers"], "onlyNew": True}
)
for video in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(video.get("publishedAt"), video.get("title"), video.get("url"))
```

## Use with AI agents / MCP

Add `datatools_lab/youtube-channel-new-videos-monitor` as a tool in Apify's MCP server at `https://mcp.apify.com`. The input is short (a list of channels), each call costs fractions of a cent, and problems come back as `valid:false` rows with a plain-English `error`, so an agent can read and fix its own input.

## Scheduling and only-new mode

Create an Apify schedule (for example every hour or every morning) with `onlyNew: true`. The actor remembers which video IDs it already returned for each channel, so later runs return only new uploads. The first run returns the current latest videos and marks them as seen.

## How it works

The actor reads YouTube's public RSS video feed for each channel or playlist. A @handle is turned into a channel ID by reading the public channel page once. No login, no browser, no proxies; youtube.com robots.txt is checked before reading.

## Limits

- At most the 15 latest videos per channel per run (that is what YouTube's feed lists). For a full channel history use a full channel scraper.
- `views` and `likes` are the values in YouTube's feed at the time of the run.
- Private, deleted or terminated channels return a free `valid:false` row.

## FAQ

**Do I need a YouTube API key?** No.

**Can I monitor playlists?** Yes, paste the playlist URL or ID (PL...).

**When do new videos show up?** As soon as YouTube adds them to the channel's public feed; run on a schedule to catch them.
