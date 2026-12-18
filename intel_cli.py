#!/usr/bin/env python3
"""Zero-dependency B2B Intelligence CLI powered by Apify Store Actors."""
import argparse, json, os, sys, urllib.request

ACTORS = {
    "enrich": "toanbd_dev~b2b-domain-signal-enricher",
    "sec": "toanbd_dev~sec-edgar-filings-insider-monitor",
    "hn": "toanbd_dev~hackernews-b2b-signals-jobs-monitor",
    "github": "toanbd_dev~github-rising-oss-releases-radar",
    "trials": "toanbd_dev~clinicaltrials-gov-studies-monitor",
}

def run_actor(key, payload, token):
    slug = ACTORS[key]
    url = f"https://api.apify.com/v2/acts/{slug}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode("utf-8"))

def main():
    p = argparse.ArgumentParser(description="Run B2B Intelligence & AI Signal pipelines.")
    p.add_argument("tool", choices=ACTORS.keys())
    p.add_argument("--input", required=True, help="JSON string input payload")
    p.add_argument("--out", help="Optional output JSON file")
    args = p.parse_args()
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Set APIFY_TOKEN environment variable first.")
    res = run_actor(args.tool, json.loads(args.input), token)
    txt = json.dumps(res, ensure_ascii=False, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(txt)
        print(f"Saved {len(res)} items to {args.out}")
    else:
        print(txt)

if __name__ == "__main__":
    main()
