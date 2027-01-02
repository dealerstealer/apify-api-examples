# Domain Availability Checker + WHOIS (RDAP)

**Run it on Apify:** https://apify.com/dealerstealer/domain-pack-rdap-dns-ssl


Bulk-checks whether domains are available or registered by querying each TLD registry's official RDAP server (server list from the IANA bootstrap at https://data.iana.org/rdap/dns.json). Endings that the IANA list misses are asked at their registry too, so you get a real yes or no there as well: `.co`, `.io`, `.me`, `.sh`, `.ac`, `.vc` over RDAP, and `.us`, `.de`, `.it`, `.dk`, `.ie`, `.mx`, `.cn`, `.sk`, `.lt`, `.hu`, `.tr` over the registry's official WHOIS server. No proxies and no API key required. Returns a definite "available" or "registered" status for $0.49 per 1,000 domains with a definite answer and the only start charge is Apify's standard $0.00005 per run. Optional DNS records (with SPF/DMARC check) and SSL certificate details for registered domains at the same price. Unknown answers (no registry service, timeout, rate limit), names the registry has blocked, invalid input, errors and domains left out by onlyAvailable are free.

**Your list can stay where it is:** give the link of a Google Sheet or CSV file in `csvUrl`, or the ID of a dataset (for example a Google Maps export). The column with the domains or websites is found by itself, and `keepColumns` copies your own columns, such as the company name, into each result.

**Watch a list for changes:** set `onlyChanges` and schedule the run. You get only the domains that became available, were registered, moved to another registrar, changed nameservers or status, were renewed, or are about to expire. Unchanged domains are free.

## What you get

- **domain** – checked domain name
- **tld** – top-level domain
- **status** – `available`, `registered`, `unavailable` (nobody has it, but you cannot buy it: blocked, reserved, or an ending closed to the public such as `.gov`), or `unknown`
- **checkedVia** – `rdap` or `whois` (registry answer) or `dns` (live nameservers prove it is registered, no WHOIS details; free)
- **requestedAs** – the hostnames you sent when they were subdomains: `docs.github.com` is checked as `github.com`
- **available** – boolean (true/false/null)
- **likelyAvailable** – `true` on some `unknown` rows: the registry gave no answer, but DNS says the name does not exist. A free hint, confirm it at a registrar
- **registrar** – registrar name (registered only)
- **registrarIanaId** – IANA registrar ID (registered only)
- **createdAt**, **updatedAt**, **expiresAt** – ISO timestamps, or a plain date where the registry gives no time zone (registered only)
- **daysUntilExpiry**, **domainAgeDays** – integers (registered only)
- **expiringSoon** – boolean flag if within `expiringWithinDays` threshold
- **registryStatus** – array of EPP status codes (registered only)
- **nameservers** – array of nameserver hostnames
- **dnssec** – boolean (registered only)
- **rdapUrl** – RDAP endpoint used for the check (empty for WHOIS answers)
- **reason** – explanation for `unknown` or `available` status
- **valid** – true when the answer is definite (available or registered)
- **change**, **changes** – only with `onlyChanges`: what happened and each field before and after
- **source** – your own columns from the file or dataset (only with `keepColumns`)
- **checkedAt** – ISO timestamp of the check
- **warnings** – plain-language flags for registered domains (expires in under 30 days, SSL expiring or untrusted, no SPF, no DMARC)
- **dns**, **ssl** – extra objects when the `dns` / `ssl` options are on

## Who uses it

- Founders and namers verifying brand name availability across TLDs
- Domain investors screening large lists for acquisition targets
- Brand-protection teams monitoring look-alike domains
- SEO and agency teams auditing client portfolios
- AI agents needing a reliable yes/no on domain availability

## Input

