# Baidu search results API: the official one and rankings

There are two. For what Baidu's results page shows and in what order, DataXAPI's baidu.results.search costs $0.005 a call and gives each result's position, title, link and snippet. For AI to look things up, Baidu Qianfan has an official search API with summaries and links: 1,500 free calls a month handed out at about 50 a day, with real-name verification. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the first page of Baidu's web results for a query: position, title, link and snippet, usually in 4 to 8 seconds | [`baidu.results.search`](../apis/baidu/results/search.md) | $0.005 a call |
| Ask Baidu AI Search a question and get the full answer and the pages it cites: what Baidu users read first | [`baidu.answers.get`](../apis/baidu/answers/get.md) | $0.0075 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do the two differ?

What is official was read in Baidu AI Cloud's documents on December 22, 2026.

|  | Baidu Qianfan search API | DataXAPI Baidu results |
| --- | --- | --- |
| Made for | Letting AI look up current information | Rankings, brand searches, rivals |
| Returns | Title, source, link, summary, date | Position, title, link, snippet |
| To start | A Baidu AI Cloud account, real-name verification, Qianfan enabled | Sign up, take the key, call |
| Cost | 1,500 calls a month free, handed out daily; with billing on, what passes the day's allowance is charged by use | $0.005 a call, no monthly fee |

## How do you track your ranking on Baidu?

List your keywords, search each once a day, find your domain in the results, and keep its position and who is above it. 50 keywords daily come to $7.50 a month. Positions count the whole page, Baidu's own blocks included: when we searched “装修公司” (renovation companies), Baidu's list of picked businesses came 1st. So keep the position on the page and the domains above you; when clicks fall, see who has moved in.

## Can you read Baidu's AI answers as well?

Yes. `baidu.answers.get` returns Baidu AI Search's answer to the same question with its sources, for $0.0075. Being ranked on the page and being in the AI's answer are two different things, so watch both.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Baidu search results, $0.005 a call
npx dataxapi call baidu.results.search 'query=ceramic pour over'

# Baidu AI Search answers, $0.0075 a call
npx dataxapi call baidu.answers.get 'prompt=适合小户型的扫地机器人推荐哪款？'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/baidu/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `baidu.results.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "fe18cb33-9372-49c2-8b60-899c62dfe271",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1819531838984850",
        "title": "ceramic pour over入门指南：一篇讲清楚",
        "position": 1,
        "snippet": "把ceramic pour over从头到尾讲清楚，看完少走弯路"
      },
      // … 7 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "baidu.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-26T08:57:14.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Baidu AI Cloud Qianfan: search API](https://cloud.baidu.com/doc/qianfan-api/s/Wmbq4z7e5)
- [Baidu AI Cloud Qianfan: search setup guide](https://cloud.baidu.com/doc/qianfan/s/nmweljpt3)

## Read next

- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/baidu-search-results-api/
