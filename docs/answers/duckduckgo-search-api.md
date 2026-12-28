# DuckDuckGo search API: what the official one returns

DuckDuckGo's own public API returns instant answers about a topic, not web search results. For the results, DataXAPI takes a query and returns 20 with position, title, link and snippet for $0.0015 a call, and site: works too. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get DuckDuckGo's web results for a query: position, title, link and snippet, 20 a call | [`duckduckgo.results.search`](../apis/duckduckgo/results/search.md) | $0.0015 a call |
| Get Google's organic results for a query: position, title, link and snippet, by country, language and city, up to two pages | [`google_search.results.search`](../apis/google_search/results/search.md) | $0.0009 a call |
| Get Brave Search's web results for a query: position, title, link and snippet, by country, 20 a call | [`brave.results.search`](../apis/brave/results/search.md) | $0.0013 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Tested: one query on the official API and on DataXAPI

Two queries, once each, on December 22, 2026:

| Query | Official api.duckduckgo.com | DataXAPI |
| --- | --- | --- |
| python asyncio tutorial | Every field empty, no results | 20 pages, realpython.com first |
| python | A disambiguation page with 10 related topics | Web search results |

## How different are the results from Google's?

Very. We ran 10 English queries on both and looked at the first 10 results: on average 2.3 sites and 1.6 exact pages were the same, and only one query had the same page first. So track rankings on each apart. For an AI gathering sources, searching both shows it a good deal more.

| Search results from | Endpoint | A call returns | A call |
| --- | --- | --- | --- |
| DuckDuckGo | [`duckduckgo.results.search`](../apis/duckduckgo/results/search.md) | 20 | $0.0015 |
| Google | [`google_search.results.search`](../apis/google_search/results/search.md) | A page, by country, language and city | $0.0009 |
| Brave | [`brave.results.search`](../apis/brave/results/search.md) | Up to 20, by country | $0.0013 |

## How do you see what it has of one site?

Write `site:example.com your words` as the query and it searches that site alone. Once a week, keep the positions and links, and you see whether new pages have reached DuckDuckGo. 50 queries weekly come to $0.30 a month.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# DuckDuckGo search results, $0.0015 a call
npx dataxapi call duckduckgo.results.search 'query=ceramic pour over'

# Google search results, $0.0009 a call
npx dataxapi call google_search.results.search 'query=ceramic pour over'

# Brave search results, $0.0013 a call
npx dataxapi call brave.results.search 'query=ceramic pour over'

# Google search results: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call google_search.results.search 'query=ceramic pour over' --pages 5 --max-spend 0.0045 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/duckduckgo/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `duckduckgo.results.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "3ea4a1c5-3de3-4af4-839c-ccae4743a739",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1516682496594170",
        "title": "I tried ceramic pour over for 30 days. Here is what happened",
        "position": 1,
        "snippet": "Everything I wish I knew about ceramic pour over before starting."
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "duckduckgo.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "published_at": "capability",
      "excerpt": "capability",
      "related_searches": "capability"
    },
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [DuckDuckGo Instant Answer API](https://api.duckduckgo.com/?q=python&format=json)

## Read next

- [Bing Search API is retired: what to use instead](bing-search-api-alternative.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/duckduckgo-search-api/
