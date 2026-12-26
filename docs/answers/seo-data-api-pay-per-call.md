# SEO data API by the call: backlinks, rankings, traffic

Yes, DataXAPI sells it by the lookup. Domain rating and organic traffic cost $0.0075, backlinks at $0.015 for 20, ranked keywords at $0.065 for 100, a site's whole traffic at $0.002. There is no monthly fee: you pay for the lookups you make. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up a domain's rating (DR), monthly organic traffic, traffic value, backlinks and referring domains in one call | [`seo.domains.metrics`](../apis/seo/domains/metrics.md) | $0.0075 a call |
| List the links pointing to a domain: source page, target page, title, anchor text and the source's domain rating | [`seo.domains.backlinks.list`](../apis/seo/domains/backlinks/list.md) | $0.015 a call |
| List the keywords a domain ranks for on Google, in the US or another country: position, monthly volume, difficulty and landing page | [`seo.domains.ranked_keywords.list`](../apis/seo/domains/ranked_keywords/list.md) | $0.065 a call |
| Enter a keyword and country and get related keywords and the questions people ask, each with a volume range and difficulty, up to 40 a call | [`seo.keywords.related`](../apis/seo/keywords/related.md) | $0.0055 a call |
| Look up a website's monthly visits, three-month trend, top countries, global rank, bounce rate and visit time by domain, with search | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | $0.002 a call |
| Get the US monthly search volume of up to 1,000 keywords in one call, with month-by-month figures | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | $0.162 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do the five usual lookups cost?

With no subscription, one lookup of each:

| What you want to know | Endpoint | Each call returns | A call |
| --- | --- | --- | --- |
| A site's rating and organic traffic | [`seo.domains.metrics`](../apis/seo/domains/metrics.md) | Rating, monthly organic traffic, its value, backlinks, referring domains | $0.0075 |
| Who links to it | [`seo.domains.backlinks.list`](../apis/seo/domains/backlinks/list.md) | 20 backlinks with anchor text and source rating | $0.015 |
| Which keywords bring it traffic | [`seo.domains.ranked_keywords.list`](../apis/seo/domains/ranked_keywords/list.md) | Up to 100 keywords with rank, volume, difficulty | $0.065 |
| Whole traffic and its channels | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | Monthly visits, global rank, bounce rate, channel shares | $0.002 |
| Volumes for a batch of keywords | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | Up to 1,000 keywords, month by month | $0.162 |

## What does a month cost for 10, 100 or 1,000 sites?

One of each for every site: all traffic, rating and organic traffic, 20 backlinks, up to 100 ranked keywords. Take only one or two and you pay for those alone. Set the last column beside the monthly fee you pay now.

| Sites a month | All traffic | Rating and organic | Backlinks (20 each) | Keywords (100 each) | All four |
| --- | --- | --- | --- | --- | --- |
| 10 | $0.02 | $0.075 | $0.15 | $0.65 | **$0.895** |
| 100 | $0.20 | $0.75 | $1.50 | $6.50 | **$8.95** |
| 1,000 | $2.00 | $7.50 | $15.00 | $65.00 | **$89.50** |

## What does a backlink look like?

Five things for each: the page it is on, the page it points to, the anchor text, the title and the source domain's rating. For etsy.com on December 22, the first ones include a story on inc.com (rating 91) with the anchor “For sellers based in the United States”, pointing to Etsy's fees page, and a Coursera article on affiliate marketing (rating 91) pointing to Etsy's affiliates page. A call returns 20; the total is in `seo.domains.metrics`.

## How do you use it from an AI?

Connect DataXAPI's MCP server to Claude, ChatGPT or Cursor and say: “Look up the rating, organic traffic and top 100 keywords of example.com and example.org, find the keywords they rank for and I do not, sort by volume, and spend no more than $0.20.” It calls the endpoints above itself and puts the results in one table.

## How do you look into one competitor?

Four calls, $0.0895 in all. Whole traffic and channels first, to see whether it lives on search; then rating and organic traffic; if search matters, its top 100 keywords, to see which you could rank for; last, where its links come from, and which you could get.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Domain rating and organic traffic, $0.0075 a call
npx dataxapi call seo.domains.metrics 'domain=example.org'

# Backlinks of a domain, $0.015 a call
npx dataxapi call seo.domains.backlinks.list 'domain=example.org'

# Keywords a site ranks for, $0.065 a call
npx dataxapi call seo.domains.ranked_keywords.list 'domain=example.org'

# Keywords a site ranks for: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call seo.domains.ranked_keywords.list 'domain=example.org' --pages 5 --max-spend 0.325 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/seo/domains/backlinks/list" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `seo.domains.backlinks.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "b772c7bc-49a0-4f53-a89c-aa3c0a50cc5d",
  "data": {
    "items": [
      {
        "source_url": "https://guides.example.org/websites",
        "target_url": "https://example.org/",
        "title": "How to document a website",
        "anchor": "example domain",
        "domain_rating": 94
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
    "capability": "seo.domains.backlinks.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once: [what to fill in, for Claude, ChatGPT, Cursor, Codex, Dify, n8n and others](../integrations/README.md). Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Google search volume vs AI prompt volume for one keyword](google-search-volume-vs-ai-prompt-volume.md)
- [Website traffic API: total visits vs search traffic](website-traffic-api.md)

---

Prices as of 2026-12-26. The same page on the site: https://dataxapi.com/answers/seo-data-api-pay-per-call/
