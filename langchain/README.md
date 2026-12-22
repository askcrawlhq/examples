# LangChain: ask several AI platforms at once

[`answers.py`](answers.py) sends one question to several platforms in parallel with LangChain's own `ChatOpenAI`.

```bash
pip install langchain-openai
export ASKCRAWL_API_KEY="your key"
python answers.py "best crm for small business" perplexity.api chatgpt.web
```

`model` is an [engine ID](https://www.askcrawl.com/engines/). The sources are listed at the end of each answer. Running it again with the same question returns the same answers at no charge; change `RUN` to ask again. For sources, searches and product cards as separate fields, use the [Python client](https://github.com/askcrawlhq/askcrawl-python).

Tested with langchain-openai 1.8.11 and langchain-core 1.9.6.

## 中文

用 LangChain 自带的 `ChatOpenAI` 把一个问题同时发给几个平台。`model` 填[平台编号](https://www.askcrawl.com/zh/engines/)，来源列在每条回答的末尾。同一个问题重跑，拿回同样的回答，不再收费；想重新问，改 `RUN`。需要把来源、检索词、商品卡分字段拿，用 [Python 客户端](https://github.com/askcrawlhq/askcrawl-python)。

在 langchain-openai 1.8.11、langchain-core 1.9.6 上跑通。
