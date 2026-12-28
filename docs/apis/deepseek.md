# DeepSeek answers API

DataXAPI returns the answer and citations people see in the DeepSeek app for $0.02652, with deep thinking and a full screenshot if you ask; the website's, from any of 31 provinces, for $0.02292; or DeepSeek's answer with web search over its official API, usually within ten seconds, for $0.00768.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| DeepSeek API answers with web search | Question · `POST /v1/deepseek/answers/get` | AI answer and sources | $0.00768/call |
| DeepSeek app answers | Question · `POST /v1/deepseek/app/answers/get` | AI answer and sources | $0.02652/call |
| DeepSeek web answers | Question · `POST /v1/deepseek/web/answers/get` | AI answer and sources | $0.02292/call |

Also known as: 深度求索

## The 3 endpoints for DeepSeek, and what each returns

- [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get.md): Have DeepSeek answer a question with web search over its official API: text and sources, usually within ten seconds, searching as from Guangzhou or Chengdu.
- [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get.md): Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer.
- [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get.md): Read DeepSeek’s web answer, cited pages and snippets, with reasoning when available. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get.md) | Question · `POST /v1/deepseek/answers/get` | AI answer and sources | $0.00768/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get.md) | Question · `POST /v1/deepseek/app/answers/get` | AI answer and sources | $0.02652/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get.md) | Question · `POST /v1/deepseek/web/answers/get` | AI answer and sources | $0.02292/call |

## DataXAPI tested: about 4 in 10 sites the app cites are missing from the API's answer

We put the same 35 Chinese questions to the DeepSeek app and to its official API. The answers were about as long (1,270 and 1,285 characters at the median), but on average about 4 in 10 sites the app cited were missing from the API's answer. Of all the sites either cited, 51% were shared, and on 2 questions none were. For what people see in the app, the API's answer will not stand in.

It also looks elsewhere than the others: 80% of the app's answers cited GitHub, PyPI or another code host, against ChatGPT's 7%. For a developer product, a good README and package page are worth doing first.

| The same 35 questions | DeepSeek app | Official API with search |
| --- | --- | --- |
| Median characters | 1,270 | 1,285 |
| Sites cited, median | 5 | 4 |
| Answers citing a code host | 28 | 29 |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from DeepSeek's own platform

DeepSeek's platform sells its models: you send a conversation and pay by use for the model's reply, to build your own product. The answer in the app goes through DeepSeek's own search and settings, and the platform does not offer it.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The answer in the app | Not offered | `deepseek.app.answers.get`, $0.02652 an answer |
| What people in one province see | Not offered | `deepseek.web.answers.get`, from any of 31 provinces, $0.02292 an answer |
| A web answer with sources in ten seconds | Add your own search and sources | `deepseek.answers.get`, $0.00768 an answer |

Read on 2026-12-22 in the platform's own documents: [DeepSeek: API documentation](https://api-docs.deepseek.com/)

## Good to know before you call

- **Fields it cannot give**: 3 of the 3 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Why does the DeepSeek app answer differently from the API?

They search and are set up differently. On 35 questions, only 51% of the cited sites were the same on average. For what people see in the app, use `deepseek.app.answers.get`, $0.02652 an answer.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What DeepSeek data can I get through the API?

3 endpoints: answers, app, web. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the DeepSeek API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/deepseek/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the DeepSeek API priced?

Per call, no subscription. From $0.00768 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](https://dataxapi.com/answers/how-much-ai-answers-change.md)
- [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants.md)
- [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api.md)
- [Does Doubao answer differently by province? 10 tested](https://dataxapi.com/answers/does-doubao-answer-differ-by-province.md)
- [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis.md)
- [AI visibility tracking cost per 1,000 answers: tools vs API](https://dataxapi.com/compare/ai-visibility-tools-vs-api.md)
- [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/deepseek/)
