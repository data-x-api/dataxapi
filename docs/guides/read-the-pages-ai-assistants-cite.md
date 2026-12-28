# How to find the pages AI cites and read them in full

One DataXAPI call to ChatGPT returns the URLs it really cites; another turns each page into Markdown to take apart. 3 endpoints do it: ChatGPT answers with citations → URL to Markdown → WeChat Official Account article detail. The worked example below is 55 calls and costs $0.1616 in all; a failed call is not charged.

You end up with a list: which pages an AI used to answer a question, the full text of each, what they have in common, and which kind you do not have.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Give a URL and get the page back as Markdown with its title and description, ready for an AI to read | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: ChatGPT answers with citations

Ask a question a customer would. `text` is the answer and `sources` its sources: keep those whose `usage` is `cited`, the ones that went into the answer. ([ChatGPT answers with citations](../apis/chatgpt/answers/get.md), $0.00216 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "chatgpt.answers.get", "params": {"prompt": "Which running shoes are best for flat feet?"}}],
                  options={"max_price": "0.00216"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### Step 2: URL to Markdown

Read each source as Markdown. Look at the first paragraph: does it give the answer, a price, a figure at once? ([URL to Markdown](../apis/web/pages/get.md), $0.001 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.get(url="https://example.org/")
print(result["data"]["item"])
```

### Step 3: WeChat Official Account article detail

Where a source is a WeChat article, read its text and author with this one. It happens often with Yuanbao. ([WeChat Official Account article detail](../apis/wechat_mp/articles/get.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.articles.get(url="https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc")
print(result["data"]["item"])
```

## What the example costs

10 questions, about 4 cited pages each, and 5 WeChat articles

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [ChatGPT answers with citations](../apis/chatgpt/answers/get.md) | 10 | $0.00216 | $0.0216 |
| [URL to Markdown](../apis/web/pages/get.md) | 40 | $0.001 | $0.04 |
| [WeChat Official Account article detail](../apis/wechat_mp/articles/get.md) | 5 | $0.02 | $0.10 |
| Total | 55 |  | $0.1616 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- On December 22 we read the source of 28 pages that AI assistants had listed when asked about data APIs: 24 hold a date, 17 a table, 17 an FAQ mark-up, and only 8 give a price in the title or description. That is what they look like; it does not prove those traits won the citation.
- The pages cited change from one answer to the next. Put your one or two most important questions to ChatGPT 4 times and pool the sources.
- Use the text to learn how it is written, not to copy it.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# URL to Markdown, $0.001 a call
npx dataxapi call web.pages.get 'url=https://example.org/'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `chatgpt.answers.get` returned, recorded on 2026-12-22. The figures and dates are real; names and text are masked:

| Field | Value |
| --- | --- |
| Answer | The best running shoes for flat feet are generally stability running shoes with a wide, supportive base, comfortable cushioning, and enough room… |
| Citations | runnersworld.com · runrepeat.com · fleetfeet.com |
| Status | answered |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to ask ChatGPT on the web “what is a good project tool for a small team?”, read each page it really cites, sum up what their first paragraphs have in common, then compare my page example.com/product and tell me what is missing. Spend no more than $0.05.

## Read next

- [URL to Markdown API: web pages as text an AI can read](../answers/url-to-markdown-api.md)
- [How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?](../answers/skill-feishu-cli-write-base.md)
- [Website screenshot API: a full page from a URL](../answers/website-screenshot-api.md)
- [How to check whether AI recommends your brand, with an API](../answers/check-if-ai-recommends-your-brand.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](../answers/monitor-wechat-accounts-feishu.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/read-the-pages-ai-assistants-cite/