| field | type | description |
|-------|------|-------------|
| domains | array[string] | Exact domain names, one per line or several separated by commas; URLs and email addresses are cleaned to the domain, IDN converted to punycode. An entry that is not a domain comes back as a free row with `status: "invalid"` |
| csvUrl | string | Public link to a CSV, TSV or TXT file, a Google Sheet ("Anyone with the link"), Dropbox or GitHub, up to 25 MB |
| datasetId | string | ID of an Apify dataset to read domains or websites from |
| urlField | string | Column or field with the domain. Empty = found by itself |
| keepColumns | array[string] | Your own columns to copy into `source` of each result. `*` = every column, up to 40 |
| names | array[string] | Bare second-level names (e.g., `brightmoth`) |
| tlds | array[string] | TLDs to combine with `names` (e.g., `com`, `io`, `co.uk`) |
| tldPreset | string | Preset list: `startup`, `generic`, `country`, `top25` |
| expiringWithinDays | integer | Adds `expiringSoon` flag for domains expiring within this window |
| onlyAvailable | boolean | Output only available domains; registered and unknown ones are left out and not charged |
| onlyChanges | boolean | Return only domains that changed since the last run of the same monitor. Unchanged ones are free |
| monitorName | string | A separate memory for each domain list, for example `client-domains` |
| dns | boolean | For registered domains, also return A, AAAA, MX, NS, TXT, CAA records and an SPF/DMARC check. Same price |
| ssl | boolean | For registered domains, also return SSL certificate issuer, validity dates and days left. Same price |
| maxDomains | integer | Default 1000, maximum 10000 |

Field names common in other Actors work too (`maxItems`, `maxResults`, `limit`, `startUrls`): they are read as the matching field here, and the last line of the run says how each one was read.

## Example input

```json
{
  "names": ["brightmoth"],
  "tlds": ["com", "io", "ai"],
  "domains": ["example.com"],
  "expiringWithinDays": 30
}
```

## Check a Google Sheet or CSV file

```json
{
  "csvUrl": "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit#gid=0",
  "keepColumns": ["Company", "Owner"],
  "expiringWithinDays": 60
}
```

- Links, `www.` and subdomains in the column are fine: `https://www.example.com/about` is checked as `example.com`. A domain that stands in several rows is checked and paid once, with the columns of the first row.
- Title or note lines above the real header (up to 5) and empty rows are skipped.
- A list of bare names (no dot in any row) is combined with `tlds` or `tldPreset`. In a list with domains, cells such as `none` or `n/a` are free `invalid` rows.
- A link that cannot be opened, or a wrong column name, gives one free row that says what to fix and lists the columns.
- Up to 50,000 rows are read. `maxDomains` (default 1,000) decides how many domains are checked.
- With `onlyChanges` and a schedule, the sheet is read again on every run, so you edit the list in the sheet.

## Tested on real lists (Dec 2026)

- A public Google Sheet with 805 startups, 230 of them with a website (30 Dec 2026): 20 seconds, 206 paid answers, 24 free rows. Two of those domains came back as `available`: they are no longer registered, and the company name from the sheet stands next to them.
- 3 names across 90 endings, 268 domains: 34 seconds, 218 clear answers, 50 free `unknown` rows. The version before gave 189 on the same list, four of them wrong (see the last point).
- 99 domains of well-known sites in 60+ endings: 34 seconds, 98 clear answers.
- `google.studio`, `google.agency`, `google.life` and `google.world` have no owner in the registry, yet nobody can buy them: a blocking service holds the names. They come back as `unavailable` with that reason, not as `available`.

## Example output (real run, 22 Dec 2026)

Registered domain:

```json
{
  "domain": "example.com",
  "tld": "com",
  "status": "registered",
  "available": false,
  "registrar": "RESERVED-Internet Assigned Numbers Authority",
  "registrarIanaId": "376",
  "createdAt": "1995-08-14T04:00:00Z",
  "updatedAt": "2026-08-14T08:01:43Z",
  "expiresAt": "2027-08-13T04:00:00Z",
  "daysUntilExpiry": 233,
  "domainAgeDays": 11454,
  "expiringSoon": false,
  "registryStatus": ["client delete prohibited", "client transfer prohibited", "client update prohibited"],
  "nameservers": ["elliott.ns.cloudflare.com", "hera.ns.cloudflare.com"],
  "dnssec": true,
  "rdapUrl": "https://rdap.verisign.com/com/v1/domain/example.com",
  "reason": null,
  "valid": true,
  "checkedAt": "2026-12-22T04:47:09.827Z"
}
```

Available domain:

```json
{
  "domain": "brightmoth.ai",
  "tld": "ai",
  "status": "available",
  "available": true,
  "registrar": null,
  "expiresAt": null,
  "nameservers": [],
  "reason": "Registry has no record of this domain (RDAP 404). Premium or reserved names can still be blocked at checkout.",
  "valid": true
}
```

