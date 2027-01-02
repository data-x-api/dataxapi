# SEO MCP: your AI looks up rivals and picks keywords

DataXAPI's SEO MCP server puts Ahrefs, Semrush, Similarweb and Google data in Claude, ChatGPT and Cursor: 29 endpoints, from $0.0009 a call, with no subscription to any of them. Ask one question, and the AI decides whether to look at traffic, keywords or rankings, and in what order.

Updated 2026-12-26

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

## A real question: starting a pomodoro timer site, which keyword comes first?

The rival is pomofocus.io. Traffic first, then keywords, then the rankings: five steps, 7 calls, $0.0429 in all:

| Step | Looked up | Returned |
| --- | --- | --- |
| 1 | `similarweb.sites.metrics`: pomofocus.io | 7.15 million visits in November, 64% direct, 29% from organic search |
| 2 | `semrush.domains.metrics`: pomofocus.io | About 106,000 organic visits in the US, 59,200 of them from “pomodoro timer” alone |
| 3 | `semrush.keywords.metrics`: pomodoro timer | 30 related keywords, among them “aesthetic pomodoro timer” with about 590 searches a month in the US |
| 4 | `ahrefs.keywords.metrics`: pomodoro timer | 72,000 searches a month, difficulty 86, about 524 linking sites needed |
| 4 | `ahrefs.keywords.metrics`: pomodoro technique | 51,000 searches, difficulty 89, about 681 sites |
| 4 | `ahrefs.keywords.metrics`: aesthetic pomodoro timer | Difficulty 45, about 68 sites |
| 5 | `google_search.results.search`: pomodoro timer online | First is pomofocus.io; third is studywithme.io's aesthetic pomodoro timer page |

**The answer: do not start with “pomodoro timer”.** It would take about 524 linking sites to have a chance at the top 10. And 64% of the rival's visits are direct, not from search, so copying its keywords would not bring them. A narrower keyword is the realistic start. “aesthetic pomodoro timer” has a difficulty of 45 and needs about 68 sites, and a page built around that style already ranks third for “pomodoro timer online”. It has about 590 searches a month in the US: small, but a first page you can win, before widening to “online” and “app”.

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## What you can ask

| You ask | Endpoint | Price |
| --- | --- | --- |
| Look up pomofocus.io's traffic and keywords, expand its biggest one, check the Ahrefs difficulty of three, tell me which to write about first, and spend no more than $0.05 in all. | `similarweb.sites.metrics`, `semrush.domains.metrics`, `semrush.keywords.metrics`, `ahrefs.keywords.metrics` | $0.0420 |
| See who is on Google's first page in the US for “pomodoro timer online”, and what kind of page each is. | `google_search.results.search` | $0.0009 |
| Check the volume and difficulty of these 100 keywords and keep those with over 1,000 searches and a difficulty under 30. | `seo.keywords.metrics.list` | $0.0450 |
| Find the keywords example.com and my own site rank for, and list those it has and I do not. | `seo.domains.ranked_keywords.list` | $0.13 |

## How it differs from Ahrefs', Semrush's and Similarweb's own MCP servers

All three run their own MCP servers, and each needs a subscription and spends that plan's allowance. DataXAPI is an independent service, not an official product of any of them: one address and one key for all, paid by the call. It suits people who look things up now and then, whose question crosses several sources, or who build the lookups into their own product.

|  | What you need first | How use is counted |
| --- | --- | --- |
| Ahrefs' own MCP | A paid plan, Lite or higher | The plan's monthly API units, 200,000 on Lite |
| Semrush's own MCP | For SEO data, a Semrush One or SEO Classic plan | Starter, Pro+, Pro and Guru include 50,000 API units; the two higher plans buy a package |
| Similarweb's own MCP | A subscription with API access: API-only, Business or Enterprise | The same data credits as the API |
| DataXAPI | One key, no subscription | By the call, from $0.0009 |

Read on 2026-12-26 in the platform's own documents: [Ahrefs MCP](https://ahrefs.com/mcp) · [Semrush MCP](https://developer.semrush.com/api/v4/semrush-mcp/access/) · [Similarweb MCP](https://developers.similarweb.com/docs/similarweb-mcp)

## The 29 endpoints it can call

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/) | `google_search.keywords.related` | $0.0009 |
| [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/) | `google_search.keywords.history` | $0.0040 |
| [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/) | `similarweb.sites.metrics` | $0.0020 |
| [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/) | `ahrefs.domains.metrics` | $0.0075 |
| [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/) | `ahrefs.domains.backlinks.list` | $0.0150 |
| [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/) | `seo.domains.ranked_keywords.list` | $0.0650 |
| [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/) | `ahrefs.keywords.related` | $0.0055 |
| [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/) | `seo.keywords.metrics.list` | $0.0450 |
| [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/) | `seo.keywords.suggestions.list` | $0.0450 |
| [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/) | `seo.domains.pages.list` | $0.0450 |
| [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/) | `seo.backlinks.list` | $0.0500 |
| [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/) | `seo.domains.competitors.list` | $0.0300 |
| [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/) | `seo.domains.keyword_gap.list` | $0.0350 |
| [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/) | `seo.domains.referring_domains.list` | $0.0400 |
| [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/) | `seo.domains.anchors.list` | $0.0400 |
| [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/) | `web.pages.audit.get` | $0.0010 |
| [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/) | `web.pages.speed.get` | $0.0100 |
| [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/) | `baidu.keywords.index.get` | $0.0650 |
| [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/) | `google_search.keywords.comparison.list` | $0.0040 |
| [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/) | `google_search.keywords.regions.list` | $0.0040 |
| [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/) | `ai_search.keywords.volume.get` | $0.0180 + $0.00018/keyword |
| [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/) | `google_search.keywords.volume.get` | $0.162 |
| [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/) | `google_search.keywords.trending.list` | $0.0040 |
| [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/) | `google_search.keywords.rising.list` | $0.0040 |
| [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/) | `similarweb.sites.related` | $0.0020 |
| [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/) | `similarweb.sites.audience.get` | $0.0020 |
| [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/) | `ahrefs.keywords.metrics` | $0.0080 |
| [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/) | `semrush.domains.metrics` | $0.0080 |
| [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/) | `semrush.keywords.metrics` | $0.0080 |

## Questions

### What does looking into one rival cost?

The example above is $0.0429. Its top 100 ranked keywords add $0.0650.

### The sources disagree. Which one do I trust?

They measure different things: Similarweb counts visits from every channel, Semrush and Ahrefs traffic from search, and each scores difficulty its own way. Have the AI compare within one source, not across two.

### Can I cap what the AI spends?

Yes. Set a daily or monthly limit on the key, and calls stop there. Say “no more than $0.05 in all” in the question and the AI plans its calls around it; a `max_price` on a call also stops that one call if it would cost more.

## Read next

- [SEO data API](https://dataxapi.com/apis/seo.md)
- [Website traffic checker (free)](https://dataxapi.com/tools/website-traffic-checker.md)
- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api.md)
- [Google SERP API pricing: 5 services compared](https://dataxapi.com/compare/google-serp-apis.md)
- [Ahrefs MCP](https://dataxapi.com/mcp/ahrefs.md)
- [Semrush MCP](https://dataxapi.com/mcp/semrush.md)
- [Similarweb MCP](https://dataxapi.com/mcp/similarweb.md)

---

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/mcp/seo/)
