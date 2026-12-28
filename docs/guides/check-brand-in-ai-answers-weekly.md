# How to check weekly if AI assistants mention your brand

Each week, put the same 30 questions to Doubao, Yuanbao and ChatGPT with DataXAPI, and count how often they name you and cite your site. 3 endpoints do it: ChatGPT answers with citations → Doubao app answers → Yuanbao app answers. The worked example below is 90 calls and costs $1.44 in all; a failed call is not charged.

You end up with a weekly sheet: how often each assistant named you, whether it recommended you, whether it cited your site outright, and how that compares with last week.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: ChatGPT answers with citations

Put 30 customer questions that do not name you to ChatGPT, once each. Look for your brand in `text`. In `sources` find your domain, then read its `usage`: `cited` went into the answer, `found` was only seen, `unknown` cannot be told apart. Keep the three separate. ([ChatGPT answers with citations](../apis/chatgpt/answers/get.md), $0.00216 / a call)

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

### Step 2: Doubao app answers

Put the same to the Doubao app. `search_queries` holds the searches it made itself: write them down and see how many your content covers. ([Doubao app answers](../apis/doubao/app/answers/get.md), $0.02292 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "doubao.app.answers.get", "params": {"prompt": "扁平足适合穿什么跑步鞋？"}}],
                  options={"max_price": "0.02292"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### Step 3: Yuanbao app answers

Then the Yuanbao app. It cites WeChat articles: see whether your account is there, or whose keeps coming up. ([Yuanbao app answers](../apis/yuanbao/app/answers/get.md), $0.02292 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "yuanbao.app.answers.get", "params": {"prompt": "500元以内的降噪耳机哪款值得买？"}}],
                  options={"max_price": "0.02292"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

## What the example costs

30 questions, once on each of three assistants: a week's run

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [ChatGPT answers with citations](../apis/chatgpt/answers/get.md) | 30 | $0.00216 | $0.0648 |
| [Doubao app answers](../apis/doubao/app/answers/get.md) | 30 | $0.02292 | $0.6876 |
| [Yuanbao app answers](../apis/yuanbao/app/answers/get.md) | 30 | $0.02292 | $0.6876 |
| Total | 90 |  | $1.44 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- For a local report, we tested a different mix on December 26, 2026. We loaded 30 CRM questions into the [weekly script](https://github.com/data-x-api/ai-answers-api/blob/main/examples/weekly.md), ran `python3 weekly.py --brand HubSpot --max-spend 0.53 --english --yes` and typed `yes` after checking the quote. Doubao web (signed out), the DeepSeek API with web search and ChatGPT web cost $0.5202 for 90 answers. Repeat next week to compare mentions and cited URLs for matching questions on each endpoint. [See a synthetic CSV](https://github.com/data-x-api/ai-answers-api/blob/main/examples/sample.csv).
- The script matches brand names in answer text. Read the wording to judge recommendations. Missing answers and refusals stay blank. Only explicitly cited URLs count. Add `--retry-failed` to quote and retry only failed items.
- Why 30 questions once, not 10 questions 3 times: the cost is the same, and in our test the first has a margin of about ±14 points and the second ±23. With the same set each week, take a change seriously from about 10 points up. For a finer reading, go to 100 questions.
- Keep the questions the same. Change them and two weeks cannot be compared.
- Keep named, recommended and cited in three columns. Being named for a drawback is still being named, and not good news.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Doubao app answers, $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# Yuanbao app answers, $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call yuanbao.app.answers.get 'prompt=500元以内的降噪耳机哪款值得买？'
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

> Use DataXAPI to put these 30 questions to ChatGPT on the web, the Doubao app and the Yuanbao app, once each. Count how often each names “my brand”, telling a recommendation from a mention, list the answers with example.com among the sources marked `cited`, and the 5 rivals that appear most. Spend no more than $1.60.

## Read next

- [How to check whether AI recommends your brand, with an API](../answers/check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](../answers/which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](../answers/how-much-ai-answers-change.md)
- [Which AI assistants can you query by API? Full list](../answers/which-ai-assistants-have-an-answers-api.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](../answers/track-your-brand-in-chinese-ai-assistants.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/check-brand-in-ai-answers-weekly/
