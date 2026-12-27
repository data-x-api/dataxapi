# Baidu search and AI answers API

DataXAPI returns the AI answer on Baidu's search page with the pages it cites for $0.0075, and Baidu's results for a keyword, with position, title, link and snippet, for $0.0050.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Baidu search results | Keyword · `GET/POST /v1/baidu/results/search` | Search result with its position list | $0.0050/call |
| Baidu Index of a keyword for one day | The keyword asked about · `GET /v1/baidu/keywords/index/get` | Search index of one day | $0.0650/call |
| Baidu AI Search answers | Question · `POST /v1/baidu/answers/get` | AI answer and sources | $0.0075/call |

Also known as: 百度, 百度搜索

## The 3 endpoints for Baidu, and what each returns

- [Baidu search results](https://dataxapi.com/apis/baidu/results/search.md): Get the first page of Baidu's web results for a query: position, title, link and snippet, usually in 4 to 8 seconds.
- [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get.md): Get a keyword's Baidu search index for one day: all of China, a province or a city, on computers, phones or both. One keyword, one day and one figure a call, not a curve; for a trend, ask for more days.
- [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get.md): Ask Baidu AI Search a question and get the full answer and the pages it cites: what Baidu users read first.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get.md) | Question · `POST /v1/baidu/answers/get` | AI answer and sources | $0.0075/call |

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get.md) | The keyword asked about · `GET /v1/baidu/keywords/index/get` | Search index of one day | $0.0650/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu search results](https://dataxapi.com/apis/baidu/results/search.md) | Keyword · `GET/POST /v1/baidu/results/search` | Search result with its position list | $0.0050/call |

## DataXAPI tested: 79% of Baidu's AI answers cited CSDN

We looked up 35 buyer's questions in Chinese and 34 had an AI answer, each citing 7 sites at the median. CSDN was in 27 of them, Zhihu columns in 12, Baidu's own Baijiahao in 8 and WeChat articles in 5. Baidu marks which sources went into the answer, and only those are counted.

It shares 24% of its sources with ERNIE, from the same company, and only 2% to 3% with ChatGPT, Doubao or Copilot. What works for ChatGPT tells you little about Baidu.

| Sites in common with Baidu's AI search | The same 35 questions |
| --- | --- |
| ERNIE | 24% |
| Qwen | 9% |
| DeepSeek app | 7% |
| Yuanbao | 4% |
| ChatGPT | 3% |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from Baidu's own search API

Qianfan's Baidu Search API searches the web for a query and returns summaries and links, 1,500 calls a month free and then by use: right for giving your own AI a search tool. It does not show the search page itself. The positions and the AI answer people read there have to be taken from the page.

| What you need | Qianfan's Baidu Search API | With DataXAPI |
| --- | --- | --- |
| The AI answer on the search page, with sources | None | `baidu.answers.get`, $0.0075 an answer |
| Which pages come up for a keyword, and where | Summaries and links | `baidu.results.search`, $0.0050 a search |

Read on 2026-12-22 in the platform's own documents: [Baidu AI Cloud: Baidu Search API](https://cloud.baidu.com/doc/qianfan/s/2mh4su4uy)

## Good to know before you call

- **Page sizes**: A list returns 10 items a page. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 1 of the 3 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I check whether Baidu's AI search cites my site?

Send what customers search for to `baidu.answers.get` and filter the returned `sources` by your domain; only those with `usage` of `cited` went into the answer. 100 searches come to $0.75.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What Baidu data can I get through the API?

3 endpoints: answers, keywords, results. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Baidu API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/baidu/results/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Baidu API priced?

Per call, no subscription. From $0.0050 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Baidu search results API: the official one and rankings](https://dataxapi.com/answers/baidu-search-results-api.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/baidu/)
