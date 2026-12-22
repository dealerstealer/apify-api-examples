"""Bulk VIN recall check for a dealer inventory CSV.

Usage:
    pip install apify-client
    APIFY_TOKEN=... python vin_inventory_recall_check.py inventory.csv report.csv

inventory.csv needs a column named "vin" (any case). Other columns (stock #, price...) are kept.
Cost: $1.10 per 1,000 valid VINs. Invalid VINs / typos are free.
"""
import csv, os, sys
from apify_client import ApifyClient

ACTOR = "dealerstealer/vin-report-specs-recalls-complaints-nhtsa"
BATCH = 1000  # actor limit per run

def main(src, dst):
    with open(src, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("empty CSV")
    vin_col = next((c for c in rows[0] if c.strip().lower() == "vin"), None)
    if not vin_col:
        sys.exit('no "vin" column')
    vins = sorted({r[vin_col].strip().upper() for r in rows if r[vin_col].strip()})

    client = ApifyClient(os.environ["APIFY_TOKEN"])
    reports = {}
    for i in range(0, len(vins), BATCH):
        run = client.actor(ACTOR).call(run_input={"vins": vins[i:i + BATCH], "maxComplaints": 0})
        for it in client.dataset(run["defaultDatasetId"]).iterate_items():
            reports[it["vin"]] = it

    extra = ["year", "make", "model", "trim", "valid", "recall_count",
             "recall_components", "complaints_total", "crashes", "fires", "note"]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + extra)
        w.writeheader()
        for r in rows:
            rep = reports.get(r[vin_col].strip().upper(), {})
            veh = rep.get("vehicle") or {}
            rec = rep.get("recalls") or {}
            com = rep.get("complaints") or {}
            comps = sorted({x.get("component", "").split(":")[0] for x in rec.get("items") or [] if x.get("component")})
            w.writerow({**r,
                "year": veh.get("year", ""), "make": veh.get("make", ""),
                "model": veh.get("model", ""), "trim": veh.get("trim", ""),
                "valid": rep.get("valid", ""),
                "recall_count": rec.get("count", 0) if rec.get("found") else 0,
                "recall_components": "; ".join(comps),
                "complaints_total": com.get("total", 0) if com.get("found") else 0,
                "crashes": com.get("crashes", ""), "fires": com.get("fires", ""),
                "note": rep.get("error") or rec.get("note") or ""})
    print(f"{len(vins)} VINs -> {dst}")

if __name__ == "__main__":
    main(*sys.argv[1:3])
