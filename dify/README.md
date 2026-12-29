# Dify 流程：问豆包、DeepSeek，写品牌周报

| 导入哪个 | 做什么 |
|---|---|
| [`weekly-brand-report.yml`](weekly-brand-report.yml) · [说明](weekly-brand-report.md) | 用 AskCrawl 把一批题拿去问豆包和 DeepSeek 的手机 App，写成一份能直接转发的品牌周报 |
| [`askcrawl-answer.yml`](askcrawl-answer.yml) · 说明在下面 | 一道题问一个平台，拿回答和来源。One question, one platform |

---

# Dify: ask one AI platform one question

[`askcrawl-answer.yml`](askcrawl-answer.yml) is a Dify workflow. Give it a question and an [engine ID](https://www.askcrawl.com/engines/); it returns the answer, its sources, what the AI searched for and what it cost.

1. In Dify, open **Studio → Import DSL file** and choose `askcrawl-answer.yml`.
2. Open the workflow's **Environment Variables** and paste your [AskCrawl key](https://www.askcrawl.com/console/keys/?utm_source=dify) into `ASKCRAWL_API_KEY`.
3. Run it. Publish it as a tool to call it from your other Dify apps.

Each run asks once and is charged once: retries inside a run return the same answer. `error` says what to fix when a request fails. Websites and mobile apps can take a few minutes; start with a fast engine such as `perplexity.api`.

Tested by importing and running it in Dify 1.21.0 (DSL 0.7.0).

## 中文

1. 在 Dify 打开 **工作室 → 导入 DSL 文件**，选 `askcrawl-answer.yml`。
2. 打开工作流的 **环境变量**，把 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=dify) 填进 `ASKCRAWL_API_KEY`。
3. 填问题和[平台编号](https://www.askcrawl.com/zh/engines/)（例如 `deepseek.api`、`doubao.web`），运行。发布成工具后，别的 Dify 应用也能调用。

跑一次问一次、收一次钱，运行中自动重试拿回的是同一条回答。出错时看 `error`。网页和手机 App 要等几分钟，先用 `deepseek.api` 这类几秒到几十秒的试。

在 Dify 1.21.0（DSL 0.7.0）里导入并跑通。
