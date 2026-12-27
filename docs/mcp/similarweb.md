# Similarweb MCP: site traffic and places to advertise, in your AI

With DataXAPI's MCP server, Claude, ChatGPT and Cursor look up Similarweb data directly: website traffic, audience and similar sites, 3 endpoints at $0.0020 a call, with no Similarweb subscription. Give the AI one site and it finds others like it, checks the traffic of each and picks the ones worth advertising on or working with.

Updated 2026-12-24

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

## A real question: AllTrails is too expensive. Where else can hiking gear advertise?

`similarweb.sites.related` named 20 similar sites; then one `similarweb.sites.metrics` call for three of them and for AllTrails itself, $0.0100 in all:

| Site | Visits in November | Since September | Time on site | Direct | Top country |
| --- | --- | --- | --- | --- | --- |
| alltrails.com | 9.67 million | -43% | 2 min 39 s | 28% | US 63% |
| outdooractive.com | 2.12 million | -48% | 2 min 28 s | 34% | Germany 33% |
| gaiagps.com | 522,000 | -35% | 5 min 16 s | 63% | US 68% |
| wta.org | 364,000 | -67% | 2 min 3 s | 21% | US 92% |

**The answer: for a US audience, talk to gaiagps.com first.** 68% of its visits are from the US, a visit lasts 5 minutes 16 seconds, about twice AllTrails', and 63% are direct. wta.org is 92% US and suits a brand that sells only there. outdooractive.com is the largest, but its visitors are mainly in Germany and Italy, so keep it for Europe. One more thing a single month would hide: all four fell by 35% to 67% from September to November. When you agree a price, go by the latest month rather than a busier one.

The list of similar sites carries visits too, but only as a rough scale: it puts outdooractive.com at about 6.15 million, while its own lookup says 2.12 million for November. Pick from the list, then look each one up.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## What you can ask

| You ask | Endpoint | Price |
| --- | --- | --- |
| Find sites like alltrails.com, check the traffic and main countries of the top three, and pick one for reaching hikers in the US. | `similarweb.sites.related`, `similarweb.sites.metrics` | $0.0080 |
| Are these 10 sites up or down over the last three months? Put it in a table. | `similarweb.sites.metrics` | $0.0200 |
| How old are figma.com's visitors, and what else are they interested in? | `similarweb.sites.audience.get` | $0.0020 |
| Compare my site with two rivals: who lives on search, and who on direct visits? | `similarweb.sites.metrics` | $0.0060 |

## How it differs from Similarweb's own MCP server

Similarweb's own MCP server needs a subscription with API access (API-only, Business or Enterprise) and an API key from that account, and spends the same data credits as the API. DataXAPI is an independent service, not a Similarweb product: sign up yourself and pay for each site you look up. It suits people who shortlist sites before a campaign, check a rival now and then, or show traffic in a product of their own.

|  | Similarweb's own MCP | DataXAPI |
| --- | --- | --- |
| To start | A subscription with API access, and its API key | A key |
| How use is counted | Data credits, more for more complex questions | By the call, $0.0020 |
| Shortlisting 50 sites | Data credits | $0.10 |

Read on 2026-12-26 in the platform's own documents: [Similarweb developer docs: MCP](https://developers.similarweb.com/docs/similarweb-mcp)

## The 3 endpoints it can call

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/) | `similarweb.sites.metrics` | $0.0020 |
| [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/) | `similarweb.sites.related` | $0.0020 |
| [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/) | `similarweb.sites.audience.get` | $0.0020 |

## Questions

### How far back does the traffic go?

Each lookup gives the last three months, month by month. For a longer line, have the AI look once a month and keep the figures.

### How does the audience come back?

The audience is ordered as a job: the AI submits it and then collects the result, $0.0020 each. Traffic and similar sites come back at once.

### Can I take the figures as exact?

They are Similarweb's estimates: right for seeing which site is larger and which is growing. Before you agree a price, ask the site for its own analytics.

## Read next

- [Similarweb API](https://dataxapi.com/apis/similarweb.md)
- [Website traffic checker (free)](https://dataxapi.com/tools/website-traffic-checker.md)
- [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api.md)
- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [SEO MCP](https://dataxapi.com/mcp/seo.md)
- [Ahrefs MCP](https://dataxapi.com/mcp/ahrefs.md)
- [Semrush MCP](https://dataxapi.com/mcp/semrush.md)

---

Generated from catalog revision 974cce55a7e1570e, price book 184. [Page](https://dataxapi.com/mcp/similarweb/)
