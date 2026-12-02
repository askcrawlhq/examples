# AskCrawl with curl

```bash
export API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

## 1. Quote (free, creates nothing)

```bash
curl https://api.askcrawl.com/v1/answers/quote \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompts": ["best crm for small business"], "engines": ["chatgpt.web", "perplexity.web"], "samples": 3}'
```

`max_charge` is the most the job can cost and the amount held when you submit.

## 2. Submit (charged)

`Idempotency-Key` is an ID you choose: generate a new one for each submission (here with `uuidgen`) and reuse a value only to retry that same request, so no second job is created. `X-Max-Price` is your ceiling: if the job could cost more, nothing is submitted or charged. A submitted job cannot be cancelled.

```bash
curl https://api.askcrawl.com/v1/answers \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.02" \
  -d '{"prompts": ["best crm for small business"], "engines": ["chatgpt.web", "perplexity.web"], "samples": 3}'

export JOB_ID="the id from the response"
```

## 3. Check progress

Wait `retry_after_seconds` between checks. The job is done when `counts.pending` is 0.

```bash
curl https://api.askcrawl.com/v1/jobs/$JOB_ID -H "Authorization: Bearer $API_KEY"
```

## 4. Read the answers

Finished answers can be read while the job is still running. While `page.next_cursor` is not `null`, pass it as `cursor`.

```bash
curl "https://api.askcrawl.com/v1/answers?job_id=$JOB_ID" -H "Authorization: Bearer $API_KEY"
```

Each answer has `status`, `text`, `markdown` and `citations`. In `citations`, `cited: true` means the source was used in the answer, `false` means it was only found while searching, and `null` means the platform does not let us tell.

## 5. Brand and domain report (free)

```bash
curl https://api.askcrawl.com/v1/reports/visibility \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"job_ids\": [\"$JOB_ID\"], \"brand\": \"HubSpot\", \"domains\": [\"hubspot.com\"]}"
```

Every rate comes with `count`, `sample_size`, a 95% interval (`low`, `high`) and `enough`. See [Sampling and intervals](https://www.askcrawl.com/docs/sampling/) before drawing conclusions.

## Data endpoints

Search results pages, site search and web page content are single calls, charged only when data is returned. The list and prices are in the [catalog](https://api.askcrawl.com/v1/catalog/capabilities); for example:

```bash
curl "https://api.askcrawl.com/v1/serp/google/search?query=best+crm+for+small+business" \
  -H "Authorization: Bearer $API_KEY"
```
