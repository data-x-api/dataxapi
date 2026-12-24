# SEO data API

DataXAPI looks up a domain's rating (DR), organic traffic, backlinks and referring domains for $0.0075, the top 100 keywords it ranks for at $0.0650, and keyword ideas with difficulty for $0.0055. No monthly fee.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Domain rating and organic traffic | A website's domain, such as example.com · `GET /v1/seo/domains/metrics` | Domain rating and traffic | $0.0075/call |
| Backlinks of a domain | A website's domain, such as example.com · `GET /v1/seo/domains/backlinks/list` | Backlink list | $0.0150/call |
| Keywords a site ranks for | A website's domain, such as example.com · `GET /v1/seo/domains/ranked_keywords/list` | Ranked organic keyword list | $0.0650/call |
| Keyword ideas and difficulty | The keyword asked about + Country or region code · `GET /v1/seo/keywords/related` | Keyword idea list | $0.0055/call |

Also known as: SEO 数据

## The 4 endpoints for SEO data, and what each returns

- [Domain rating and organic traffic](https://dataxapi.com/apis/seo/domains/metrics.md): Look up a domain's rating (DR), monthly organic traffic, traffic value, backlinks and referring domains in one call.
- [Backlinks of a domain](https://dataxapi.com/apis/seo/domains/backlinks/list.md): List the links pointing to a domain: source page, target page, title, anchor text and the source's domain rating.
- [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md): List the keywords a domain ranks for on Google, in the US or another country: position, monthly volume, difficulty and landing page, up to 100 a page.
- [Keyword ideas and difficulty](https://dataxapi.com/apis/seo/keywords/related.md): Enter a keyword and country and get related keywords and the questions people ask, each with a volume range and difficulty, up to 40 a call.

## Endpoints

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Keyword ideas and difficulty](https://dataxapi.com/apis/seo/keywords/related.md) | The keyword asked about + Country or region code · `GET /v1/seo/keywords/related` | Keyword idea list | $0.0055/call |

### Domains (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Backlinks of a domain](https://dataxapi.com/apis/seo/domains/backlinks/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/backlinks/list` | Backlink list | $0.0150/call |
| [Domain rating and organic traffic](https://dataxapi.com/apis/seo/domains/metrics.md) | A website's domain, such as example.com · `GET /v1/seo/domains/metrics` | Domain rating and traffic | $0.0075/call |
| [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/ranked_keywords/list` | Ranked organic keyword list | $0.0650/call |

## One real DataXAPI call: what GitHub's organic traffic is worth

`seo.domains.metrics` for `github.com`: a rating of 97, about 39 million organic visits a month, 5.3 billion backlinks from 2.77 million domains, and traffic that would cost about $25.9 million a month as ads.

| Lookup | Site | Returned |
| --- | --- | --- |
| `seo.domains.metrics` | github.com | Rating 97, 39 million organic visits a month |
| `similarweb.sites.metrics`, $0.0020 a call | python.org | 10.4 million visits, 50% from organic search, 138 seconds a visit |

Recorded on 2026-12-18. Prices and results change; run it again for today's.

## Paying by the call instead of a full SEO suite

For a few dozen domains now and then, one audit for a client, or an agent that looks figures up by itself, paying by the call is enough, and you do not pay a month for a few lookups.

Read on 2026-12-22 in the platform's own documents: [Moz API pricing (a pay-by-volume reference)](https://moz.com/products/api/pricing)

## Good to know before you call

- **Page sizes**: A list returns 20 to 100 items a page, depending on the endpoint. 1 of the 3 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: All 4 endpoints fill every field of the object they return.

## Questions

### Can I ask for this in Claude or Cursor?

Yes. With DataXAPI's MCP server connected, say “look up example.com's rating, backlinks and top 100 keywords, and tell me which I could rank for”; it calls these endpoints itself, $0.0875 in all.

### What SEO data data can I get through the API?

4 endpoints: keywords, domains. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the SEO data API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/seo/domains/metrics`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the SEO data API priced?

Per call, no subscription. From $0.0055 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Google search volume vs AI prompt volume for one keyword](https://dataxapi.com/answers/google-search-volume-vs-ai-prompt-volume.md)
- [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-24 22:54 UTC. Catalog revision 2ab257e9aaf88344. [HTML version](https://dataxapi.com/apis/seo/)
