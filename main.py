"""Google Jobs listings for a job title and place, as CSV.

    pip install -r requirements.txt
    export APIFY_TOKEN=...            # Apify Console > Settings > API & Integrations
    python main.py --query "data engineer" --location "New York" --country us

Runs the Apify Actor mainspring/google-jobs-scraper and writes one CSV row per job.
--dataset <id> reads the results of an earlier run instead (no new run, no charge).
"""
import argparse
import csv
import json
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = "mainspring/google-jobs-scraper"
FIELDS = ["title", "company", "location", "posted", "salary", "via", "apply_link"]


def parse_args():
    p = argparse.ArgumentParser(description="Google Jobs listings for a job title and place, as CSV.")
    p.add_argument("--query", default="data engineer", help='job title or keywords, e.g. "registered nurse"')
    p.add_argument("--location", default="New York", help='city or region, e.g. "London"; empty for the whole country')
    p.add_argument("--country", default="us", help="two-letter country code: us, gb, ca, in, de, fr, es ...")
    p.add_argument("--max-jobs", type=int, default=10, help="jobs to fetch, 1 to 100 (each one is charged)")
    p.add_argument("--max-usd", type=Decimal, default=Decimal("1.00"),
                   help="stop the run once it has charged this much (default 1.00)")
    p.add_argument("--dataset", help="read this dataset id, or an exported .json file, instead of starting a run")
    p.add_argument("--out", help="CSV file to write (default: print to the screen)")
    return p.parse_args()


def fetch_jobs(args):
    if args.dataset and args.dataset.endswith(".json"):
        with open(args.dataset, encoding="utf-8") as f:
            return json.load(f)
    client = ApifyClient(os.environ["APIFY_TOKEN"])
    if args.dataset:
        return list(client.dataset(args.dataset).iterate_items())
    run_input = {
        "queries": [args.query],
        "location": args.location,
        "country": args.country,
        "maxResultsPerQuery": args.max_jobs,
    }
    run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=args.max_usd)
    status = getattr(run.status, "value", run.status)
    if status != "SUCCEEDED":
        sys.exit(f"run {run.id} ended {status}")
    return list(client.dataset(run.default_dataset_id).iterate_items())


def to_rows(jobs):
    rows = []
    for j in jobs:
        salary = j.get("salary") or {}
        posted = j.get("posted_at_estimate") or (j.get("detected_extensions") or {}).get("posted_at")
        rows.append({
            "title": j.get("title"),
            "company": j.get("company_name"),
            "location": j.get("location"),
            "posted": posted,  # a date estimated from Google's "3 days ago", else Google's own words
            "salary": salary.get("raw") if isinstance(salary, dict) else salary,
            "via": j.get("via"),
            "apply_link": j.get("apply_link"),
        })
    return rows


def main():
    args = parse_args()
    rows = to_rows(fetch_jobs(args))
    out = open(args.out, "w", newline="", encoding="utf-8") if args.out else sys.stdout
    w = csv.DictWriter(out, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(rows)
    if args.out:
        out.close()
        print(f"{len(rows)} jobs -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
