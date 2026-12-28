# SEO data API by the call: backlinks, rankings, traffic

Yes, DataXAPI sells it by the lookup. Domain rating and organic traffic cost $0.0075, backlinks at $0.015 for 20, ranked keywords at $0.065 for 100, a site's whole traffic at $0.002. There is no monthly fee: you pay for the lookups you make. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up a domain's Ahrefs data in one call: rating (DR), monthly organic traffic, traffic value, backlinks and referring domains | [`ahrefs.domains.metrics`](../apis/ahrefs/domains/metrics.md) | $0.0075 a call |
| List the links Ahrefs knows to point to a domain: source page, target page, title, anchor text and the source's domain rating | [`ahrefs.domains.backlinks.list`](../apis/ahrefs/domains/backlinks/list.md) | $0.015 a call |
| List the keywords a domain ranks for on Google, in the US or another country: position, monthly volume, difficulty | [`seo.domains.ranked_keywords.list`](../apis/seo/domains/ranked_keywords/list.md) | $0.065 a call |
| Enter a keyword and country and get Ahrefs related keywords and the questions people ask, each with a volume range and a difficulty band | [`ahrefs.keywords.related`](../apis/ahrefs/keywords/related.md) | $0.0055 a call |
| Get Ahrefs' exact figures for the one keyword you enter: difficulty (0 to 100), monthly searches | [`ahrefs.keywords.metrics`](../apis/ahrefs/keywords/metrics.md) | $0.008 a call |
| Look up a domain's Semrush overview in one call: Authority Score, organic and paid traffic and keywords, traffic value, backlinks | [`semrush.domains.metrics`](../apis/semrush/domains/metrics.md) | $0.008 a call |
| Get Semrush data on one keyword: monthly searches, difficulty, cost per click, ad competition and intent | [`semrush.keywords.metrics`](../apis/semrush/keywords/metrics.md) | $0.008 a call |
| Look up a website's monthly visits, three-month trend, top countries, global rank, bounce rate and visit time by domain, with search | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | $0.002 a call |
| Look up who visits a website by domain: gender and age split, and the sites, topics and categories they like | [`similarweb.sites.audience.get`](../apis/similarweb/sites/audience/get.md) | $0.002 a call |
| Find the websites most like a given one by domain, up to 20 a call, most similar first: domain, similarity, category | [`similarweb.sites.related`](../apis/similarweb/sites/related.md) | $0.002 a call |
| Get the US monthly search volume of up to 1,000 keywords in one call, with month-by-month figures | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | $0.162 a call |
| Get exact Google figures for up to 100 keywords in one call: monthly searches, difficulty (0 to 100), cost per click | [`seo.keywords.metrics.list`](../apis/seo/keywords/metrics/list.md) | $0.045 a call |

Errors and timeouts are not charged. Twelve of them are listed here. Each ID opens its parameters and fields.

## What does each usual lookup cost?

With no subscription, one lookup of each:

| What you want to know | Endpoint | Each call returns | A call |
| --- | --- | --- | --- |
| A site's rating and organic traffic | [`ahrefs.domains.metrics`](../apis/ahrefs/domains/metrics.md) | Rating, monthly organic traffic, its value, backlinks, referring domains | $0.0075 |
| Who links to it | [`ahrefs.domains.backlinks.list`](../apis/ahrefs/domains/backlinks/list.md) | 20 backlinks with anchor text and source rating | $0.015 |
| Which keywords bring it traffic | [`seo.domains.ranked_keywords.list`](../apis/seo/domains/ranked_keywords/list.md) | Up to 100 keywords with rank, volume, difficulty | $0.065 |
| Whole traffic and its channels | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | Monthly visits, global rank, bounce rate, channel shares | $0.002 |
| Which sites link to a site or a page | [`seo.backlinks.list`](../apis/seo/backlinks/list.md) | Up to 100 sites, one link of each | $0.05 |
| Which pages get search traffic | [`seo.domains.pages.list`](../apis/seo/domains/pages/list.md) | Up to 100 pages with estimated traffic and keyword counts | $0.045 |
| Volume and difficulty for a batch | [`seo.keywords.metrics.list`](../apis/seo/keywords/metrics/list.md) | Up to 100 keywords with difficulty, cost per click, intent and 12 months | $0.045 |
| Long-tail keywords from one | [`seo.keywords.suggestions.list`](../apis/seo/keywords/suggestions/list.md) | Up to 100, the most searched first | $0.045 |
| Volumes for a batch of keywords | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | Up to 1,000 keywords, month by month | $0.162 |

