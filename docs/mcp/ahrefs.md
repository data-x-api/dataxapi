# Ahrefs MCP: keyword difficulty and backlinks in your AI

With DataXAPI's MCP server, Claude, ChatGPT and Cursor look up Ahrefs data directly: keyword difficulty and volume, domain rating, backlinks and related keywords, 4 endpoints from $0.0055 a call, with no Ahrefs plan. Hand the AI a list of candidate keywords and it checks each one and tells you where to start.

Updated 2026-12-26

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

## A real question: a new coffee blog has 5 topics. Which one first?

One `ahrefs.keywords.metrics` call for each of the 5, US figures, $0.0400 in all:

| Keyword | Searches a month | Difficulty | Linking sites for the top 10 | Order |
| --- | --- | --- | --- | --- |
| pour over coffee | 37,000 | 5 | 6 | First |
| coffee to water ratio | 6,400 | 3 | 4 | Second |
| aeropress recipe | 2,000 | 4 | 5 | Third |
| best coffee grinder | 52,000 | 22 | 24 | Once the others rank |
| how to make cold brew | Not returned | 25 | 29 | Check the volume first |

**The answer: “pour over coffee” first.** It has 37,000 searches a month at a difficulty of only 5, and about 6 linking sites give it a chance at the top 10. “coffee to water ratio” is easier still but far fewer people search for it: a good second article that links back to the first. “best coffee grinder” has the most searches and needs about 24 sites, so it waits until the first two rank. Going by volume alone would have started with the grinder, the second hardest here.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## What you can ask

| You ask | Endpoint | Price |
| --- | --- | --- |
| Check the Ahrefs difficulty and volume of these 5 and rank them for a new site: pour over coffee, coffee to water ratio, aeropress recipe, best coffee grinder, how to make cold brew. | `ahrefs.keywords.metrics` | $0.0400 |
| Expand “cold brew” into related keywords and keep the Easy ones. | `ahrefs.keywords.related` | $0.0055 |
| Compare the DR and referring domains of these three sites. Whose links are strongest? | `ahrefs.domains.metrics` | $0.0225 |
| List 20 of example.com's backlinks by the source's DR and pick 5 I could get too. | `ahrefs.domains.backlinks.list` | $0.0150 |

## How it differs from Ahrefs' own MCP server

Ahrefs' own MCP server comes with its paid plans, from Lite up; the plan sets how many rows a request returns and how many API units a month has, 100 rows and 200,000 units on Lite. DataXAPI is an independent service, not an Ahrefs product: no plan, paid by the call, and the same key reads Semrush, Similarweb and Google results. For a few dozen to a few hundred lookups a month, or lookups inside your own product, paying by the call fits better.

|  | Ahrefs' own MCP | DataXAPI |
| --- | --- | --- |
| To start | Lite or higher, from $129 a month | A key |
| How use is counted | The plan's API units | By the call, from $0.0055 |
| Difficulty of 100 keywords | From the plan's units | $0.80 |
| What else it reads | The Ahrefs projects and tools in your account | Semrush, Similarweb, Google, social and shopping data |

Read on 2026-12-26 in the platform's own documents: [Ahrefs MCP](https://ahrefs.com/mcp) · [Ahrefs MCP docs](https://docs.ahrefs.com/mcp/docs/introduction) · [Ahrefs pricing](https://ahrefs.com/pricing)

## The 4 endpoints it can call

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/) | `ahrefs.domains.metrics` | $0.0075 |
| [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/) | `ahrefs.domains.backlinks.list` | $0.0150 |
| [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/) | `ahrefs.keywords.related` | $0.0055 |
| [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/) | `ahrefs.keywords.metrics` | $0.0080 |

## Questions

### How many keywords can the AI check at once?

One keyword a call; the AI runs them one after another or side by side. Twenty keywords are 20 calls, $0.16. For a long list, start with `seo.keywords.metrics.list`, volume and difficulty for up to 100 at $0.0450, and check only your shortlist in Ahrefs.

### Why does a keyword come back without a volume?

Some keywords return a difficulty and a `null` volume, as “how to make cold brew” does above. It means the figure was not there, not that nobody searches; look it up again in Google keyword volume.

### Can it read the Ahrefs projects of my own site?

It looks up public data by domain or keyword, so any site works, your own included, by its domain.

## Read next

- [Ahrefs API](https://dataxapi.com/apis/ahrefs.md)
- [Website traffic checker (free)](https://dataxapi.com/tools/website-traffic-checker.md)
- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Google search volume vs AI prompt volume for one keyword](https://dataxapi.com/answers/google-search-volume-vs-ai-prompt-volume.md)
- [SEO MCP](https://dataxapi.com/mcp/seo.md)
- [Semrush MCP](https://dataxapi.com/mcp/semrush.md)
- [Similarweb MCP](https://dataxapi.com/mcp/similarweb.md)

---

Generated from catalog revision 25282316053e765a, price book 196. [Page](https://dataxapi.com/mcp/ahrefs/)
