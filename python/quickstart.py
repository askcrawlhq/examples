"""Ask AI platforms a question several times and read back the answers and sources.

Standard library only (Python 3.9+).

    export API_KEY="your key"
    python quickstart.py                      # quote only: free, creates nothing
    python quickstart.py --submit             # submit a real job, then wait and print the answers

Edit PROMPTS, ENGINES and SAMPLES below. Platform IDs and prices: https://api.askcrawl.com/v1/catalog
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

API = "https://api.askcrawl.com"
PROMPTS = ["best crm for small business"]
ENGINES = ["chatgpt.web", "perplexity.web"]
SAMPLES = 3  # each prompt is asked this many times on each platform


def call(method, path, body=None, headers=None):
    request = urllib.request.Request(
        API + path,
        method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["API_KEY"],
            "Content-Type": "application/json",
            **(headers or {}),
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        problem = json.load(error)
        # Errors are never charged, except settlement_unknown: retry with the same Idempotency-Key.
        sys.exit(f"{problem['code']}: {problem['message']} (charged: {problem.get('charged')}) {problem.get('docs_url', '')}")


def main():
    if "API_KEY" not in os.environ:
        sys.exit("Set API_KEY first: https://www.askcrawl.com/console/keys/")
    body = {"prompts": PROMPTS, "engines": ENGINES, "samples": SAMPLES}

    quote = call("POST", "/v1/answers/quote", body)["data"]["item"]
    print(f"{quote['answers']} answers, at most ${quote['max_charge']}")
    for row in quote["engines"]:
        print(f"  {row['engine']}: {row['answers']} x ${row['price']}")
    if "--submit" not in sys.argv:
        print("Quote only. Run with --submit to collect (this is charged).")
        return

    # The same Idempotency-Key on a retry returns the same job instead of creating a second one.
    key = os.environ.get("IDEMPOTENCY_KEY") or f"quickstart-{uuid.uuid4()}"
    job = call("POST", "/v1/answers", body, {"Idempotency-Key": key, "X-Max-Price": quote["max_charge"]})["data"]["item"]
    print(f"job {job['id']} submitted (Idempotency-Key {key})")

    while True:
        job = call("GET", f"/v1/jobs/{job['id']}")["data"]["item"]
        counts = job["counts"]
        print(f"  {job['status']}: {counts}  charged ${job['charged']}")
        if counts["pending"] == 0:
            break
        time.sleep(job.get("retry_after_seconds") or 15)

    cursor = None
    while True:
        query = urllib.parse.urlencode({"job_id": job["id"], **({"cursor": cursor} if cursor else {})})
        page = call("GET", f"/v1/answers?{query}")
        for answer in page["data"]["items"]:
            print(f"\n[{answer['engine']} run {answer['sample']['index']}/{answer['sample']['of']}] {answer['status']}")
            if answer["status"] != "answered":
                continue
            print((answer["text"] or "")[:300])
            for source in answer["citations"] or []:
                # cited: True = used in the answer, False = only found while searching, None = cannot tell
                print(f"  - {source['domain']}  cited={source['cited']}  {source['url']}")
        cursor = (page.get("page") or {}).get("next_cursor")
        if not cursor:
            break


if __name__ == "__main__":
    main()
