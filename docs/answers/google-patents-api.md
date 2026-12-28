# Google Patents API: search patents by keyword

Google Patents has no keyword search API; what Google publishes is a dataset in BigQuery, queried in SQL. DataXAPI searches by keyword: 25 patents a call with publication number, assignee, inventor, filing and publication dates and PDF link, for $0.0009. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Google Patents by keyword: publication number, title, assignee, inventor, filing and publication dates, and PDF link | [`google_search.patents.search`](../apis/google_search/patents/search.md) | $0.0009 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which of the two suits you?

It depends on whether you analyse everything or look things up.

|  | The BigQuery dataset | DataXAPI patent search |
| --- | --- | --- |
| How you ask | SQL | A keyword |
| What you need | A Google Cloud project with billing | One key |
| Suits | Statistics over millions of patents | Prior art, watching rivals, sources for an AI |
| Cost | By data scanned | $0.0009 a call, $0.90 for 1,000 |

## One real DataXAPI call: who files on “wireless charging”?

One call on December 17, 2026 returned 25: 18 from the US, 3 from Korea, 2 EU designs, and 1 each from Europe and Japan. LG Electronics had 5 and Samsung 6, under two spellings, so unify company names before you count. 18 came with a PDF, and filing dates ran from April 2018 to October 2025.

## How do you watch a rival's new patents?

Search the company's name with a technical term once a week, merge by publication number, and look only at what was published since. A patent is published some time after it is filed, so go by `published_at`, not the filing date. 20 searches weekly come to $0.072 a month.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google Patents search, $0.0009 a call
npx dataxapi call google_search.patents.search 'query=ceramic pour over'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/google_search/patents/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `google_search.patents.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "34dbc504-332b-414b-a229-67ea30d1341c",
  "data": {
    "items": [
      {
        "id": "1606613530579152",
        "title": "Ceramic pour over, explained start to finish",
        "url": "https://www.dataxapi.com/examples/1606613530579152",
        "filed_at": "2025-10-21T00:00:00.000Z",
        "published_at": "2025-10-27T00:00:00.000Z",
        "inventor": "Trail & Lens",
        "assignee": "Lumen Outdoor",
        "pdf_url": null,
        "snippet": null
      },
      // … 24 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 25
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.patents.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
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

- [Google Cloud: Google Patents Public Datasets](https://cloud.google.com/blog/topics/public-datasets/google-patents-public-datasets-connecting-public-paid-and-private-patent-data)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/google-patents-api/
