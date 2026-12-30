# Qwen answers API

DataXAPI puts your question to Alibaba's Qwen and returns the full answer with the pages it cites. The website is $0.0075 an answer and also gives its searches; with a choice of 31 provinces, deep thinking or a full screenshot it is $0.02292; the phone app is $0.02292.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Qwen web answers | Question · `POST /v1/qwen/answers/get` | AI answer and sources | $0.0075/call |
| Qwen shopping answers with product cards | Question · `POST /v1/qwen/shopping/get` | Shopping answer | $0.0600/call |
| Qwen app answers | Question · `POST /v1/qwen/app/answers/get` | AI answer and sources | $0.02292/call |
| Qwen web answers with optional screenshots | Question · `POST /v1/qwen/web/answers/get` | AI answer and sources | $0.02292/call |

Also known as: 千问, 通义千问

## The 4 endpoints for Qwen, and what each returns

- [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get.md): Send a question to Alibaba's Qwen on the web and get the full answer, the pages it cites and its searches.
- [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get.md): Send a question to Alibaba's Qwen app and get the answer users see and the pages it cites. Options include full or mention-only screenshots. Collected while signed in. Account history may affect the answer.
- [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get.md): See how Qwen answers on the web in a given province, including searches and sources. Options include province, thinking mode, full or mention-only screenshots.
- [Qwen shopping answers with product cards](https://dataxapi.com/apis/qwen/shopping/get.md): Get a Qwen shopping answer with any product cards, including stores, prices and positions.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get.md) | Question · `POST /v1/qwen/answers/get` | AI answer and sources | $0.0075/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get.md) | Question · `POST /v1/qwen/app/answers/get` | AI answer and sources | $0.02292/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get.md) | Question · `POST /v1/qwen/web/answers/get` | AI answer and sources | $0.02292/call |

### Shopping (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen shopping answers with product cards](https://dataxapi.com/apis/qwen/shopping/get.md) | Question · `POST /v1/qwen/shopping/get` | Shopping answer | $0.0600/call |

## DataXAPI tested: Qwen always lists sources, and six in ten include a developer community

On 35 buyer's questions in Chinese, every one of Qwen's web answers listed sources, 7 sites at the median and 18 pages at most. 60% listed a developer community such as CSDN, Alibaba Cloud's or Zhihu, and 54% a forum or Q&A site. Qwen does not mark which sources went into the text, so all are counted. They are seldom anyone else's: 4% in common with ChatGPT on average.

| Sources in common with Qwen | On average |
| --- | --- |
| DeepSeek app | 7% |
| Perplexity | 6% |
| Yuanbao | 7% |
| Doubao | 6% |
| ChatGPT | 4% |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from Alibaba Cloud's Qwen API

Alibaba Cloud's Model Studio sells the Qwen models, with web search when `enable_search` is set: right for an app of your own, and the answer depends on the model and search strategy you pick. It does not offer the answer the Qwen app or website shows its users.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The website's answer, citations and searches | Returns the model's own answer | `qwen.answers.get`, $0.0075 an answer |
| What people in one province see, or a screenshot | None | `qwen.web.answers.get`, $0.02292 an answer, a screenshot $0.02292 more |
| The app's answer | None | `qwen.app.answers.get`, $0.02292 an answer |

Read on 2026-12-22 in the platform's own documents: [Alibaba Cloud Model Studio: web search](https://help.aliyun.com/zh/model-studio/web-search)

## Good to know before you call

- **Fields it cannot give**: 3 of the 4 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I check whether Qwen mentions my brand?

List 30 to 100 questions customers would ask, without your name in them, put each to `qwen.answers.get`, and look for your brand in `text` and your domain in `sources`. Use the same set each week: 100 questions come to $0.75.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What Qwen data can I get through the API?

4 endpoints: answers, app, web, shopping. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Qwen API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/qwen/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Qwen API priced?

Per call, no subscription. From $0.0075 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants.md)
- [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api.md)
- [Does Doubao answer differently by province? 10 tested](https://dataxapi.com/answers/does-doubao-answer-differ-by-province.md)
- [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/qwen/)
