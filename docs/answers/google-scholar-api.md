# Google Scholar API: papers, citations and PDFs by keyword

Google Scholar has no official API and offers no bulk access. DataXAPI searches it by keyword: 10 papers a page with title, year, publication, citation count, snippet and PDF link, for $0.002 a call or $2.00 for 1,000. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Google Scholar by keyword: paper title, year, publication, citation count, snippet and PDF link | [`google_search.scholar.search`](../apis/google_search/scholar/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does one DataXAPI search bring back?

On December 17, 2026 we searched “attention is all you need”: 10 papers came back, 8 of them with a PDF link. The first ones:

| Paper | Year | Cited by |
| --- | --- | --- |
| Attention is all you need | 2017 | 289,688 |
| Is Attention All You Need? | 2025 | 17 |
| Tensor product attention is all you need | 2026 | 66 |
| Attention is all you need in speech separation | 2021 | 1,207 |

## What does a literature review cost?

Take 20 keywords and 5 pages of each: 1,000 results for $0.20. Merge them by title, then sort by citations and year, and you have a first reading list. The order is Google Scholar's own, not by citations, so do that sort yourself.

Papers with one title, a preprint and its published version, often take a line each with citations of their own. Lower-case the titles, drop the punctuation, then check the year, and the merge gets much cleaner.

## Can an AI do it?

Yes. Connect DataXAPI's MCP server to Claude, ChatGPT or Cursor and say: “Search Google Scholar for retrieval augmented generation evaluation, 3 pages, keep the last three years, merge duplicates, and list the 15 most cited with PDF links. Spend no more than $0.02.”

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google Scholar search, $0.002 a call
npx dataxapi call google_search.scholar.search 'query=ceramic pour over'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/google_search/scholar/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `google_search.scholar.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "dddf2654-22af-49e7-8eb3-12fa42610c1b",
  "data": {
    "items": [
      {
        "id": "1789570860271626",
        "title": "Ceramic pour over: a beginner's guide in 8 minutes",
        "url": "https://www.dataxapi.com/examples/1789570860271626",
        "year": 2017,
        "citations": 291327,
        "publication": "Northside Coffee - Field Research Letters, 2025",
        "pdf_url": "https://www.dataxapi.com/examples/1789570860271626",
        "snippet": "My honest take on ceramic pour over, a month in."
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.scholar.search",
    "result_status": "complete",
    "fetched_at": "2026-12-22T22:26:20.302Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Google Scholar help: no bulk access](https://scholar.google.com/intl/en/scholar/help.html)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/google-scholar-api/
