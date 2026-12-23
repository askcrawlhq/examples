// Ask AI platforms a question several times and read back the answers and sources.
// Node.js 18+, no packages.
//
//   export ASKCRAWL_API_KEY="your key"
//   node quickstart.mjs            # quote only: free, creates nothing
//   node quickstart.mjs --submit   # submit a real job, then wait and print the answers
//
// Edit PROMPTS, ENGINES and SAMPLES below. Platform IDs and prices: https://api.askcrawl.com/v1/catalog
import { createHash } from "node:crypto";

const API = "https://api.askcrawl.com";
const PROMPTS = ["best crm for small business"];
const ENGINES = ["chatgpt.web", "perplexity.web"];
const SAMPLES = 3; // each prompt is asked this many times on each platform

if (!process.env.ASKCRAWL_API_KEY) throw new Error("Set ASKCRAWL_API_KEY first: https://www.askcrawl.com/console/keys/?utm_source=github-examples");

async function call(method, path, body, headers = {}) {
  const response = await fetch(API + path, {
    method,
    headers: { Authorization: `Bearer ${process.env.ASKCRAWL_API_KEY}`, "Content-Type": "application/json", ...headers },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const payload = await response.json();
  if (!response.ok) {
    // Errors are never charged, except settlement_unknown: retry with the same Idempotency-Key.
    throw new Error(`${payload.code}: ${payload.message} (charged: ${payload.charged}) ${payload.docs_url ?? ""}`);
  }
  return payload;
}

const body = { prompts: PROMPTS, engines: ENGINES, samples: SAMPLES };
const quote = (await call("POST", "/v1/answers/quote", body)).data.item;
console.log(`${quote.answers} answers, at most $${quote.max_charge}`);
for (const row of quote.engines) console.log(`  ${row.engine}: ${row.answers} x $${row.price}`);
if (!process.argv.includes("--submit")) {
  console.log("Quote only. Run with --submit to collect (this is charged).");
  process.exit(0);
}

// Same inputs reuse the same job. Change run-1 to run-2 for another collection.
const digest = createHash("sha256").update(JSON.stringify(body)).digest("hex").slice(0, 12);
const key = process.env.IDEMPOTENCY_KEY || `examples-node-${digest}-run-1`;
let job = (await call("POST", "/v1/answers", body, { "Idempotency-Key": key, "X-Max-Price": quote.max_charge })).data.item;
console.log(`job ${job.id} submitted (Idempotency-Key ${key})`);

while (true) {
  job = (await call("GET", `/v1/jobs/${job.id}`)).data.item;
  console.log(`  ${job.status}: ${JSON.stringify(job.counts)}  charged $${job.charged}`);
  if (job.counts.pending === 0) break;
  await new Promise((done) => setTimeout(done, (job.retry_after_seconds ?? 15) * 1000));
}

let cursor = null;
do {
  const query = new URLSearchParams({ job_id: job.id, ...(cursor ? { cursor } : {}) });
  const page = await call("GET", `/v1/answers?${query}`);
  for (const answer of page.data.items) {
    console.log(`\n[${answer.engine} run ${answer.sample.index}/${answer.sample.of}] ${answer.status}`);
    if (answer.status !== "answered") continue;
    console.log((answer.text ?? "").slice(0, 300));
    // cited: true = used in the answer, false = only found while searching, null = cannot tell
    for (const source of answer.citations ?? []) console.log(`  - ${source.domain}  cited=${source.cited}  ${source.url}`);
  }
  cursor = page.page?.next_cursor ?? null;
} while (cursor);
