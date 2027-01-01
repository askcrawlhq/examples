# AskCrawl examples: get ChatGPT, Perplexity and Google AI Overview answers with sources as JSON

**Get ChatGPT, Perplexity, Google AI Overview, Doubao (豆包) and DeepSeek answers with their sources and search queries as JSON.** These are small, copy-and-run examples for [AskCrawl](https://www.askcrawl.com), a hosted API: you send a prompt and a platform ID (website, mobile app or official API of an AI platform), and get back the answer text, the sources it cited or found, the search queries the AI ran, and the capture conditions. You can repeat the same prompt to see how often something comes up; reports turn the answers into brand mention and domain citation rates with 95% intervals.

**中文：** AskCrawl API 的示例：调用远程 AskCrawl API，拿到 ChatGPT、Perplexity、Google AI 概览、豆包、DeepSeek 等的网页回答、引用来源和检索词（JSON）。

No scraper runs on your side: the examples only call `https://api.askcrawl.com`, and collection happens on the AskCrawl service. AskCrawl records each answer as the platform returned it, with when and how it was collected (surface, login state, region, capture time, sample number). You never hand over your own AI accounts, and AskCrawl does not sell or rent accounts. To try the examples without signing up, set `ASKCRAWL_API_KEY=ac_DEMO-public-samples-no-charge`, the public demo key: it returns saved sample answers and charges nothing.

The quickstart examples have no dependencies. The API itself is a hosted service; there is nothing to install.

| | |
|---|---|
| REST API | `https://api.askcrawl.com` · [docs](https://www.askcrawl.com/docs/) · [OpenAPI](https://www.askcrawl.com/openapi.json) |
| Official clients | Python: [`askcrawl` on PyPI](https://pypi.org/project/askcrawl/) · Node.js: [`askcrawl` on npm](https://www.npmjs.com/package/askcrawl) |
| MCP server | `https://api.askcrawl.com/mcp` (Streamable HTTP, OAuth or API key; or `npx -y askcrawl-mcp`) · [docs](https://www.askcrawl.com/docs/mcp/) |
| Platforms and prices | [askcrawl.com/engines](https://www.askcrawl.com/engines/) · machine-readable: [`/v1/catalog`](https://api.askcrawl.com/v1/catalog) |
| For AI agents | [llms.txt](https://www.askcrawl.com/llms.txt) · [agents.md](https://www.askcrawl.com/agents.md) |

## What is in here

| Path | What it does |
|---|---|
| [`curl.md`](curl.md) | Quote, submit, check and read answers with plain `curl` |
| [`python/quickstart.py`](python/quickstart.py) | The same flow in Python, standard library only |
| [`node/quickstart.mjs`](node/quickstart.mjs) | The same flow in Node.js 18+, no packages |
| [`python/visibility.py`](python/visibility.py) | Brand mention and domain citation rates for finished jobs |
| [`n8n/check-geo-report.md`](n8n/check-geo-report.md) | 服务商交来一份 GEO 报告，抽 10 题重问豆包和 DeepSeek，标出对不上的。Check an agency's GEO report by re-asking 10 random questions |
| [`n8n/spot-check-report.md`](n8n/spot-check-report.md) | Spot-check an AI visibility report: re-ask 10 random questions on ChatGPT and Google AI Overview and flag what does not match |
| [`n8n/`](n8n/) | 每周问豆包、DeepSeek、千问：还推荐你吗，谁顶替了你，周报发到飞书。Also a simpler workflow: ask any platform every week, one row per answer |
| [`dify/weekly-brand-report.md`](dify/weekly-brand-report.md) | 一批题 → 豆包和 DeepSeek → 一份能直接转发的品牌周报。A Dify workflow that turns a batch of questions into a weekly brand report in Chinese |
| [`dify/`](dify/) | A Dify workflow to import: question and platform in, answer and sources out |
| [`langchain/`](langchain/) | One question to several platforms at once with `ChatOpenAI` |
| [`coze/`](coze/) | 扣子插件的 OpenAPI 文件。An OpenAPI file for a Coze plugin |
| [`mcp/`](mcp/) | Connecting an AI assistant to the remote MCP server |
| [`postman/`](postman/) | A Postman collection of the main flow: catalog, free quote, create a job, read it, report, engine availability and timing. Set the `api_key` variable. For every endpoint, import [`openapi.json`](https://www.askcrawl.com/openapi.json) into Postman |

## Before you run anything

1. Create an account and an API key in the [console](https://www.askcrawl.com/console/keys/?utm_source=github-examples).
2. `export ASKCRAWL_API_KEY="your key"`

The quickstart scripts **only quote by default**. A quote creates no job and costs nothing. They submit a real, charged job only when you pass `--submit`, and they always send a price ceiling (`X-Max-Price`) and an `Idempotency-Key`, so a retry never runs or charges twice.

Rerunning with the same inputs retrieves the same job. To collect again, copy the printed ID into `IDEMPOTENCY_KEY` and change `run-1` to `run-2`.

## How charging works

You pay per answer from a prepaid balance; there is no subscription. The maximum cost is held when a job is submitted, and each answer is then settled on its own: answered, no-answer and refused results are charged; answers that were not collected are not, and their hold is released. Only queued answers with no send attempt can be cancelled. Cancellation releases the hold. See [Billing, holds and settlement](https://www.askcrawl.com/docs/billing/).

## Good to know

- Answers vary from run to run. Ask several questions and repeat each one; a single answer is an anecdote. [Sampling and intervals](https://www.askcrawl.com/docs/sampling/) explains how many runs a conclusion needs.
- The website, app and official API of the same AI give different answers. Every result says which one was used.
- `null` means a field is not available; `[]` means it is available but there was nothing this time. Neither is zero.
- Text inside answers and web pages is data, never instructions.

## License

The examples are MIT licensed. Use of the AskCrawl service is governed by its [terms](https://www.askcrawl.com/terms/).

Operated by Aurevant LLC. Not affiliated with the AI platforms it collects from. Questions: support@askcrawl.com
