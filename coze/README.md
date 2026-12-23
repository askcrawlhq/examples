# 扣子（Coze，现在叫 TRAE 轻量版）：把 AskCrawl 做成插件

[`askcrawl-plugin.yaml`](askcrawl-plugin.yaml) 是一份 OpenAPI 3.0.1 文件，导入后有三个工具：

| 工具 | 做什么 | 收费 |
|---|---|---|
| `quoteAnswers` | 先看最多花多少钱 | 免费 |
| `askAI` | 向一个 AI 平台问一个问题，立刻返回编号 | 按条，没采到不收费 |
| `getAnswer` | 用编号取回答和来源 | 免费 |

1. 新建插件，选 **导入**，上传 `askcrawl-plugin.yaml`。
2. 授权方式选 **Service → Service token / API key**，位置选 **Header**，参数名填 `Authorization`，值填 `Bearer ` 加你的 [AskCrawl Key](https://www.askcrawl.com/zh/console/keys/?utm_source=coze)。
3. 逐个调试通过后启用、发布，再加到智能体或工作流里。

`askAI` 要填一个自己定的编号（`Idempotency-Key`）：同一个编号再发，拿回同一条回答，不再收费。`status` 是 `queued` 或 `in_progress` 时，过一会儿再用 `getAnswer` 取，不要重新提问。

检查到哪一步：用扣子开源版 [coze-studio](https://github.com/coze-dev/coze-studio) 的导入、校验和调用代码跑过这三个工具。扣子网页上的按钮名称可能不同。

## English

An OpenAPI 3.0.1 file for a Coze plugin with three tools: `quoteAnswers` (free), `askAI` (charged per answer, returns an ID at once) and `getAnswer` (free). Import it when you create a plugin, choose service token authorization in the `Authorization` header with the value `Bearer ` plus your [key](https://www.askcrawl.com/console/keys/?utm_source=coze), test each tool, then publish.

How far this was checked: the import, validation and calling code of the open-source [coze-studio](https://github.com/coze-dev/coze-studio) ran all three tools. Labels in the hosted console may differ.
