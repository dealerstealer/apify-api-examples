# Sports Scores API: NFL, NBA, MLB, NHL & Soccer, $0.80 per 1,000 games

**What it does:** gives you scores and schedules for 14 leagues for any day or date range, in one flat format for every sport.
**What you get:** one JSON row per game with both teams, score, status (scheduled / in progress / final), winner, team records, venue, TV channel and the betting line (spread and over/under) when one is published.
**What it costs: $0.80 per 1,000 games ($0.0008 per game)** plus Apify's run-start charge of $0.00005. A full NBA night (10-15 games) costs about one cent.

Leagues: **NFL, NCAA Football, NBA, WNBA, NCAA Men's Basketball, MLB, NHL, MLS, Premier League, La Liga, Serie A, Bundesliga, Ligue 1, UEFA Champions League.**

Data comes from ESPN's public scoreboard JSON (no login, no API key, no browser, no proxy). The actor checks the source's robots.txt before fetching. Not affiliated with ESPN.

## Why this one
- **Cheapest per game among the popular sports actors.** $0.80 per 1,000 games. Comparable actors charge $1.00-$2.56 per 1,000 games.
- **One format for every league.** NBA, NHL and Premier League rows have the same fields, so one table or one agent prompt works for all sports.
- **Date ranges and a team filter.** Get a whole week of Lakers games or every Arsenal result of the month in one run.
- **Small memory (256 MB).** No hidden cost from a big default memory.

## Who uses it
- Sports websites, newsletters, Discord and Telegram bots that post daily results
- Betting and fantasy tools that need the closing line next to the final score
- Analysts building a results history across US leagues and European soccer
- AI agents answering "who won last night?" or "when do the Knicks play next?"

## Input
| Field | What to put | Default |
|---|---|---|
| `leagues` | Any of `nfl`, `ncaaf`, `nba`, `wnba`, `ncaab`, `mlb`, `nhl`, `mls`, `epl`, `laliga`, `seriea`, `bundesliga`, `ligue1`, `ucl` | `["nba"]` |
| `dates` | Days as `YYYY-MM-DD` | today (US Eastern) |
| `dateFrom` / `dateTo` | A date range, up to 31 days per run | - |
| `teams` | Team name, part of a name or abbreviation: `Lakers`, `LAL`, `Arsenal` | all teams |
| `finishedOnly` | `true` = only completed games | `false` |
| `maxGames` | Cap on returned (billed) games | `5000` |

## Example input
```json
{
  "leagues": ["nba", "epl"],
  "dateFrom": "2026-12-13",
  "dateTo": "2026-12-14",
  "teams": ["Knicks", "Arsenal"],
  "finishedOnly": true
}
```

## Example output (one row)
```json
{
  "valid": true,
  "league": "nba",
  "leagueName": "NBA",
  "date": "2026-12-14",
  "gameId": "401810123",
  "name": "Boston Celtics at New York Knicks",
  "shortName": "BOS @ NY",
  "startTime": "2026-12-15T00:30Z",
  "status": "final",
  "statusDetail": "Final",
  "completed": true,
  "homeTeam": "New York Knicks",
  "homeAbbr": "NY",
  "homeScore": 112,
  "homeRecord": "18-7",
  "awayTeam": "Boston Celtics",
  "awayAbbr": "BOS",
  "awayScore": 108,
  "awayRecord": "17-8",
  "winner": "New York Knicks",
  "venue": "Madison Square Garden",
  "city": "New York, NY",
  "broadcast": "ESPN",
  "bettingLine": "NY -2.5",
  "overUnder": 224.5,
  "oddsProvider": "ESPN BET",
  "link": "https://www.espn.com/nba/game/_/gameId/401810123",
  "error": null
}
```
The row above shows the format; team names and numbers in your run come from the live scoreboard. `winner` is `"draw"` for a drawn soccer match and `null` until a game is final. Betting fields are `null` when no line is published (common for finished soccer games).

## What it costs
| Run | Games | Cost |
|---|---|---|
| Tonight's NBA slate | ~12 | ~$0.01 |
| One Premier League matchday | 10 | $0.008 |
| A month of one NHL team | ~15 | ~$0.012 |
| Every NBA + NHL game for 31 days | ~450 | ~$0.36 |

Each returned game is one billed event. If no game matches your input (an off day, a team that does not play, a bad date), you get **one** explanation row with `valid: false` and an `error` text instead of an empty result; that row is billed like one game ($0.0008). A run summary with notes per league and day is saved in the key-value store as `SUMMARY` (free).

## Run it on Apify
Open [datatools_lab/sports-scores-multi-league](https://apify.com/datatools_lab/sports-scores-multi-league) and press Start, or call it from code.

## Call it from code
curl:
```bash
curl -X POST "https://api.apify.com/v2/acts/datatools_lab~sports-scores-multi-league/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"leagues":["nba"],"finishedOnly":true}'
```

Python:
```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("datatools_lab/sports-scores-multi-league").call(run_input={
    "leagues": ["nfl", "nba"],
    "dates": ["2026-12-14"],
    "finishedOnly": True,
})
for game in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(game["awayTeam"], game["awayScore"], "@", game["homeTeam"], game["homeScore"], game["status"])
```

## Use with AI agents / MCP
Add the actor to the Apify MCP server: `https://mcp.apify.com?tools=datatools_lab/sports-scores-multi-league`. It works in Claude, ChatGPT, Cursor, LangChain, n8n, Make and Zapier. Good prompts: "Who won the NHL games last night?", "List every Lakers game next week with TV channel", "Premier League results this weekend with scores". Rows are flat JSON with short field names, so an agent can read them without post-processing. Agents can also pay per run with Apify's agent payments (x402), no Apify subscription needed.

## FAQ
**Live scores?** Yes: games in progress have `status: "in_progress"` and the current score. Schedule the actor every few minutes for a live feed.
**Future games?** Yes, pass future dates to get the schedule with start time, venue, TV and the opening line.
**Player stats or box scores?** Not in this actor: it returns one row per game.
**Time zone?** `startTime` is UTC. "Today" means the current US Eastern date, as on ESPN.

## Limits
- Up to 31 days per run; split longer histories into several runs.
- Data is what the public scoreboard shows; very old seasons may miss betting lines or records.
- No personal data is collected.
