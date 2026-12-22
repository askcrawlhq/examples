"""Ask real AI platforms from LangChain, several at once.

    pip install langchain-openai
    ASKCRAWL_API_KEY="your key" python answers.py "best crm for small business" perplexity.api chatgpt.web

Charged per answer, at most $0.05 for each platform here. Answers that could not be collected are not charged.
"""

import hashlib
import os
import sys

from langchain_core.runnables import RunnableParallel
from langchain_openai import ChatOpenAI

API = os.environ.get("ASKCRAWL_BASE_URL", "https://api.askcrawl.com")
RUN = 1  # Running this again with the same question returns the same answers at no charge. Use 2 to ask again.


def platform(engine: str, question: str) -> ChatOpenAI:
    asked = hashlib.sha256(question.encode()).hexdigest()[:12]
    return ChatOpenAI(
        base_url=f"{API}/v1",
        api_key=os.environ["ASKCRAWL_API_KEY"],
        model=engine,
        timeout=300,  # Websites and apps are slower than a model API.
        default_headers={"Idempotency-Key": f"langchain-{asked}-{engine}-run-{RUN}", "X-Max-Price": "0.05"},
    )


if __name__ == "__main__":
    question, *engines = sys.argv[1:] or ["best crm for small business"]
    ask = RunnableParallel({engine: platform(engine, question) for engine in engines or ["perplexity.api"]})
    for engine, answer in ask.invoke(question).items():
        print(f"== {engine}\n{answer.content}\n")  # The sources are listed at the end of the answer.
