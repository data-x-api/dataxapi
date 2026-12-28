# Similarweb API

DataXAPI looks up Similarweb data by domain, by the call and with no monthly fee: monthly visits, rank, time on site and traffic channels for $0.0020, visitors' gender, age and interests for $0.0020, and up to 20 similar sites for $0.0020.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Similarweb website audience demographics | A website's domain, such as example.com · `POST /v1/similarweb/sites/audience/get` | Website audience | $0.0020/call |
| Similarweb website traffic | A website's domain, such as example.com · `GET /v1/similarweb/sites/metrics` | Estimated site visits | $0.0020/call |
| Similarweb similar sites | A website's domain, such as example.com · `GET /v1/similarweb/sites/related` | Similar website list | $0.0020/call |

## The 3 endpoints for Similarweb, and what each returns

- [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics.md): Look up a website's monthly visits, three-month trend, top countries, global rank, bounce rate and visit time by domain, with search, social and AI channel shares.
- [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related.md): Find the websites most like a given one by domain, up to 20 a call, most similar first: domain, similarity, category, rank in its main country, rough visits and description.
- [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get.md): Look up who visits a website by domain: gender and age split, and the sites, topics and categories they like. Submit, then fetch the result by ID: usually 40 to 60 seconds, at times 90.

## Endpoints

### Websites (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get.md) | A website's domain, such as example.com · `POST /v1/similarweb/sites/audience/get` | Website audience | $0.0020/call |
| [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics.md) | A website's domain, such as example.com · `GET /v1/similarweb/sites/metrics` | Estimated site visits | $0.0020/call |
| [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related.md) | A website's domain, such as example.com · `GET /v1/similarweb/sites/related` | Similar website list | $0.0020/call |

## Three real DataXAPI calls: where python.org's traffic comes from, and who visits

In November 2026 `python.org` had about 10.4 million visits, half from organic search and 33% direct. 66% of its visitors are men, and the largest age group is 25 to 34, at 31%; they also visit GitHub, Stack Overflow and PyPI. The site most like it is w3schools.com, then geeksforgeeks.org. One call to each of the three, $0.0060 in all, is enough to judge whether a site is worth advertising on or measuring yourself against.

| Endpoint | A call | Returned for python.org |
| --- | --- | --- |
| `similarweb.sites.metrics` | $0.0020 | 10.4 million visits, global rank 5,762, 2.8 pages and 138 seconds a visit |
| `similarweb.sites.audience.get` | $0.0020 | 66% men, 34% women, 58% aged 18 to 34 |
| `similarweb.sites.related` | $0.0020 | 20 similar sites, most similar first, with category and rough visits |

Recorded on 2026-12-24. Prices and results change; run it again for today's.

## Who Similarweb's own API is for

Companies with a Similarweb contract. Its documents describe the API as an add-on to a subscription, arranged with an account manager; an API-only package also starts with contacting them, and the documents give no price. How big a site is, where its traffic comes from, who visits and which sites are like it can all be looked up on DataXAPI by the call, with no contract; so can its backlinks, referring domains, ranked keywords and the gap with another site. DataXAPI is an independent service, not Similarweb's own API.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| How to start | Through an account manager or sales | Sign up and call it at once |
| Traffic of 100 sites | By contract | $0.20 |
| How far back | Up to 37 months | The last three months, in every lookup |

Read on 2026-12-26 in the platform's own documents: [Similarweb developer docs: Web Traffic API](https://developers.similarweb.com/docs/similarweb-web-traffic-api) · [Similarweb pricing](https://www.similarweb.com/packages/marketing/)

## Good to know before you call

- **Page sizes**: A list returns 20 items a page. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: All 3 endpoints fill every field of the object they return.

## Questions

### Can I look up Similarweb data without an account there?

Yes. Sign up for DataXAPI and call the endpoints with one key; no Similarweb account is needed.

### How exact are the figures?

They are Similarweb's estimates for the whole site, and `snapshot` says for which month. Use them to compare sites and see the trend, not as a site's own analytics.

### Does it cover small sites?

A site with very little traffic may have no figures and come back as not found. Some have visits but no gender or age, and those fields are `null`.

### How does this differ from Ahrefs' or Semrush's traffic?

Similarweb estimates visits from every channel, direct, social and referrals included; the Ahrefs and Semrush figures here are of traffic from search. Use the first for how big a site is, the others for how well its SEO does.

### What Similarweb data can I get through the API?

3 endpoints: sites. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Similarweb API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/similarweb/sites/metrics`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Similarweb API priced?

Per call, no subscription. All 3 endpoints cost $0.0020 a call. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api.md)

## Open-source tools on GitHub

- [Competitor teardown and bulk website traffic](https://github.com/data-x-api/seo-research-skills)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/similarweb/)
