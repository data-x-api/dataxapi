# Google SERP API pricing: 5 services compared

For 10,000 Google searches a month, the lowest bill is $9 and the highest $150. DataXAPI is $9.00 for organic results and $13.80 for the whole page with People Also Ask, related searches, videos and products, paid by the search, with no monthly fee. Make only 1,000 this month and you pay $0.90. DataXAPI's endpoints here are from $0.0003 a call, and a failed call is not charged; what others do was checked on 2026-12-22, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get Google's organic results for a query: position, title, link and snippet, by country, language and city, up to two pages | [`google_search.results.search`](../apis/google_search/results/search.md) | $0.0009 a call |
| Get a whole Google US results page in one call: ranked organic results plus People Also Ask, related searches, videos and products | [`google_search.full.results.search`](../apis/google_search/full/results/search.md) | $0.00138 a call |
| See the AI Overview Google shows for a search: its full text and the pages it cites | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 a call |
| Get the local businesses Google shows for a keyword and city: 20 a call with address, rating, review count and coordinates | [`google_search.local_results.search`](../apis/google_search/local_results/search.md) | $0.0003 a call |
| Search Google News by keyword: headline, publisher, time published and link, with a snippet where there is one, up to 20 a call | [`google_search.news.search`](../apis/google_search/news/search.md) | $0.0007 a call |
| Search Google Images by keyword: image link, size, thumbnail and the page each is on, 20 a call | [`google_search.images.search`](../apis/google_search/images/search.md) | $0.0009 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do 10,000 searches a month cost?

Prices were read from each service's pricing page on December 22, 2026, for one search and its first page of results, on the cheapest plan that holds the volume, the month paid in full. What you pay first and what the month uses are listed apart: on a monthly plan, searches you do not make are paid for too.

| Service | First payment | 10,000 searches use | 1,000 searches use | How it charges |
| --- | --- | --- | --- | --- |
| **DataXAPI** | $0.10 of free credit, then from $10 | $9.00 (whole page $13.80) | $0.90 (whole page $1.38) | By the search, no monthly fee |
| Oxylabs | $15 | $15 | $15 | From $15 a month, Google without rendering at $1.00 per 1,000 |
| SearchApi | $40 | $40 | $40 | $40 a month for 10,000 |
| HasData | $49 | $49 | $49 | $49 a month for 20,000 Google results |
| SerpApi | $150 ($25 for the 1,000 plan) | $150 | $25 | $25 a month for 1,000, $75 for 5,000, $150 for 15,000 |

## Can you still use Google's own API?

The Custom Search JSON API is closed to new customers, and existing ones must move by January 1, 2027. Its suggested replacement, Vertex AI Search, covers up to 50 chosen domains, and for the whole web Google asks you to contact it.

## What else besides the web results?

Many searches open with an AI Overview. The same key reads the rest of the page's kinds: AI Overviews at $1.92 per 1,000, Maps businesses at $0.30, News at $0.70 and Images at $0.90.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google search results, $0.0009 a call
npx dataxapi call google_search.results.search 'query=ceramic pour over'

# Google SERP, $0.00138 a call
npx dataxapi call google_search.full.results.search 'query=coffee grinder'

# Google AI Overviews, $0.00192 a call
npx dataxapi call google_search.ai_overviews.get 'prompt=What is the best CRM software for small businesses?'

# Google search results: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call google_search.results.search 'query=ceramic pour over' --pages 5 --max-spend 0.0045 --out result.json
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/google_search/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `google_search.results.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "32d6ed64-9eea-4fb4-bbb5-dd205ee141d8",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1966862550875733",
        "title": "Ceramic pour over: a beginner's guide in 8 minutes",
        "position": 1,
        "snippet": "My honest take on ceramic pour over, a month in.",
        "related_searches": [
          "ceramic pour over for beginners",
          "ceramic pour over near me",
          // … 6 more
        ]
      },
      // … 7 more
    ]
  },
  "page": {
    "next_cursor": "c1.HRtsfIpQdMOrZSL80aDtTii1yREFc4HU0pi6GeU-",
    "cursor_expires_at": "2026-12-24T22:44:31.000Z",
    "has_more": true,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-24T21:44:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "published_at": "capability", "excerpt": "capability" },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- Google: Custom Search JSON API
- Oxylabs pricing
- SearchApi pricing
- HasData pricing
- SerpApi pricing

## Read next

- [Bing Search API is retired: what to use instead](../answers/bing-search-api-alternative.md)
- [How to scrape Google AI Overviews with an API](../answers/google-ai-overviews-api.md)
- [DuckDuckGo search API: what the official one returns](../answers/duckduckgo-search-api.md)
- [How to check whether AI recommends your brand, with an API](../answers/check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](../answers/which-websites-ai-assistants-cite.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/google-serp-apis/
