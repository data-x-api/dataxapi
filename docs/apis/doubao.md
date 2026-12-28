# Doubao answers API

DataXAPI puts your question to Doubao, ByteDance's assistant, and returns the answer people see, the pages it cites and what it searched. The app and the website are $0.02292 an answer each, with deep thinking and a full screenshot if you ask, and the website from any of 31 provinces; the signed-out website is $0.0075, for trends in bulk.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Doubao web answers, signed out | Question · `POST /v1/doubao/answers/get` | AI answer and sources | $0.0075/call |
| Doubao web answers | Question · `POST /v1/doubao/web/answers/get` | AI answer and sources | $0.02292/call |
| Doubao app answers | Question · `POST /v1/doubao/app/answers/get` | AI answer and sources | $0.02292/call |

Also known as: 豆包

## The 3 endpoints for Doubao, and what each returns

- [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get.md): Get what Doubao's website answers without signing in, with the pages it cites, at about a third of the signed-in price.
- [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get.md): Send a question to Doubao on the web, signed in, and get the answer, the pages it cites and its searches. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer.
- [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get.md): Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get.md) | Question · `POST /v1/doubao/answers/get` | AI answer and sources | $0.0075/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get.md) | Question · `POST /v1/doubao/web/answers/get` | AI answer and sources | $0.02292/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get.md) | Question · `POST /v1/doubao/app/answers/get` | AI answer and sources | $0.02292/call |

## DataXAPI tested: Doubao's app and website share 23% of their citations

We put the same questions to Doubao's app and its website. On the 8 where both cited pages, on average 23% of the sites were the same, and on 2 none were. The app wrote more, 1,542 characters at the median against 1,418. It is a small set with a clear direction: if your customers use Doubao on a phone, take the app's answer.

Before it writes, Doubao breaks a question into searches, 5 at the median over 34 website answers. `search_queries` hands you those searches as they were: a list of phrasings your content may be missing.

| The same questions | Cited sites in common | Median characters (app / web) |
| --- | --- | --- |
| Doubao app and web, 8 questions | 23% | 1,542 / 1,418 |
| Yuanbao app and web, 10 questions | 24% | 1,810 / 2,086 |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from the Doubao model API

Volcano Engine sells the Doubao models with a web search plugin: the answer comes from the model and prompt you choose, for an app of your own. It is not the answer a user reads in the Doubao app. To watch a brand or its sources, take the app's and the website's.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The answer in the app | Returns the model's own answer | `doubao.app.answers.get`, $0.02292 an answer |
| What people in one province see | None | `doubao.web.answers.get`, from any of 31 provinces, $0.02292 an answer |
| A screenshot for a client | None | Add `screenshot=true` on the app or the website, $0.02292 more each: [how](https://dataxapi.com/answers/ai-answer-screenshot-api/) |
| Trends in bulk | Charged by model use | `doubao.answers.get`, $0.0075 an answer |

Read on 2026-12-22 in the platform's own documents: Volcano Engine Ark documents: web search plugin

## Good to know before you call

- **Fields it cannot give**: 3 of the 3 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I collect Doubao's answers and sources in bulk?

Send the questions one by one to `doubao.app.answers.get` (the app) or `doubao.web.answers.get` (the website) and fetch each by its job ID: `text` is the answer, `sources` the URLs cited, `search_queries` its searches. 100 questions on both come to $4.584.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What Doubao data can I get through the API?

3 endpoints: answers, web, app. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Doubao API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/doubao/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Doubao API priced?

Per call, no subscription. From $0.0075 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to check weekly if AI assistants mention your brand](https://dataxapi.com/guides/check-brand-in-ai-answers-weekly.md)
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

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/doubao/)
