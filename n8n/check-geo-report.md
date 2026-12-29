# 服务商交来一份 GEO 报告，抽 10 题重问，标出对不上的

把 [`check-geo-report.json`](check-geo-report.json) 导入 n8n，上传服务商给的明细表。它随机抽 10 行，用 AskCrawl 去豆包、DeepSeek 的手机 App 真问一遍，逐条标“对得上 / 对不上 / 这次没采到”，附回答原文和采集时间，同时给你一份 Excel。

![抽 10 行重问的真实结果](check-geo-report.png)

上图是 2026-12-29 用自带的样例报告真跑的：10 条全采到，7 条对得上，3 条对不上，花了 `$0.2060`。样例报告里“推荐了谁”是编的，不是哪家服务商的报告；右边的回答是真采的，由 AI 生成，原样保存，没有核实其中的说法。

## 装什么

在 n8n 2.50.20 里跑通，版本旧的先升级。只用自带节点，不用装插件。

1. 建一个 **Bearer Auth** 凭证，名字填 `AskCrawl`，Token 填你的 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=n8n)。没有 Key 就填演示 Key：`ac_DEMO-public-samples-no-charge`。
2. 新建工作流，菜单选 **Import from File**，导入 `check-geo-report.json`。问要不要连 AI 工具，点 **Skip**。流程按名字自己接上凭证。
3. 点画布底部 **Execute** 旁边的箭头，选 **用样例试一次**。跑完看 **核对结果** 节点。

演示 Key 不收费，只有固定样例：10 行里 1 行对得上、1 行对不上，其余显示没采到，用来看结果长什么样。

## 改哪几处

流程不用改，换成你的报告就行：

1. 把报告整理成一张 Excel 或 CSV，最上面一行是表头，要有 `题`、`平台`、`推荐了谁` 三列。照着 [`geo-report-sample.csv`](geo-report-sample.csv) 填。
2. 还是那个箭头，选 **交报告**，会弹出网页。上传，点 **抽题重问**。等几分钟，同一个网页就出结果，Excel 自动下载。App 忙的时候要十几分钟，别关网页。

| 列 | 怎么写 |
|---|---|
| `平台` | 豆包、DeepSeek、元宝、千问、Kimi、文心，默认问手机 App。要问网页版就写“豆包网页”，也可以写[平台编号](https://www.askcrawl.com/zh/engines/) |
| `推荐了谁` | 几个品牌用顿号隔开。一个品牌有几个名字就写在括号里：`亚瑟士（ASICS）`、`小米（米家）` |

网页上还能改抽几题、每题问几次、一次最多花多少美元。想把网页发给同事用，点 **Publish** 发布，用 **交报告** 里的 Production URL。

## 一次大约多少钱

抽 10 题、每题问一次，豆包 App 和 DeepSeek App 各一半，最多 `$0.2060`。先报价，超过你填的上限就不提交，也不收费。没采到的不收费。

同一份报告再交一次，抽到的还是那几题，拿回同一批回答，不再收钱。只改品牌写法也一样。想另抽一批，把“第几次抽”加 1。

## 怎么停

它只在你交报告时跑，不会自己跑。发布过的，点 **Unpublish**，网页就打不开了。

## 对不上怎么办

1. 先看“这次推荐了”里有没有同一个品牌的另一个名字。有就把名字补进括号，再交一次。
2. AI 每次回答会变，一次对不上不等于报告造假。把“每题问几次”填 `3` 再问。
3. 还是对不上，找服务商要这几题当时的回答原文、截图和采集时间，和 Excel 里的放一起看。

---

# Check a GEO agency's report: re-ask 10 random questions and flag what does not match

Import [`check-geo-report.json`](check-geo-report.json) into n8n and upload the agency's table. It draws 10 random rows, uses AskCrawl to ask those questions again in the Doubao and DeepSeek mobile apps, and marks each row as matching, not matching or not collected this time, with the answer text and capture time. An Excel file downloads with the full answers. The form and results are in Chinese.

**Set up** (tested in n8n 2.50.20, built-in nodes only)

1. Create a **Bearer Auth** credential named `AskCrawl` with your [AskCrawl key](https://www.askcrawl.com/console/keys/?utm_source=n8n). To try it without an account, use the demo key `ac_DEMO-public-samples-no-charge`, which returns fixed samples and charges nothing.
2. Create a workflow, choose **Import from File** and pick the JSON. It finds the credential by name.
3. Open the arrow next to **Execute** and choose **用样例试一次** (Try the sample) to run the built-in sample report, whose claims are made up.
4. Choose **交报告** (Submit a report) from the same menu and upload an Excel or CSV file with three columns: question, platform and who was recommended. Copy the layout of [`geo-report-sample.csv`](geo-report-sample.csv). Put a brand's other names in brackets, as in `亚瑟士（ASICS）`.

**Cost**: 10 questions asked once, half in each app, cost at most `$0.2060`. The workflow gets a free quote first and stops if it is over your cap. Submitting the same report again returns the same answers at no charge, and answers that could not be collected are free.

**Stop**: it runs only when you submit a report. Click **Unpublish** to take the form offline.

AI answers change from run to run, so one mismatch does not prove a report is false. Ask the mismatched questions three times before you raise them with the agency.
