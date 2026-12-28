# SEO data API

DataXAPI's SEO data API looks up Google keywords, backlinks and pages by the call: volume and difficulty of 100 keywords for $0.0450, 100 long-tail keywords from one for $0.0450, the 100 sites that link to a site for $0.0500, and its pages with search traffic for $0.0450. No monthly fee.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Keywords a site ranks for | A website's domain, such as example.com · `GET /v1/seo/domains/ranked_keywords/list` | Ranked organic keyword list | $0.0650/call |
| Bulk keyword volume and difficulty | Several terms in one request · `POST /v1/seo/keywords/metrics/list` | Keyword metrics list | $0.0450/call |
| Pages of a site with Google traffic | A website's domain, such as example.com · `GET /v1/seo/domains/pages/list` | Page with search traffic list | $0.0450/call |
| Backlinks of a site or page in detail | URL · `GET /v1/seo/backlinks/list` | Backlink list | $0.0500/call |

Also known as: SEO 数据

## The 9 endpoints for SEO data, and what each returns

- [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md): List the keywords a domain ranks for on Google, in the US or another country: position, monthly volume, difficulty, estimated traffic and landing page, those that bring it the most traffic first, up to 100 a page.
- [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list.md): Get exact Google figures for up to 100 keywords in one call: monthly searches, difficulty (0 to 100), cost per click, intent and the last 12 months, in 94 countries and territories. One keyword costs the same as 100, so send them together; for a single one, use semrush.keywords.metrics.
- [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list.md): Turn one keyword into up to 100 searches that contain it, the most searched first, each with exact monthly searches, difficulty (0 to 100), cost per click, intent and the last 12 months.
- [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list.md): Enter a domain to see which of its pages get traffic from Google: the pages that rank for the most keywords, up to 100, each with estimated monthly organic traffic, its ad value and keywords in the top 3 and top 10.
- [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list.md): See who links to a site or one page: up to 100 linking sites, one link of each, with the referring page, anchor text, dofollow or not, first and last seen, the site's strength and a spam score.
- [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list.md): Enter a domain to see the sites that rank on Google for the same keywords: up to 50, each with shared keywords, average position, all its keywords and estimated traffic. Sites that rank for everything, such as YouTube and Reddit, show up too.
- [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list.md): Give your site and a competitor's to get the keywords the competitor ranks for on Google and you do not, or those you both rank for: up to 100, those that bring the competitor the most traffic first, with search volume, difficulty, cost per click, intent and each side's position and page.
- [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list.md): Enter a domain to see which sites link to it: up to 100, the strongest first, each with its links, linking pages, nofollow pages, spam score and first-seen date.
- [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list.md): Enter a domain to see the words others link to it with: up to 100 anchors, the strongest first, each with its links, the sites using it, nofollow sites, spam score and first-seen date.

## Endpoints

### Keywords (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list.md) | Several terms in one request · `POST /v1/seo/keywords/metrics/list` | Keyword metrics list | $0.0450/call |
| [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list.md) | The keyword asked about · `GET /v1/seo/keywords/suggestions/list` | Keyword metrics list | $0.0450/call |

### Domains (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/anchors/list` | Backlink anchor text list | $0.0400/call |
| [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/competitors/list` | Search competitor list | $0.0300/call |
| [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list.md) | A website's domain, such as example.com + The competitor's domain · `GET /v1/seo/domains/keyword_gap/list` | Keyword compared between two sites list | $0.0350/call |
| [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/pages/list` | Page with search traffic list | $0.0450/call |
| [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/ranked_keywords/list` | Ranked organic keyword list | $0.0650/call |
| [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/referring_domains/list` | Referring domain list | $0.0400/call |

### Backlinks (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list.md) | URL · `GET /v1/seo/backlinks/list` | Backlink list | $0.0500/call |

## A real question: six topics for a running site, one call, which first?

Six keywords in one `seo.keywords.metrics.list` call, US figures, $0.0450, the same as for 100:

Start with “marathon training plan”: 74,000 searches a month at a difficulty of only 13. “best running shoes for flat feet” is the easiest and is typed by people about to buy, so it comes second. “trail running shoes” has the most searches and twice the difficulty: later.

| Keyword | Searches a month | Difficulty (0 to 100) | Cost per click |
| --- | --- | --- | --- |
| marathon training plan | 74,000 | 13 | $3.97 |
| best running shoes for flat feet | 12,100 | 6 | $1.27 |
| trail running shoes | 135,000 | 28 | $1.26 |
| road running shoes | 49,500 | 24 | $1.36 |
| running socks | 27,100 | 22 | $3.72 |
| how to lace running shoes | 880 | 31 | $0.34 |

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## Which pages bring a site its traffic, and who links to it

For python.org, `seo.domains.pages.list` returned 100 pages. The home page gets about 142,000 visits a month from search and the downloads page about 55,000; one page of the docs, on lists and dictionaries, ranks for 1,945 keywords by itself. `seo.backlinks.list` returned 100 sites that link to it, one link of each: Oracle's Java documentation, for one, links the word TimSort to the note on sorting in Python's source. For a competitor, the first tells you what to write and the second whom to ask for a link.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## Paying by the call instead of a full SEO suite

For a few dozen domains now and then, one audit for a client, or an agent that looks figures up by itself, paying by the call is enough, and you do not pay a month for a few lookups.

Read on 2026-12-22 in the platform's own documents: [Moz API pricing (a pay-by-volume reference)](https://moz.com/products/api/pricing)

## Good to know before you call

- **Page sizes**: A list returns 50 to 100 items a page, depending on the endpoint. 1 of the 9 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 3 of the 9 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### There are two backlink endpoints. Which one?

To see which sites link to it, `seo.backlinks.list`: up to 100 sites a call, or the links to one page alone, $0.0500. For Ahrefs' DR, `ahrefs.domains.backlinks.list`: 20 links a call, $0.0150.

### Can I ask for this in Claude or Cursor?

Yes. With DataXAPI's MCP server connected, say “look up example.com's rating, backlinks and top 100 keywords, and tell me which I could rank for”; it calls these endpoints itself, $0.0875 in all.

### What SEO data data can I get through the API?

9 endpoints: keywords, domains, backlinks. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the SEO data API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/seo/domains/ranked_keywords/list`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the SEO data API priced?

Per call, no subscription. From $0.0300 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)

## Open-source tools on GitHub

- [Competitor teardown and bulk website traffic](https://github.com/data-x-api/seo-research-skills)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/seo/)
