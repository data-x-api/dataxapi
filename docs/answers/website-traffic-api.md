# Website traffic API: total visits vs search traffic

DataXAPI returns a site's total visits and channels for $0.002 a domain, $2.00 for 1,000, and its Google organic traffic and backlinks for $0.0075. They are two different numbers, similarweb.sites.metrics and ahrefs.domains.metrics, and both are estimates. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up a website's monthly visits, three-month trend, top countries, global rank, bounce rate and visit time by domain, with search | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | $0.002 a call |
| Find the websites most like a given one by domain, up to 20 a call, most similar first: domain, similarity, category | [`similarweb.sites.related`](../apis/similarweb/sites/related.md) | $0.002 a call |
| Look up who visits a website by domain: gender and age split, and the sites, topics and categories they like | [`similarweb.sites.audience.get`](../apis/similarweb/sites/audience/get.md) | $0.002 a call |
| Look up a domain's Ahrefs data in one call: rating (DR), monthly organic traffic, traffic value, backlinks and referring domains | [`ahrefs.domains.metrics`](../apis/ahrefs/domains/metrics.md) | $0.0075 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## One site, two numbers: etsy.com

Read on December 22, 2026. On the left, every visit, for November 2026; on the right, an estimate of the visits from Google's organic results alone.

|  | All traffic `similarweb.sites.metrics` | Search traffic `ahrefs.domains.metrics` |
| --- | --- | --- |
| Visits a month | 533.6 million | 46.4 million |
| Channels | Direct 32%, organic search 24%, paid search 20%, referrals 4% | — |
| Engagement | 6.0 pages and 290 seconds a visit, 39% bounce rate | — |
| Authority | 52nd in the world | Domain rating 94, 766 million backlinks from 584,000 domains |
| A call | $0.002 | $0.0075 |

## Why do the two “organic search” numbers differ?

By the left-hand source, organic search is about 131 million visits; the right says 46.4 million. The two differ in method and in scope: one estimates visits from every search engine, the other from Google's organic results. Do not put the two on one line. Pick one, and use it to compare sites and months.

## How do you go through a list of rivals cheaply?

Run the whole list through all traffic first, $2.00 for 1,000 domains, and look up search traffic and keywords only for those that live on search. One call already carries the last three months in `visits_history`; for a longer trend, read them once a month: `snapshot` says which month the figures are for. Estimates are rough for small sites, so treat a few thousand visits as an order of magnitude.

If the list is not complete, give `similarweb.sites.related` one domain for up to 20 similar sites, $0.002 a call. The visits in its results are only good for comparing sizes; for a dated figure, look the domain up in all traffic. To sort media or rivals by their readers, `similarweb.sites.audience.get` gives the visitors' gender split, age groups and interests for $0.002 a domain: submit it, then fetch the result by the ID returned, usually 40 to 60 seconds, about a minute and a half for a few sites.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Similarweb website traffic, $0.002 a call
npx dataxapi call similarweb.sites.metrics 'domain=example.org'

# Similarweb similar sites, $0.002 a call
npx dataxapi call similarweb.sites.related 'domain=example.org'

# Similarweb website audience demographics, $0.002 a call
npx dataxapi call similarweb.sites.audience.get 'domain=example.org'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/similarweb/sites/metrics" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `similarweb.sites.metrics` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "08701e37-5cce-4f02-921f-610e79cefc27",
  "data": {
    "item": {
      "domain": "example.org",
      "snapshot": "2026-11-01T00:00:00.000Z",
      "monthly_visits": 10411768,
      "direct_share": 0.3288004864966133,
      "organic_search_share": 0.503302666580568,
      "paid_search_share": 0.00007051531352093819,
      "referral_share": 0.059661099206978235,
      "global_rank": 5762,
      "bounce_rate": 0.45444815795485766,
      "pages_per_visit": 2.7881309558618184,
      "visit_seconds": 137.6975695044914,
      "visits_history": [
        { "month": "2026-09", "visits": 10535583 },
        { "month": "2026-10", "visits": 11209673 },
        // … 1 more
      ],
      "top_countries": [
        {
          "country": "United States",
          "code": "US",
          "share": 0.16783162465651272
        },
        {
          "country": "United Kingdom",
          "code": "GB",
          "share": 0.11427232019343711
        },
        // … 3 more
      ],
      "country_code": "US",
      "country_rank": 7517,
      "category": "computers_electronics_and_technology/programming_and_developer_software",
      "category_rank": 173,
      "organic_social_share": 0.036365666667312585,
      "paid_social_share": 0.00011363208118959846,
      "display_ads_share": 0.0005215106524874367,
      "email_share": 0.003335523818985849,
      "affiliate_share": 0.000004606046345425813,
      "gen_ai_share": 0.06782429313599832,
      "top_keywords": [
        { "keyword": "example domain", "volume": 1706850, "cpc_usd": 1.08 },
        { "keyword": "example org", "volume": 487880, "cpc_usd": 1.54 },
        // … 3 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "similarweb.sites.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:35.000Z",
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

## Read next

- [SEO data API by the call: backlinks, rankings, traffic](seo-data-api-pay-per-call.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/website-traffic-api/
