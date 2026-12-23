# n8n: ask AI platforms every week

[`weekly-ai-answers.json`](weekly-ai-answers.json) asks your questions on the AI platforms you choose and gives one row per answer: question, platform, status, answer, sources used, capture time and job ID. It uses only n8n's built-in nodes.

1. In n8n, create a workflow and choose **Import from File** in its menu.
2. Create a **Bearer Auth** credential with your [AskCrawl key](https://www.askcrawl.com/console/keys/?utm_source=n8n) and pick it in **Ask**, **Check the job** and **Read answers**.
3. Open **Settings** and change the questions, the [engine IDs](https://www.askcrawl.com/engines/) and `max_price`, the most one run may cost.
4. Run it, then connect a Google Sheets, Slack or email node after **Table**. Publish the workflow to run it every Monday at 9:00.

Running it again on the same day with the same questions returns the same answers at no charge. Raise `run` in **Settings** to ask again. Answers that could not be collected are free and show the reason in `failure_reason`.

Tested by importing and running it in n8n 2.50.17.

## 中文

1. 在 n8n 里新建工作流，菜单选 **Import from File**，导入 `weekly-ai-answers.json`。
2. 建一个 **Bearer Auth** 凭证，填你的 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=n8n)，在 **Ask**、**Check the job**、**Read answers** 三个节点里选它。
3. 打开 **Settings**，改问题、[平台编号](https://www.askcrawl.com/zh/engines/)和 `max_price`（一次最多花多少美元）。
4. 跑通后在 **Table** 后面接表格、飞书或邮件节点。发布后每周一 9 点自动跑。

同一天、同样的问题重跑，拿回同一批回答，不再收费；想重新问，把 **Settings** 里的 `run` 加 1。没采到的不收费，原因在 `failure_reason`。

在 n8n 2.50.17 里导入并跑通。
