# 一批题 → 豆包和 DeepSeek → 一份品牌周报

把 [`weekly-brand-report.yml`](weekly-brand-report.yml) 导入 Dify，填上品牌和客户会问的题。它用 AskCrawl 去问豆包和 DeepSeek 的手机 App，写成一份中文周报：每道题推荐了谁、有没有你、参考了哪些网站、哪几条没采到。周报没有表格，复制就能发微信、飞书或企业微信。

![在 Dify 里跑出来的品牌周报](weekly-brand-report.png)

上图是 2026-12-29 真跑的一份：3 道题问两个 App，6 条全采到，花了 `$0.1236`。用同样的内容再跑，几秒就拿回同一份，没有再收费。

## 装什么

不用装插件，也不用配大模型，只用 Dify 自带的节点。

1. 在 Dify 打开 **工作室 → 导入 DSL 文件**，选 `weekly-brand-report.yml`。
2. 点右上角 **测试运行**。导进来时填的是公开的演示 Key，不收费，返回固定样例，先看周报长什么样。

## 改哪几处

1. 打开工作流的 **环境变量**，把 `ASKCRAWL_API_KEY` 换成你的 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=dify)。
2. 运行时填这几格：

| 填什么 | 怎么填 |
|---|---|
| 我的品牌、别的叫法 | 你的牌子，和客户会用的其他叫法 |
| 客户会问的题 | 一行一道，写客户的原话 |
| 每题问几次 | 先用 `1` 跑通，要拿来下结论填 `3` |
| 一次最多花多少美元 | 报价超过这个数，就不提交、不收费 |

一次最多 20 条回答，也就是 10 道题问两个 App 各一次。题多就分几次跑。

要问别的平台，改 **备好这批题** 里的 `ENGINES` 和 **写周报** 里的 `NAMES`，编号见[平台目录](https://www.askcrawl.com/zh/engines/)。

## 一次大约多少钱

自带的 3 道题 × 2 个 App 是 6 条回答，最多 `$0.1236`。报价、查进度、读推荐名单都不收费，没采到的也不收。

同一周、同样的内容再跑，拿回同一批回答，不会再收一次钱。想重新问，把“这周第几次跑”加 1。

## 怎么停

它只在你点运行时跑，不会自己跑，也不会自己收费。跑到一半想停，点 **停止运行**；已经提交的那批照常采完、照常收费，再跑一次能把结果拿回来。

## 怎么看结果

- “推荐了你”和“提到了，没推荐”分开算。
- 没采到的单独列在最后，不算“没推荐”。
- 手机 App 忙的时候一批要十几分钟，流程会等。等到最后还有没返回的，周报会写明，过几分钟用同样的内容再跑一次就能接上，不重复收费。

在 Dify 1.21.1（DSL 0.7.0）里导入并跑通。想每周自动和上次比、看谁顶替了你，用 [n8n 那一套](../n8n/)。

---

# A batch of questions → Doubao and DeepSeek → one weekly brand report in Dify

Import [`weekly-brand-report.yml`](weekly-brand-report.yml) into Dify and enter your brand and the questions customers ask. It uses AskCrawl to ask them in the Doubao and DeepSeek mobile apps, then writes a report in Chinese: who each answer recommends, whether you are one of them, which sites the answers used, and which answers could not be collected. It is plain text, ready to paste into a chat.

**Set up**: no plugin and no model needed. In Dify, open **Studio → Import DSL file**, choose the file and run it. It comes with the public demo key, which returns fixed samples and charges nothing. For your own questions, open **Environment Variables** and replace `ASKCRAWL_API_KEY` with your [AskCrawl key](https://www.askcrawl.com/console/keys/?utm_source=dify).

**Cost**: the 3 questions on 2 apps included make 6 answers, at most `$0.1236`. The workflow gets a free quote first and stops if it is over your cap. Running the same input again in the same week returns the same answers at no charge. Answers that could not be collected are free and listed separately. One run takes up to 20 answers.

**Stop**: it runs only when you run it.

Tested by importing and running it in Dify 1.21.1 (DSL 0.7.0).
