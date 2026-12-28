# Copilot answers API

DataXAPI puts your question to Copilot on the web and returns the answer people see with the pages it cites: $0.00498 an answer, $4.98 for 1,000, from any of 242 countries and territories.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Copilot answers with citations | Question · `POST /v1/copilot/answers/get` | AI answer and sources | $0.00498/call |

## The endpoint for Copilot, and what each returns

- [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get.md): Send a question to Copilot on the web and get back the full answer and the pages it cites. Options include country.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get.md) | Question · `POST /v1/copilot/answers/get` | AI answer and sources | $0.00498/call |

## DataXAPI tested: Copilot likes official documents, and is closest to ChatGPT

We asked the same 57 buyer's questions once: 56 of the 57 answers cited pages, 3 to 4 sites each at the median. 80% of the answers in Chinese and 50% of those in English cited a platform's own documents. Communities are rare: 9% of the Chinese answers cited a site like CSDN. To be cited by Copilot, get your own product pages and documents right first.

| Sites in common with Copilot, on average | In Chinese | In English |
| --- | --- | --- |
| ChatGPT | 22% | 25% |
| Google AI Overviews | 11% | 8% |
| Perplexity | 9% | 7% |
| Gemini | 7% | 11% |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from Microsoft's Copilot API

Microsoft's 365 Copilot Chat API is in preview and works only for users with a Microsoft 365 Copilot add-on license. It answers from a company's own files as well as the web, for apps used inside that company. The answer anyone sees on the Copilot website has to be taken from the website.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The answer anyone sees on the Copilot website | An answer drawing on company files, with a license | `copilot.answers.get`, $0.00498 an answer |
| The AI answer in Bing search | None | `bing.copilot_search.get`, $0.00156 an answer |

Read on 2026-12-22 in the platform's own documents: [Microsoft 365 Copilot Chat API overview](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/ai-services/chat/overview)

## Good to know before you call

- **Fields it cannot give**: 1 of the 1 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I check whether Copilot recommends my product?

List 30 to 100 questions customers ask that do not name you, put each to `copilot.answers.get`, and look for your brand in `text` and your domain in `sources`. 100 questions come to $0.498.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What Copilot data can I get through the API?

1 endpoint: answers. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Copilot API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/copilot/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Copilot API priced?

Per call, no subscription. The endpoint costs $0.00498 a call. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Does ChatGPT recommend different brands by country?](https://dataxapi.com/answers/does-chatgpt-recommend-different-brands-by-country.md)
- [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/copilot/)
