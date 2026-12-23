# Domain Availability Checker + WHOIS (RDAP) - Apify actor

This actor bulk-checks domain availability by querying each TLD registry's official RDAP server using the IANA bootstrap list. It returns a definite "available" or "registered" status for supported TLDs, along with registrar, creation/expiry dates, nameservers, DNSSEC, and registry status flags. Pricing is $1.90 per 1,000 domains with a definite answer; the only start charge is Apify's standard $0.00005 per run, and unknown results are free. Optional DNS and SSL details for registered domains at the same price.

## What you get
- **domain** – checked domain name
- **tld** – top-level domain
- **status** – "available", "registered", or "unknown"
- **available** – boolean (true/false/null)
- **registrar** – registrar name (registered only)
- **registrarIanaId** – IANA registrar ID (registered only)
- **createdAt**, **updatedAt**, **expiresAt** – ISO timestamps (registered only)
- **daysUntilExpiry**, **domainAgeDays** – integers (registered only)
- **expiringSoon** – boolean flag if within `expiringWithinDays` threshold
- **registryStatus** – array of EPP status codes (registered only)
- **nameservers** – array of nameserver hostnames (registered only)
- **dnssec** – boolean (registered only)
- **rdapUrl** – RDAP endpoint used for the check
- **reason** – explanation for "unknown" or "available" status
- **valid** – true when the answer is definite (available or registered)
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
| domains | array[string] | Exact domain names (URLs cleaned, IDN converted) |
| names | array[string] | Bare names to combine with `tlds` |
| tlds | array[string] | TLDs to check (e.g., `com`, `io`, `ai`, `co.uk`) |
| tldPreset | string | Preset: `startup`, `generic`, `country`, `top25` |
| expiringWithinDays | integer | Adds `expiringSoon` flag for domains expiring within this window |
| onlyAvailable | boolean | Output only available domains; registered and unknown ones are left out and not charged |
| dns | boolean | For registered domains, also return DNS records and an SPF/DMARC check. Same price |
| ssl | boolean | For registered domains, also return SSL certificate issuer, validity dates and days left. Same price |
| maxDomains | integer | Default 1000, maximum 10000 |

## Example input
```json
{
  "names": ["brightmoth"],
  "tlds": ["com", "io", "ai"],
  "domains": ["example.com"],
  "expiringWithinDays": 30
}
```

## Example output (real run, 22 Dec 2026)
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

## Run it from code

### cURL
```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~domain-pack-rdap-dns-ssl/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"names":["brightmoth"],"tlds":["com","io","ai"]}'
```

### Python (apify-client)
```python
from apify_client import ApifyClient

client = ApifyClient(token="YOUR_APIFY_TOKEN")
run = client.actor("dealerstealer/domain-pack-rdap-dns-ssl").call(
    run_input={"names": ["brightmoth"], "tlds": ["com", "io", "ai"]}
)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Use with AI agents / MCP
Add the actor as a tool via the Apify MCP server: `https://mcp.apify.com?tools=dealerstealer/domain-pack-rdap-dns-ssl`. Each result row includes a clear `status` field ("available", "registered", or "unknown") that agents can branch on directly.

Run it on Apify: https://apify.com/dealerstealer/domain-pack-rdap-dns-ssl

## Pricing
$0.0019 per domain with a definite answer (available or registered) = $1.90 per 1,000. The only start charge is Apify's standard $0.00005 per run. Unknown answers (registry has no RDAP, timeout, rate limit), invalid input, errors and domains left out by onlyAvailable are free.

## Limits
- TLDs without a public RDAP server (for example `.de` and `.io`) return status "unknown" for free.
- "Available" means the registry has no record (RDAP 404); premium or reserved names can still be blocked at checkout.
- Personal registrant contact data is NOT returned (only registrar, dates, status, nameservers).
- Maximum 10,000 domains per run.
