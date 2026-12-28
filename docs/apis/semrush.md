# Semrush API

DataXAPI sells Semrush data by the call, with no monthly fee: a site's Authority Score, organic and paid traffic, backlinks and top 10 keywords for $0.0080, and a keyword's volume, difficulty and cost per click, with up to 30 related keywords and 30 questions, for $0.0080.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Semrush domain overview | A website's domain, such as example.com · `GET /v1/semrush/domains/metrics` | Domain SEO overview | $0.0080/call |
| Semrush keyword research | The keyword asked about · `GET /v1/semrush/keywords/metrics` | Keyword metrics | $0.0080/call |

## The 2 endpoints for Semrush, and what each returns

- [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics.md): Look up a domain's Semrush overview in one call: Authority Score, organic and paid traffic and keywords, traffic value, backlinks, referring domains, AI visibility and its top 10 keywords.
- [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics.md): Get Semrush data on one keyword: monthly searches, difficulty, cost per click, ad competition and intent, with up to 30 related keywords and 30 questions, each with its volume and difficulty. It takes about 6 seconds: the quick way to look up one keyword.

## Endpoints

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics.md) | The keyword asked about · `GET /v1/semrush/keywords/metrics` | Keyword metrics | $0.0080/call |

### Domains (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics.md) | A website's domain, such as example.com · `GET /v1/semrush/domains/metrics` | Domain SEO overview | $0.0080/call |

## One real DataXAPI call: which keywords bring GitHub its US traffic

`semrush.domains.metrics` for `github.com`: an Authority Score of 100, about 17 million organic visits a month in the US from 6.2 million keywords, and only about 9,860 visits from ads that cost some $69,895. Of its top 10 keywords the first is its own name, `github`; the second is `siri commands`, one person's list of Siri commands that brings about 161,000 visits a month. That column shows which pages win a rival traffic you would not expect.

| Keyword | Position | Searches a month | Visits it brings | Difficulty |
| --- | --- | --- | --- | --- |
| github | 1 | 1,500,000 | 1,200,000 | 91 |
| siri commands | 1 | 1,220,000 | 161,040 | 42 |
| copilot | 4 | 2,740,000 | 120,560 | 100 |
| github copilot | 1 | 90,500 | 72,400 | 93 |

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## And one keyword: trail running shoes

`semrush.keywords.metrics` for this one: 49,500 searches a month in the US and a difficulty of 46. Among the related keywords in the same answer, `best trail running shoes` has 135,000 searches and a slightly lower difficulty, 43. Checking only the first keyword would have missed the larger one.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## Who Semrush's own API is for

Customers of the higher plans. The official documents say the SEO API needs SEO Classic Business, the SEO API subscription or Semrush One Advanced, and billable requests also spend API units; the pricing page lists Advanced at $549 when paid monthly. The keywords a site ranks for, the keyword gap between two sites, search competitors, backlink details and referring domains can all be looked up on DataXAPI by the call, with no subscription, by you or by an agent. DataXAPI is an independent service, not Semrush's own API.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| How you pay | One of the plans above or the API subscription, then API units | No monthly fee, by the call |
| Overviews of 100 sites | API units | $0.80 |
| 100 keywords with their related ones | API units | $0.80 |
| Every keyword a site ranks for, and history | Yes | The overview has the top 10; `seo.domains.ranked_keywords.list` gives the top 100 for $0.0650 |

Read on 2026-12-26 in the platform's own documents: [Semrush developer docs: API access](https://developer.semrush.com/api/v4/get-started/api-access/) · [Semrush pricing](https://www.semrush.com/pricing/)

## Good to know before you call

- **Fields it cannot give**: 1 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can I look up Semrush data without a Semrush account?

Yes. Sign up for DataXAPI and call the endpoints with one key; no Semrush account is needed.

### Which country are the figures for, and can I change it?

The United States unless you say otherwise. Set `region` to a country code such as `GB`, `DE` or `JP`: traffic and positions are for that country alone, while Authority Score and backlinks are worldwide.

### Can I look up a subdomain or one page?

Use the main domain. A subdomain gets only its authority and links, with search figures `null`; one page cannot be looked up.

### Semrush or Ahrefs?

To size up a rival in one call, the Semrush overview: paid traffic and the top 10 keywords are in it. To judge how many links a keyword takes, Ahrefs' `ahrefs.keywords.metrics`, $0.0080 a call. The two score differently, so do not compare across them.

### What Semrush data can I get through the API?

2 endpoints: keywords, domains. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Semrush API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/semrush/domains/metrics`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Semrush API priced?

Per call, no subscription. All 2 endpoints cost $0.0080 a call. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)

## Open-source tools on GitHub

- [Competitor teardown and bulk website traffic](https://github.com/data-x-api/seo-research-skills)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/semrush/)
