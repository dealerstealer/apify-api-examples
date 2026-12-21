# Bulk email validation for $0.20 per 1,000: a ZeroBounce / NeverBounce pre-filter

Clean a lead list before you pay a full SMTP verifier or send a cold campaign. Checks syntax, domain DNS and MX records, disposable providers (121,000+ domains), role addresses (info@, sales@) and common typos (gmial.com, hotmial.com). **No emails are sent.** Bad syntax, DNS errors and duplicates are free.

Actor: [Email Verifier & Validator: Bulk MX & Disposable](https://apify.com/dealerstealer/email-validator-mx-check)

**Try it free in 30 seconds:** open the actor and press *Start* with an empty input. You get 4 sample rows (valid, typo, disposable, role) at no cost.

## Why a pre-filter saves money

A typical scraped or bought list has 10 to 30% addresses that fail without any SMTP check: dead domains, no MX, disposable inboxes, typos. Remove them here at $0.20 per 1,000, then send only the rest to your SMTP verifier, which usually costs several dollars per 1,000. Fewer bounces also protect your sender reputation.

## Output per email

`verdict` (valid / risky / invalid / unknown), `reason`, `hasMx`, `mxProvider` (Google, Microsoft, Zoho...), `disposable`, `role`, `freeProvider`, and `didYouMean` when a typo is detected (bob@gmial.com → bob@gmail.com).

## curl

```bash
curl -X POST "https://api.apify.com/v2/acts/dealerstealer~email-validator-mx-check/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"emails": ["john.smith@gmail.com", "sales@stripe.com", "bob@gmial.com", "test@mailinator.com"]}'
```

## Clean leads from another scraper in one step

If your leads come from an Apify scraper (Google Maps, Apollo export, LinkedIn, a website contact scraper), pass its dataset directly:

```json
{ "datasetId": "YOUR_DATASET_ID", "emailField": "email", "onlyValid": true }
```

With `onlyValid: true` you get and pay only for valid rows. Arrays of emails in one field are supported.

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
emails = [line.strip() for line in open("leads.csv") if "@" in line]
run = client.actor("dealerstealer/email-validator-mx-check").call(run_input={"emails": emails})
good = [r["email"] for r in client.dataset(run["defaultDatasetId"]).iterate_items() if r["verdict"] == "valid"]
print(len(good), "of", len(emails), "look deliverable")
```

## n8n / Make / Zapier

HTTP Request (POST) to `https://api.apify.com/v2/acts/dealerstealer~email-validator-mx-check/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN` with body `{"emails": ["{{ $json.email }}"]}`. Add an IF node on `verdict == "valid"` before your CRM or email-sending step.

## Limits, honestly

This is not an SMTP mailbox check: it cannot tell whether a specific inbox exists on a valid domain. That is why it is a pre-filter. For a final send-or-not decision on high-value lists, follow it with an SMTP verifier.
