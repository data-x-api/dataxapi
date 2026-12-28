# Bing Search API is retired: what to use instead

The Bing Search APIs were retired on August 11, 2025. If you need Bing's own results, DataXAPI returns the whole page for $0.0045, with organic results, ads and the AI summary. If you just need web search for a program or an AI, Google's or Brave's results cost less, $0.0009 a search. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a whole Bing US results page in one call: organic results, ads, related searches, and the AI summary with its citations | [`bing.full.results.search`](../apis/bing/full/results/search.md) | $0.0045 a call |
| Get Google's organic results for a query: position, title, link and snippet, by country, language and city, up to two pages | [`google_search.results.search`](../apis/google_search/results/search.md) | $0.0009 a call |
| Get Brave Search's web results for a query: position, title, link and snippet, by country, 20 a call | [`brave.results.search`](../apis/brave/results/search.md) | $0.0013 a call |
| Search Google and get the text of up to five result pages as Markdown in the same call, ready for an AI to read | [`google_search.sources.search`](../apis/google_search/sources/search.md) | $0.0075 a call |
| Get the answer Copilot gives inside Bing search and the pages it cites: the AI answer Bing users see first | [`bing.copilot_search.get`](../apis/bing/copilot_search/get.md) | $0.00156 a call |
| Search Google News by keyword: headline, publisher, time published and link, with a snippet where there is one, up to 20 a call | [`google_search.news.search`](../apis/google_search/news/search.md) | $0.0007 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What is the official replacement?

There are two, both made for AI. The retirement notice sends customers to Grounding with Bing Search, for AI agents on Azure. The newer one is Web IQ, paid by the call, with web search at $7 per 1,000. Its terms say the content may be shown only on the same interface as an LLM's, with at most 200 characters from a source, and may not be stored in a database.

If what you build is an AI answer with sources, look at those two. If you used the list of results for rank tracking, monitoring, a search box or crawling, you need another API that returns a list.

## Which replacement for which use?

Start from what you used it for:

| You used it for | Use | Per 1,000 |
| --- | --- | --- |
| Bing rankings and ads | [`bing.full.results.search`](../apis/bing/full/results/search.md) | $4.50 |
| Web search for a program | [`google_search.results.search`](../apis/google_search/results/search.md) | $0.90 |
| Web search that is not Google | [`brave.results.search`](../apis/brave/results/search.md) | $1.30 |
| Reading for an AI, with page text | [`google_search.sources.search`](../apis/google_search/sources/search.md) | $7.50 |
| What Bing's Copilot answers | [`bing.copilot_search.get`](../apis/bing/copilot_search/get.md) | $1.56 |
| News | [`google_search.news.search`](../apis/google_search/news/search.md) | $0.70 |

## How much code changes?

Bing gave `name`, `url` and `snippet` in `webPages.value`. In the whole Bing page here they are `title`, `url` and `snippet` in `data.item.results`, with a `position` beside them; from the Google or Brave list endpoints they are in `data.items`, under the same names. Send your key as `Authorization: Bearer`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bing SERP, $0.0045 a call
npx dataxapi call bing.full.results.search 'query=coffee grinder'

# Google search results, $0.0009 a call
npx dataxapi call google_search.results.search 'query=ceramic pour over'

# Brave search results, $0.0013 a call
npx dataxapi call brave.results.search 'query=ceramic pour over'

# Google search results: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call google_search.results.search 'query=ceramic pour over' --pages 5 --max-spend 0.0045 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/bing/full/results/search" \
  --data-urlencode "query=coffee grinder" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `bing.full.results.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "36616b29-e7f3-4094-87d6-3995b0c8f358",
  "data": {
    "item": {
      "query": "coffee grinder",
      "results": [
        {
          "position": 1,
          "title": "How to choose a manual coffee grinder",
          "url": "https://dailybrew.example.org/results/coffee-grinder",
          "domain": "dailybrew.example.org",
          "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
          "published_at": "2026-09-24"
        },
        {
          "position": 2,
          "title": "How to choose a electric coffee grinder",
          "url": "https://millworks.example.org/results/coffee-grinder",
          "domain": "millworks.example.org",
          "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
          "published_at": "2026-10-12"
        },
        // … 6 more
      ],
      "features": [],
      "ads": [
        {
          "position": 1,
          "title": "Manual Burr Coffee Grinder",
          "url": "https://dailybrew.example.org/ads/coffee-grinder",
          "advertiser": "Daily Brew",
          "text": "Compare burr sizes and grind settings for your morning coffee.",
          "block": "top",
          "sitelinks": [
            "Grinding guide",
            "Shop grinders",
            // … 2 more
          ],
          "badges": ["In stock", "Free shipping"]
        },
        {
          "position": 2,
          "title": "Electric Burr Coffee Grinder",
          "url": "https://millworks.example.org/ads/coffee-grinder",
          "advertiser": "Mill Works",
          "text": "Compare burr sizes and grind settings for your morning coffee.",
          "block": "top",
          "sitelinks": [
            "Grinding guide",
            "Shop grinders",
            // … 2 more
          ],
          "badges": null
        },
        // … 3 more
      ],
      "related_searches": [
        "manual coffee grinder",
        "coffee grinder for espresso",
        // … 8 more
      ],
      "ai_summary": {
        "text": "For espresso, look for a grinder with fine adjustments. A manual burr grinder works well for travel.",
        "citations": [
          {
            "title": "How to choose a manual coffee grinder",
            "url": "https://dailybrew.example.org/citations/coffee-grinder",
            "usage": "cited"
          },
          {
            "title": "How to choose a electric coffee grinder",
            "url": "https://millworks.example.org/citations/coffee-grinder",
            "usage": "cited"
          },
          // … 7 more
        ]
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "bing.full.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:12:26.499Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "people_also_ask": "capability",
      "videos": "capability",
      "products": "capability"
    },
    "billing": {
      "amount": "0.0045",
      "currency": "USD",
      "balance_after": "9.9955"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Bing Search APIs: retirement notice](https://learn.microsoft.com/lifecycle/announcements/bing-search-api-retirement)
- [Web IQ: pricing](https://learn.microsoft.com/en-us/web-iq/resources/pricing)
- [Web IQ: terms of use](https://www.microsoft.com/en-us/webiq/webiq-legal)

## Read next

- [DuckDuckGo search API: what the official one returns](duckduckgo-search-api.md)
- [URL to Markdown API: web pages as text an AI can read](url-to-markdown-api.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bing-search-api-alternative/
