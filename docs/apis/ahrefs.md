# Ahrefs API

DataXAPI sells Ahrefs data by the call, with no annual plan: one keyword's difficulty and monthly searches for $0.0080, a site's domain rating (DR) and organic traffic for $0.0075, 20 backlinks for $0.0150, up to 40 related keywords for $0.0055.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Ahrefs domain rating and organic traffic | A website's domain, such as example.com · `GET /v1/ahrefs/domains/metrics` | Domain rating and traffic | $0.0075/call |
| Ahrefs backlinks of a domain | A website's domain, such as example.com · `GET /v1/ahrefs/domains/backlinks/list` | Backlink list | $0.0150/call |
| Ahrefs keyword ideas and difficulty bands | The keyword asked about + Country or region code · `GET /v1/ahrefs/keywords/related` | Keyword idea list | $0.0055/call |
| Ahrefs keyword difficulty and volume | The keyword asked about · `GET /v1/ahrefs/keywords/metrics` | Keyword metrics | $0.0080/call |

## The 4 endpoints for Ahrefs, and what each returns

- [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics.md): Look up a domain's Ahrefs data in one call: rating (DR), monthly organic traffic, traffic value, backlinks and referring domains. For a small site with no traffic here, semrush.domains.metrics gives its organic traffic.
- [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list.md): List the links Ahrefs knows to point to a domain: source page, target page, title, anchor text and the source's domain rating.
- [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related.md): Enter a keyword and country and get Ahrefs related keywords and the questions people ask, each with a volume range and a difficulty band, up to 40 a call. For one keyword's exact volume and score, use ahrefs.keywords.metrics.
- [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics.md): Get Ahrefs' exact figures for the one keyword you enter: difficulty (0 to 100), monthly searches, cost per click and how many linking websites the top 10 takes. For related keywords, use ahrefs.keywords.related. It takes 12 to 29 seconds; for search volume alone, semrush.keywords.metrics is quicker.

## Endpoints

### Keywords (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics.md) | The keyword asked about · `GET /v1/ahrefs/keywords/metrics` | Keyword metrics | $0.0080/call |
| [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related.md) | The keyword asked about + Country or region code · `GET /v1/ahrefs/keywords/related` | Keyword idea list | $0.0055/call |

### Domains (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list.md) | A website's domain, such as example.com · `GET /v1/ahrefs/domains/backlinks/list` | Backlink list | $0.0150/call |
| [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics.md) | A website's domain, such as example.com · `GET /v1/ahrefs/domains/metrics` | Domain rating and traffic | $0.0075/call |

## One real DataXAPI call: how hard “seo tools” is to rank for

`ahrefs.keywords.metrics` for `seo tools` in the US: 300,000 searches a month, a difficulty of 79 out of 100, $5.06 a click, and about 329 linking websites to reach the top 10. That last figure tells a new site to start with a longer keyword.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## Four kinds of Ahrefs data, and the endpoint for each

The two keyword endpoints do different jobs. With a keyword in hand and exact figures wanted, use `ahrefs.keywords.metrics`. Still looking for keywords, use `ahrefs.keywords.related`: its volumes are ranges and its difficulty a band, such as Easy, Medium or Hard. The table holds real answers: the first row from December 26, the rest from December 18.

| What you want | Endpoint and price a call | Looked up | Returned |
| --- | --- | --- | --- |
| Exact difficulty and volume of one keyword | [Ahrefs keyword difficulty and volume](/apis/ahrefs/keywords/metrics/), $0.0080 | seo tools | Difficulty 79, 300,000 searches a month |
| More keywords from one | [Ahrefs keyword ideas](/apis/ahrefs/keywords/related/), $0.0055 | coffee | 40 keywords, such as coffee near me: over a million searches, Easy |
| A site's rating and organic traffic | [Ahrefs domain rating and organic traffic](/apis/ahrefs/domains/metrics/), $0.0075 | github.com | DR 97, 39 million organic visits a month, 2.77 million referring domains |
| Who links to a site | [Ahrefs backlinks of a domain](/apis/ahrefs/domains/backlinks/list/), $0.0150 | github.com | 20 backlinks with anchor text and the source's DR |

Recorded on 2026-12-18. Prices and results change; run it again for today's.

## Who Ahrefs' own API is for

Teams that subscribe to Ahrefs. Its pricing page lists API and MCP access in Lite at $129 a month, Standard at $249 and Advanced at $449. The official API spends units: at least 50 for each billable request, and more with more rows and fields. Backlink details, referring domains, the keywords a site ranks for and the keyword gap between two sites can all be looked up on DataXAPI by the call, with no subscription, by you or by an AI. DataXAPI is an independent service, not Ahrefs' own API.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| How you pay | A subscription from $129 a month, then units | No monthly fee, by the call |
| Difficulty of 100 keywords | From the plan's units | $0.80 |
| DR and traffic of 100 sites | From the plan's units | $0.75 |
| The full backlink index and history | Yes | No: 20 backlinks a site |

Read on 2026-12-26 in the platform's own documents: [Ahrefs pricing](https://ahrefs.com/pricing) · [Ahrefs API docs: limits and consumption](https://docs.ahrefs.com/api/docs/limits-consumption)

## Good to know before you call

- **Page sizes**: A list returns 20 to 40 items a page, depending on the endpoint. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 2 of the 4 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can I look up Ahrefs data without an Ahrefs account?

Yes. Sign up for DataXAPI and call the endpoints with one key: no Ahrefs account and no monthly fee.

### Can one call check many keywords?

One keyword a call, $0.0080 each: 100 keywords take 100 calls, $0.80 in all, and calls can run side by side. For the volumes of a batch, without difficulty, `google_search.keywords.volume.get` takes up to 1,000 at once for $0.162.

### Why does Ahrefs' difficulty differ from Semrush's?

Each company works it out its own way, so the two scores for one keyword are not comparable. Pick one and compare keywords within it. Ahrefs also says about how many websites need to link to you to reach the top 10.

### Can Claude or ChatGPT look up Ahrefs data directly?

Yes. With DataXAPI's MCP server connected, say “check the Ahrefs difficulty and volume of these 10 keywords and pick those under 30”; it makes the calls itself, $0.0800 in all.

### What Ahrefs data can I get through the API?

4 endpoints: keywords, domains. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Ahrefs API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/ahrefs/domains/metrics`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Ahrefs API priced?

Per call, no subscription. From $0.0055 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Google search volume vs AI prompt volume for one keyword](https://dataxapi.com/answers/google-search-volume-vs-ai-prompt-volume.md)
- [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api.md)

## Open-source tools on GitHub

- [Competitor teardown and bulk website traffic](https://github.com/data-x-api/seo-research-skills)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/ahrefs/)