## Domain drop and expiry alerts

```json
{
  "domains": ["example.com", "a-name-i-want.com"],
  "onlyChanges": true,
  "monitorName": "names-i-want",
  "expiringWithinDays": 30
}
```

1. Save this input as an Apify task and add a daily schedule.
2. The first run returns every domain once with `change: "first_check"`. That is the starting point.
3. Later runs return only changes. When nothing changed you get one free row with a `note`.

| `change` | Meaning |
|---|---|
| `became_available` | The registry no longer has the domain |
| `became_registered` | Someone registered it |
| `re_registered` | Registered again: the creation date is different |
| `details_changed` | Registrar, expiry date, nameservers or registry status changed (for example `pending delete`) |
| `expiring_soon` | It came inside `expiringWithinDays` |

Add `onlyAvailable: true` to hear only about domains you can register. If a registry does not answer, the last known state is kept and nothing is reported or billed. This is a scheduled check, not a drop-catching service: it does not register domains.

## Run it from code

**cURL**

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~domain-pack-rdap-dns-ssl/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"names":["brightmoth"],"tlds":["com","io","ai"]}'
```

**Python (apify-client)**

```python
# pip install "apify-client>=3"  (Python 3.11 or newer)
from apify_client import ApifyClient

client = ApifyClient(token="YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/domain-pack-rdap-dns-ssl").call(
    run_input={"names": ["brightmoth"], "tlds": ["com", "io", "ai"]}
)

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

**Node.js**

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });
const run = await client.actor('dealerstealer/domain-pack-rdap-dns-ssl').call({
  domains: ['example.com'], onlyChanges: true, monitorName: 'names-i-want', expiringWithinDays: 30,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const d of items) console.log(d.domain, d.status, d.change, d.changes);
```

## Use with AI agents / MCP

Add the actor as a tool via the Apify MCP server:

```
https://mcp.apify.com?tools=dealerstealer/domain-pack-rdap-dns-ssl
```

Each result row includes a clear `status` field (`available`, `registered`, `unavailable`, or `unknown`) and a boolean `available` field, making it trivial for agents to branch logic.

## Pricing

$0.00049 per domain with a definite answer (`available` or `registered`) = $0.49 per 1,000. The only start charge is Apify's standard $0.00005 per run. Unknown answers (no registry service, timeout, rate limit), blocked names, registered names without registrar and dates, invalid input, and errors are free.

## Limits

- Endings whose registry offers no public service we may use (for example `.ch`, `.eu`, `.es`, `.se`, `.be`, `.at`, `.jp`) can only be confirmed as `registered`, through DNS and for free. If DNS has no such name the status is `unknown` with `likelyAvailable: true`, never `available`: a registered name without nameservers looks the same.
- `.io`, `.me`, `.sh`, `.ac` and `.vc` share one registry service that limits automated lookups: up to 500 of them get a registry answer per run, the rest are checked through DNS for free.
- Registries behind WHOIS and `.co` are asked gently, one or a few at a time, with a limit per run: 100 names each for `.co` and `.us`, 200 for each other WHOIS ending. Names above the limit are checked through DNS for free: split a longer list into several runs.
- `.de` and `.co` registries only confirm that a name is taken. Such rows have no registrar or dates and are free; `available` rows are normal paid answers. `.hu` returns only the creation date. `.de` names with special letters (`münchen.de`) are checked through DNS only.
- If a registry keeps refusing lookups, the rest of its names are checked through DNS instead of waiting.
- `.br` is not queried: its registry forbids commercial use of RDAP data. Such domains are only confirmed as `registered` through DNS.
- Subdomains are checked as their registrable domain (Public Suffix List); a bare suffix such as `co.uk` is skipped.
- `available` means the registry has no record (RDAP 404 or the WHOIS equivalent); premium or reserved names can still be blocked at checkout.
- Personal registrant contact data is **not** returned (only registrar, dates, status, nameservers).
- Maximum 10,000 domains per run (default 1,000).
- Up to 30 domains are checked at the same time, at most 6 at one registry, so one slow registry does not hold up the others.
- The run stops cleanly shortly before its time limit and says how many domains are left. After a restart of the same run, delivered domains are not checked or billed again.

