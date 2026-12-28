# Semrush MCP: rivals' paid and organic traffic in your AI

With DataXAPI's MCP server, Claude, ChatGPT and Cursor look up Semrush data directly through 2 endpoints: one for a site's organic traffic, paid traffic and up to 10 top keywords, one for a keyword's volume, difficulty and related terms, at $0.0080 a call and with no Semrush plan. It is at its best when the AI sets several rivals side by side.

Updated 2026-12-26

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

## A real question: of four project management tools, who pays for traffic?

One `semrush.domains.metrics` call for each of the four sites. The figures are Semrush's estimates for the US, and ads means Google search ads: $0.0320 in all:

| Site | Organic visits a month | Paid visits a month | Ad spend a month | Keywords advertised on |
| --- | --- | --- | --- | --- |
| asana.com | 629,734 | 762 | $3,537 | 71 |
| trello.com | 492,705 | 97 | $626 | 7 |
| clickup.com | 357,414 | 29,463 | $101,646 | 59 |
| monday.com | 273,101 | 38,402 | $192,779 | 310 |

**The answer: Monday and ClickUp buy, Asana and Trello barely do.** Monday spends about $193,000 a month on ads for 38,400 visits, and has the least organic traffic of the four. Asana spends about $3,500 and has the most, and not from its name alone: one article on time blocking ranks third and brings about 12,900 visits a month. To catch up on a small budget, study Asana's articles rather than Monday's ads.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## What you can ask

| You ask | Endpoint | Price |
| --- | --- | --- |
| Compare the US paid and organic traffic of asana.com, monday.com, clickup.com and trello.com. Who leans on ads the most? | `semrush.domains.metrics` | $0.0320 |
| Look at notion.com's organic traffic and biggest keywords in Germany. How does it differ from the US? | `semrush.domains.metrics` | $0.0160 |
| Check the difficulty of “project management software”, then pick 5 easier ones from its related keywords. | `semrush.keywords.metrics` | $0.0080 |
| List the questions people ask about “gantt chart” and turn them into the headings of an article. | `semrush.keywords.metrics` | $0.0080 |

## How it differs from Semrush's own MCP server

For SEO data, Semrush's own MCP server needs a plan: Semrush One Starter or Pro+, or SEO Classic Pro or Guru, each with 50,000 API units that refresh on renewal. SEO Classic Business and Semrush One Advanced buy a separate package of units, from 2 million. DataXAPI is an independent service, not a Semrush product: no subscription, one payment for each site looked up. It fits a comparison now and then, a first look at whether Semrush's data suits you, or a lookup inside your own product.

|  | Semrush's own MCP | DataXAPI |
| --- | --- | --- |
| To start | One of those plans | A key |
| How use is counted | API units, refreshed on renewal | By the call, $0.0080 |
| Comparing 4 rivals | From the subscription's units | $0.0320 |

Read on 2026-12-26 in the platform's own documents: [Semrush MCP](https://www.semrush.com/mcp/) · [Semrush developer docs: MCP](https://developer.semrush.com/api/v4/semrush-mcp/access/)

## The 2 endpoints it can call

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/) | `semrush.domains.metrics` | $0.0080 |
| [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/) | `semrush.keywords.metrics` | $0.0080 |

## Questions

### Is the ad spend what they really paid?

It is Semrush's estimate from the keywords, positions and click prices of their ads, for Google search ads in the country you chose. It is good for seeing who spends more, not for their books.

### Can I choose another country?

Yes. Say “in Germany” and the AI sets `region` to `DE`. To see where a rival advertises most, look at a few countries, $0.0080 each.

### The overview's keywords are not enough. What then?

Have the AI go on to `seo.domains.ranked_keywords.list`: up to 100 keywords with positions and volumes for $0.0650, on the same key.

## Read next

- [Semrush API](https://dataxapi.com/apis/semrush.md)
- [Website traffic checker (free)](https://dataxapi.com/tools/website-traffic-checker.md)
- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Google SERP API pricing: 5 services compared](https://dataxapi.com/compare/google-serp-apis.md)
- [SEO MCP](https://dataxapi.com/mcp/seo.md)
- [Ahrefs MCP](https://dataxapi.com/mcp/ahrefs.md)
- [Similarweb MCP](https://dataxapi.com/mcp/similarweb.md)

---

Generated from catalog revision 1c94505808e40aac, price book 190. [Page](https://dataxapi.com/mcp/semrush/)