## Which endpoints give Ahrefs, Semrush and Similarweb data?

One key reads all three, with no subscription to any. They measure different things, so take each for its own kind of question and do not compare scores across them:

| Data | Best question for it | Endpoints | A call |
| --- | --- | --- | --- |
| [Ahrefs](../apis/ahrefs.md) | How hard is this keyword, and how many sites must link to me | `ahrefs.keywords.metrics`, `ahrefs.domains.metrics`, `ahrefs.domains.backlinks.list`, `ahrefs.keywords.related` | $0.0055 to $0.015 |
| [Semrush](../apis/semrush.md) | Does this rival live on organic search or on ads, and which keywords bring it | `semrush.domains.metrics`, `semrush.keywords.metrics` | $0.008 |
| [Similarweb](../apis/similarweb.md) | How many people visit this site, from where, and who are they | `similarweb.sites.metrics`, `similarweb.sites.audience.get`, `similarweb.sites.related` | $0.002 |

## What does a month cost for 10, 100 or 1,000 sites?

One of each for every site: all traffic, rating and organic traffic, 20 backlinks, up to 100 ranked keywords. Take only one or two and you pay for those alone. Set the last column beside the monthly fee you pay now.

| Sites a month | All traffic | Rating and organic | Backlinks (20 each) | Keywords (100 each) | All four |
| --- | --- | --- | --- | --- | --- |
| 10 | $0.02 | $0.075 | $0.15 | $0.65 | **$0.895** |
| 100 | $0.20 | $0.75 | $1.50 | $6.50 | **$8.95** |
| 1,000 | $2.00 | $7.50 | $15.00 | $65.00 | **$89.50** |

## What does a backlink look like?

Five things for each: the page it is on, the page it points to, the anchor text, the title and the source domain's rating. For etsy.com on December 22, the first ones include a story on inc.com (rating 91) with the anchor “For sellers based in the United States”, pointing to Etsy's fees page, and a Coursera article on affiliate marketing (rating 91) pointing to Etsy's affiliates page. A call returns 20; the total is in `ahrefs.domains.metrics`.

## How do you use it from an AI?

Connect DataXAPI's MCP server to Claude, ChatGPT or Cursor and say: “Look up the rating, organic traffic and top 100 keywords of example.com and example.org, find the keywords they rank for and I do not, sort by volume, and spend no more than $0.20.” It calls the endpoints above itself and puts the results in one table.

## How do you look into one competitor?

Four calls, $0.0895 in all. Whole traffic and channels first, to see whether it lives on search; then rating and organic traffic; if search matters, its top 100 keywords, to see which you could rank for; last, where its links come from, and which you could get.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Ahrefs domain rating and organic traffic, $0.0075 a call
npx dataxapi call ahrefs.domains.metrics 'domain=example.org'

# Ahrefs backlinks of a domain, $0.015 a call
npx dataxapi call ahrefs.domains.backlinks.list 'domain=example.org'

# Keywords a site ranks for, $0.065 a call
npx dataxapi call seo.domains.ranked_keywords.list 'domain=example.org'

# Keywords a site ranks for: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call seo.domains.ranked_keywords.list 'domain=example.org' --pages 5 --max-spend 0.325 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/ahrefs/domains/backlinks/list" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `ahrefs.domains.backlinks.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "c792bf88-e672-4852-83cb-29c005251b7f",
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
    "capability": "ahrefs.domains.backlinks.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "source_domain": "capability",
      "links_from_domain": "capability",
      "source_rank": "capability",
      "page_rank": "capability",
      "dofollow": "capability",
      "link_type": "capability",
      "spam_score": "capability",
      "first_seen_at": "capability",
      "last_seen_at": "capability",
      "source_lang": "capability",
      "source_region": "capability"
    },
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Website traffic API: total visits vs search traffic](website-traffic-api.md)
- [Google search volume vs AI prompt volume for one keyword](google-search-volume-vs-ai-prompt-volume.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/seo-data-api-pay-per-call/
