# Google search volume vs AI prompt volume for one keyword

DataXAPI looks up both in bulk. For coffee grinder, over the last 12 months in the US, that is about 105,000 Google searches a month and an estimated 12,000 questions to AI assistants: about 12% as many. Google volumes for up to 1,000 keywords cost $0.162 a call, and AI prompt estimates take up to 1,000 as well. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the US monthly search volume of up to 1,000 keywords in one call, with month-by-month figures | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | $0.162 a call |
| Estimate how often people in the US ask AI assistants about a keyword each month, up to 1,000 keywords a call, with month-by-month figures | [`ai_search.keywords.volume.get`](../apis/ai_search/keywords/volume/get.md) | $0.018 a call, plus $0.00018 a keyword |
| See how searches for a term moved on Google over the last 12 months (0 to 100), or from the last hour back to 2004, by country | [`google_search.keywords.history`](../apis/google_search/keywords/history.md) | $0.004 a call |
| Enter a keyword and country and get Ahrefs related keywords and the questions people ask, each with a volume range and a difficulty band | [`ahrefs.keywords.related`](../apis/ahrefs/keywords/related.md) | $0.0055 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Month by month, is AI's share growing?

Not in a straight line for `coffee grinder`: it moved between 7% and 18%. Google searches nearly double in November and December, when people buy gifts, and questions to AI do not follow, so AI's share is lowest in the busy season. One reading: people weighing up a purchase ask AI, and people ready to buy still search.

| Month | Google searches | AI prompts (estimated) | AI as a share of Google |
| --- | --- | --- | --- |
| December 2025 | 165,000 | 14,690 | 9% |
| March 2026 | 90,500 | 12,893 | 14% |
| June 2026 | 74,000 | 8,708 | 12% |
| September 2026 | 90,500 | 16,407 | 18% |
| November 2026 | 165,000 | 12,077 | 7% |

## How should you use the two?

Look your keyword list up on both sides and sort by AI's share. Where it is high, write for being cited: the answer, price and figures in the first paragraph. Where searches are many and the share is low, keep doing search as before.

The AI figure is an estimate: no assistant publishes its own. Use it to compare one keyword with another, not as an exact count, and not as people.

## Isn't Google's own Keyword Planner API enough?

It works, but it is part of the Google Ads API: you need an ads account and a developer token, and to apply for them. For the volumes of a list of keywords, a pay-by-the-call endpoint skips that: 1,000 keywords for $0.162, with 12 months of history.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google keyword search volume, $0.162 a call
npx dataxapi call google_search.keywords.volume.get 'keywords=coffee grinder'

# AI search volume, $0.018 a call, plus $0.00018 a keyword
npx dataxapi call ai_search.keywords.volume.get 'keywords=coffee grinder'

# Google search interest over time, $0.004 a call
npx dataxapi call google_search.keywords.history 'keyword=tea' 'region=US'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl "https://api.dataxapi.com/v1/google_search/keywords/volume/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["coffee grinder"]}'
```

## What comes back

What `google_search.keywords.volume.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "19537122-daa8-4a82-ab8c-364e180649ff",
  "data": {
    "items": [
      {
        "keyword": "coffee grinder",
        "volume": 110000,
        "estimated": false,
        "monthly": [
          { "month": "2026-11", "volume": 165000 },
          { "month": "2026-10", "volume": 110000 },
          // … 10 more
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.keywords.volume.get",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:09:39.913Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.162",
      "currency": "USD",
      "balance_after": "9.838"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Google Ads API: historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

## Read next

- [SEO data API by the call: backlinks, rankings, traffic](seo-data-api-pay-per-call.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/google-search-volume-vs-ai-prompt-volume/
