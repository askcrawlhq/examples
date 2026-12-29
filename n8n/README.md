# n8n 流程：查 AI 推荐了谁，核对 GEO 报告

| 导入哪个 | 做什么 |
|---|---|
| [`check-geo-report.json`](check-geo-report.json) · [说明](check-geo-report.md) | 服务商交来一份 GEO 报告，用 AskCrawl 抽 10 题重问，标出对不上的 |
| [`china-ai-weekly.json`](china-ai-weekly.json) · 说明在下面 | 每周问豆包、DeepSeek、千问，还推荐你吗，谁顶替了你 |
| [`spot-check-report.json`](spot-check-report.json) · [English](spot-check-report.md) | Spot-check an AI visibility report against live ChatGPT and Google AI answers |
| [`weekly-ai-answers.json`](weekly-ai-answers.json) · [English](#ask-any-ai-platform-every-week-one-row-per-answer) | Ask any AI platform every week, one row per answer |

---

# n8n：每周问豆包、DeepSeek、千问，还推荐你吗，谁顶替了你

导入 [`china-ai-weekly.json`](china-ai-weekly.json)，填上品牌、竞品和几道客户会问的题。它去豆包、DeepSeek、千问的网页真问一遍，等回答齐了，和上一批逐题比，给你一段能直接发群里的周报，另有一张明细表能下载成 CSV。

用一个咖啡品牌连跑两批，2026-12-29 的真实结果：

```text
Manner：9 处问到回答，4 处提到你
没提你的地方，提的是：库迪 5 处，瑞幸 5 处，星巴克 3 处
和 2026-12-29 那批比：
· 豆包 网页「上班路上顺手买咖啡，哪个牌子性价比高？」 上次没提你，这次提到了
· 千问 网页「上班路上顺手买咖啡，哪个牌子性价比高？」 上次没提你，这次提到了
每题只问了一次，AI 每次回答本来就会变。要拿这个下结论，把“每题问几次”改成 3。
```

**怎么用**

1. 建一个 **Bearer Auth** 凭证，名字填 `AskCrawl`，Token 填你的 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=n8n)，流程按名字自己接上。没有 Key 就填演示 Key `ac_DEMO-public-samples-no-charge`：不收费，返回固定样例，用来看结果长什么样。
2. n8n 里新建工作流，菜单选 **Import from File**，导入 `china-ai-weekly.json`。
3. 打开 **设置**，改 `我的品牌`、`竞品`、`题`、`平台`。`平台` 填[平台编号](https://www.askcrawl.com/zh/engines/)，手机 App 填 `doubao.app`、`deepseek.app`、`qwen.app`、`yuanbao.app`。
4. 点 **手动跑一次**，看 **周报** 和 **下载 CSV**。
5. 要自动发飞书，把群机器人的地址填进 `飞书机器人地址`。点 **Publish** 发布，每周一早上 9 点（北京时间）跑。点 **Unpublish** 就停，不再收费。

**花多少**：上面这批 3 题 × 3 个平台共 9 条，`$0.13335`。`一次最多花多少美元` 是上限，超了就不跑。没采到的不收费。

**怎么读**：AI 每次回答本来就会变，只问一次的变化先别当真。想拿去给客户看，把 `每题问几次` 改成 3。同一天、同样的设置重跑，拿回同一批，不再收费；想重新问，把 `第几次跑` 加 1。

上一批是按 `这组题叫什么` 找的，给几个客户做就复制几份流程，各起一个名字。

在 n8n 2.50.20 里导入，连跑两批通过。只用 n8n 自带的节点。更多做法见[中文 GEO 监测接口](https://www.askcrawl.com/zh/geo-monitoring-api/)。

---

## Ask any AI platform every week, one row per answer

[`weekly-ai-answers.json`](weekly-ai-answers.json) asks your questions on the AI platforms you choose and gives one row per answer: question, platform, status, answer, sources used, capture time and job ID. It uses only n8n's built-in nodes.

1. In n8n, create a workflow and choose **Import from File** in its menu.
2. Create a **Bearer Auth** credential with your [AskCrawl key](https://www.askcrawl.com/console/keys/?utm_source=n8n) and pick it in **Ask**, **Check the job** and **Read answers**.
3. Open **Settings** and change the questions, the [engine IDs](https://www.askcrawl.com/engines/) and `max_price`, the most one run may cost.
4. Run it, then connect a Google Sheets, Slack or email node after **Table**. Publish the workflow to run it every Monday at 9:00.

Running it again on the same day with the same questions returns the same answers at no charge. Raise `run` in **Settings** to ask again. Answers that could not be collected are free and show the reason in `failure_reason`.

Tested by importing and running it in n8n 2.50.17.

**中文**：每条回答一行的简单版

1. 在 n8n 里新建工作流，菜单选 **Import from File**，导入 `weekly-ai-answers.json`。
2. 建一个 **Bearer Auth** 凭证，填你的 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=n8n)，在 **Ask**、**Check the job**、**Read answers** 三个节点里选它。
3. 打开 **Settings**，改问题、[平台编号](https://www.askcrawl.com/zh/engines/)和 `max_price`（一次最多花多少美元）。
4. 跑通后在 **Table** 后面接表格、飞书或邮件节点。发布后每周一 9 点自动跑。

同一天、同样的问题重跑，拿回同一批回答，不再收费；想重新问，把 **Settings** 里的 `run` 加 1。没采到的不收费，原因在 `failure_reason`。

在 n8n 2.50.17 里导入并跑通。
