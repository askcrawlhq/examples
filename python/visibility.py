"""Brand mention and domain citation rates, with 95% intervals, for jobs you have already collected.

Reports are free. Standard library only (Python 3.9+).

    export ASKCRAWL_API_KEY="your key"
    python visibility.py --brand "Acme" --domain acme.com JOB_ID [JOB_ID ...]
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.askcrawl.com"


def pct(rate):
    if rate is None:
        return "n/a"
    if not rate["enough"]:
        return f"{rate['count']}/{rate['sample_size']} (not enough data)"
    return f"{rate['value']:.0%} ({rate['low']:.0%} to {rate['high']:.0%}, n={rate['sample_size']})"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("jobs", nargs="+")
    parser.add_argument("--brand")
    parser.add_argument("--alias", action="append", default=[], help="another way the brand is written")
    parser.add_argument("--domain", action="append", default=[])
    args = parser.parse_args()
    if not args.brand and not args.domain:
        sys.exit("Give --brand, --domain, or both.")

    body = {"job_ids": args.jobs}
    if args.brand:
        body["brand"] = args.brand
        body["aliases"] = args.alias
    if args.domain:
        body["domains"] = args.domain
    request = urllib.request.Request(
        API + "/v1/reports/visibility",
        data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + os.environ["ASKCRAWL_API_KEY"], "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            report = json.load(response)["data"]["item"]
    except urllib.error.HTTPError as error:
        problem = json.load(error)
        sys.exit(f"{problem['code']}: {problem['message']} {problem.get('docs_url', '')}")

    # One row per platform and set of capture conditions. Rates are not rankings: overlapping intervals mean "not clear".
    for row in report["rows"]:
        surface = row["conditions"].get("surface")
        print(f"{row['engine']} ({surface}), {row['prompt_count']} prompts")
        print(f"  answered:  {pct(row.get('answer_rate'))}")
        if args.brand:
            print(f"  mentioned: {pct(row.get('mention_rate'))}")
        if args.domain:
            print(f"  cited:     {pct(row.get('citation_rate'))}")


if __name__ == "__main__":
    main()
