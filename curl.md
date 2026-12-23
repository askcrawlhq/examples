# AskCrawl with curl

```bash
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?utm_source=github-examples
```

## 1. Quote (free, creates nothing)

```bash
curl https://api.askcrawl.com/v1/answers/quote \
  -H "Authorization: Bearer $ASKCRAWL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompts": ["best crm for small business"], "engines": ["chatgpt.web", "perplexity.web"], "samples": 3}'
```

`max_charge` is the most the job can cost and the amount held when you submit.

## 2. Submit (charged)

The example uses `jq` and a fixed request ID. Rerunning it retrieves the same job. `X-Max-Price` is your ceiling: if the job could cost more, nothing is submitted or charged. Only queued answers with no send attempt can be cancelled. Cancellation releases the hold.

```bash
# Rerun to get the same job at no extra charge. For a new run, change run-1 to run-2.
JOB_ID=$(jq -n empty && curl -sS https://api.askcrawl.com/v1/answers \
  -H "Authorization: Bearer $ASKCRAWL_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: examples-crm-curl-fa8ee6c8-run-1" \
  -H "X-Max-Price: 0.02" \
  -d '{"prompts": ["best crm for small business"], "engines": ["chatgpt.web", "perplexity.web"], "samples": 3}' | jq -ser '.[0].data.item.id // error(.[0].message // "Missing job ID")') &&
printf '%s\n' "$JOB_ID"
```

## 3. Check progress

Wait `retry_after_seconds` between checks. The job is done when `counts.pending` is 0.

```bash
test -n "$JOB_ID" && curl https://api.askcrawl.com/v1/jobs/$JOB_ID -H "Authorization: Bearer $ASKCRAWL_API_KEY"
```

## 4. Read the answers

Finished answers can be read while the job is still running. While `page.next_cursor` is not `null`, pass it as `cursor`.

```bash
test -n "$JOB_ID" && curl "https://api.askcrawl.com/v1/answers?job_id=$JOB_ID" -H "Authorization: Bearer $ASKCRAWL_API_KEY"
```

Each answer has `status`, `text`, `markdown` and `citations`. In `citations`, `cited: true` means the source was used in the answer, `false` means it was only found while searching, and `null` means the platform does not let us tell.

## 5. Brand and domain report (free)

```bash
curl https://api.askcrawl.com/v1/reports/visibility \
  -H "Authorization: Bearer $ASKCRAWL_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"job_ids\": [\"$JOB_ID\"], \"brand\": \"HubSpot\", \"domains\": [\"hubspot.com\"]}"
```

Every rate comes with `count`, `sample_size`, a 95% interval (`low`, `high`) and `enough`. See [Sampling and intervals](https://www.askcrawl.com/docs/sampling/) before drawing conclusions.

## Data endpoints

Search results pages, site search and web page content are single calls, charged per call. Failed calls are free. 17 of the 30 endpoints also charge when nothing is found; the [price list](https://www.askcrawl.com/pricing/) says which. The same list is in the [catalog](https://api.askcrawl.com/v1/catalog/capabilities) as JSON; for example:

```bash
# Rerun to get the same job at no extra charge. For a new run, change run-1 to run-2.
curl "https://api.askcrawl.com/v1/serp/google/search?query=best+crm+for+small+business" \
  -H "Authorization: Bearer $ASKCRAWL_API_KEY" \\
  -H "Idempotency-Key: examples-google-search-82e267cd-run-1"
```
