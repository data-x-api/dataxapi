# Perplexity answers API

DataXAPI returns Perplexity's web answer to a question with every source it lists for $0.00384, or its official Sonar API's answer in seconds for $0.01104.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Perplexity answers with citations | Question · `POST /v1/perplexity/answers/get` | AI answer and sources | $0.00384/call |
| Perplexity Sonar API answers | Question · `POST /v1/perplexity/api/answers/get` | AI answer and sources | $0.01104/call |

## The 2 endpoints for Perplexity, and what each returns

- [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get.md): Send a question to Perplexity on the web and get back the full answer and every source it lists. Options include country, full screenshots. Collected while signed in. Account history may affect the answer.
- [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get.md): Ask Perplexity's own Sonar API a question with web search: answer and sources in seconds, to compare with the web version.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get.md) | Question · `POST /v1/perplexity/answers/get` | AI answer and sources | $0.00384/call |

### Official API (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get.md) | Question · `POST /v1/perplexity/api/answers/get` | AI answer and sources | $0.01104/call |

## DataXAPI tested: more citations than ChatGPT, and steadier ones

On the same 57 buyer's questions, asked twice, Perplexity gave 108 answers, each citing 6 to 7 sites at the median against ChatGPT's 4. Between two answers to one question 56% of the sites were the same on average, the most of the three assistants we asked twice. In Chinese, 55% of its answers cited developer communities such as CSDN and Juejin; in English, 18% cited Reddit or another forum.

| The same question twice (where both had sources) | Cited sites in common | Nothing in common |
| --- | --- | --- |
| Perplexity | 56% | 1 of 50 |
| ChatGPT | 47% | 2 of 57 |
| Gemini | 23% | 15 of 51 |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from Perplexity's own API

Perplexity sells Sonar and other APIs, charged by model use and by search, to put web answers in your own product. To watch a brand, you want the answer its website gives people; here you can fetch both and compare.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The answer on its website | Sonar returns the API's answer | `perplexity.answers.get`, $0.00384 an answer |
| An answer in seconds | Sonar, by use, on an account of its own | `perplexity.api.answers.get`, $0.01104 an answer |

Read on 2026-12-22 in the platform's own documents: [Perplexity: API pricing](https://docs.perplexity.ai/docs/getting-started/pricing)

## Good to know before you call

- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I see which of my pages Perplexity cites?

Ask each of your questions 3 times and filter the returned `sources` by your domain: what is left are your cited pages. A site Perplexity cites once is cited again about 66% of the time, so 3 runs give a 95% chance of seeing it. 30 questions three times come to $0.3456.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What Perplexity data can I get through the API?

2 endpoints: answers, api. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Perplexity API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/perplexity/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Perplexity API priced?

Per call, no subscription. From $0.00384 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](https://dataxapi.com/answers/how-much-ai-answers-change.md)
- [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand.md)
- [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api.md)
- [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis.md)
- [AI visibility tracking cost per 1,000 answers: tools vs API](https://dataxapi.com/compare/ai-visibility-tools-vs-api.md)
- [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/perplexity/)
