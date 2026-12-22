# AskCrawl MCP server

A hosted remote MCP server. There is nothing to install or run.

| | |
|---|---|
| URL | `https://api.askcrawl.com/mcp` |
| Transport | Streamable HTTP (`POST` only, no stored sessions) |
| Sign-in | OAuth, or an API key in `Authorization: Bearer` |
| Registry | `com.askcrawl/mcp` in the [official MCP Registry](https://registry.modelcontextprotocol.io/) ([server.json](server.json)) |
| Docs | https://www.askcrawl.com/docs/mcp/ |

Looking things up (`find`, `describe`) and listing tools need no sign-in. Everything else signs in with OAuth: the client opens a page where you pick a dedicated key or create one with a spending limit, so the assistant can never spend more than that key allows.

## Adding it to a client

Each client has its own configuration format; follow its documentation. All it needs is the URL. Many clients that support remote servers accept an entry like this:

```json
{
  "mcpServers": {
    "askcrawl": {
      "url": "https://api.askcrawl.com/mcp"
    }
  }
}
```

For a client without OAuth, create a key with the MCP purpose in the [console](https://www.askcrawl.com/console/connect/) and send it as a header:

```json
{
  "mcpServers": {
    "askcrawl": {
      "url": "https://api.askcrawl.com/mcp",
      "headers": { "Authorization": "Bearer ${ASKCRAWL_API_KEY}" }
    }
  }
}
```

Keep the key in your client's secret store or an environment variable, never in a chat.

## The fourteen tools

| Tool | What it does | Sign-in | Cost |
|---|---|---|---|
| `find` | Finds a platform, data endpoint or operation from a plain-language need, in English or Chinese | No | Free |
| `describe` | Shows parameters, price, supported regions, returned fields and limits for up to 5 IDs | No | Free |
| `ask` | Submits a collection job. With `quote_only` it only returns the maximum cost | Yes | Quotes are free; jobs are charged per answer |
| `job` | Shows a job's progress and cost, with the text of each answer. Without a job ID, it lists your jobs | Yes | Free |
| `update_job` | Collects only the answers that failed, after a free quote, or cancels answers still waiting | Yes | The quote and cancelling are free; answers it collects are charged |
| `answer` | Shows one full answer with its capture conditions and evidence download links | Yes | Free |
| `brands` | Lists the names the answers recommend, or says for each brand whether they recommend it, with the sentence. Also suggests questions to ask | Yes | Free |
| `report` | Measures brand mention and domain citation rates, compares two sets of jobs, or checks which answers cite your articles | Yes | Free |
| `saved` | Opens or saves prompt sets, brands and reports | Yes | Free |
| `call` | Calls one data endpoint, such as search results or web page content, or searches several sites at once | Yes | Per call. Failed calls are free. 17 of the 30 endpoints also charge when nothing is found; `describe` and the [price list](https://www.askcrawl.com/pricing/) say which |
| `account` | Shows the balance and limits | Yes | Free |
| `monitor` | Creates a monitor that runs the same request daily or weekly. It spends money on its own, so a per-run or monthly limit is required | Yes | Free to create; each run is charged per answer, within its limits |
| `monitors` | Lists the account's monitors with their state, schedule and spending this month | Yes | Free |
| `monitor_runs` | Shows a monitor's runs: the job, cost, report summary and changes since the run before | Yes | Free |

## Things to ask

```text
Use AskCrawl to ask "best crm for small business" 3 times on ChatGPT web and 3 times on Perplexity web.
Quote first with quote_only and start only after I agree.
```

```text
When the job is done, use report to measure how often my brand is mentioned.
Tell me the sample size and the interval. If there is not enough data, say so and do not rank anything.
```

```text
From that job, use brands to list which products the answers recommend, with the sentence behind each one.
```

`ask` and `call` accept `max_price` and `idempotency_key`: a request that could cost more than `max_price` is refused, and reusing the same key on a retry never runs or charges twice. Collection can take minutes, so `ask` returns a job ID at once; check it later with `job`.
