# ChatGPT answers API

DataXAPI puts your question to ChatGPT on the web and returns the answer people really see, the pages it cites and what it searched for: $0.00216 an answer, $2.16 for 1,000, from any of 151 countries and territories.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| ChatGPT answers with citations | Question · `POST /v1/chatgpt/answers/get` | AI answer and sources | $0.00216/call |
| ChatGPT mobile web answers (full) | Question · `POST /v1/chatgpt/full/answers/get` | AI answer and sources | $0.0027/call |

## The 2 endpoints for ChatGPT, and what each returns

- [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get.md): Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for. Options include country.
- [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get.md): Get the answer ChatGPT's mobile web page gives to a question, with the pages it cites and its searches. Options include country, US state, full screenshots.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get.md) | Question · `POST /v1/chatgpt/answers/get` | AI answer and sources | $0.00216/call |

### Full results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get.md) | Question · `POST /v1/chatgpt/full/answers/get` | AI answer and sources | $0.0027/call |

## DataXAPI tested: ask twice, and on average 47% of the cited sites are the same

We asked ChatGPT on the web 57 buyer's questions of the “which data API is best” kind, twice each, and got 114 answers. Every one cited pages, 4 sites at the median, after 2 searches. Between the two answers to one question, on average 47% of the cited sites were the same.

So one question says little about whether ChatGPT mentions you. For your share, ask more questions: [on this data](https://dataxapi.com/answers/how-much-ai-answers-change/), 100 questions asked once carry a margin of about ±8 points and come to $0.216. To watch a single question, ask it 4 times.

| Of ChatGPT's 114 answers | Answers |
| --- | --- |
| Cite sites that are not communities or code hosts, mostly vendors' own and official documents | 113 |
| Cite GitHub, PyPI and other code hosts | 8 |
| Cite Reddit and other forums | 2 |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from the OpenAI API

OpenAI's Responses API with its web search tool also returns answers with citations. That is the model answering under your instructions and settings, right for building your own product. ChatGPT's page has its own system settings, search and layout, and that is what people read. To know what a customer sees when asking ChatGPT, you need the web answer.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The answer people see in ChatGPT | The model's answer under your settings | `chatgpt.answers.get`, $0.00216 an answer |
| The mobile web version, with a full screenshot | None | `chatgpt.full.answers.get`, $0.0027 an answer, a screenshot $0.0006 more |
| The country it is asked from | An approximate location for the search tool | Any of 151 countries and territories; [in four of them](https://dataxapi.com/answers/does-chatgpt-recommend-different-brands-by-country/) the first pick differed widely |

Read on 2026-12-22 in the platform's own documents: [OpenAI: web search tool](https://developers.openai.com/api/docs/guides/tools-web-search)

## Good to know before you call

- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I collect ChatGPT answers and citations in bulk?

Send the questions one by one to `chatgpt.answers.get` and fetch each result by its job ID: `text` is the whole answer, `sources` the URLs and titles it cites, `search_queries` what it searched. 1,000 answers come to $2.16.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What ChatGPT data can I get through the API?

2 endpoints: answers, full. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the ChatGPT API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/chatgpt/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the ChatGPT API priced?

Per call, no subscription. From $0.00216 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to find the pages AI cites and read them in full](https://dataxapi.com/guides/read-the-pages-ai-assistants-cite.md)
- [How to check weekly if AI assistants mention your brand](https://dataxapi.com/guides/check-brand-in-ai-answers-weekly.md)
- [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](https://dataxapi.com/answers/how-much-ai-answers-change.md)
- [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand.md)
- [Does ChatGPT recommend different brands by country?](https://dataxapi.com/answers/does-chatgpt-recommend-different-brands-by-country.md)
- [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api.md)
- [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis.md)
- [AI visibility tracking cost per 1,000 answers: tools vs API](https://dataxapi.com/compare/ai-visibility-tools-vs-api.md)
- [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/chatgpt/)
