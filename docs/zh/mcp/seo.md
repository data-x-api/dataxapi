# SEO MCP：让 AI 自己查竞品、挑关键词

DataXAPI 的 SEO MCP 把 Ahrefs、Semrush、Similarweb 和 Google 的数据接进 Claude、ChatGPT、Cursor，共 29 个接口，每次 $0.0009 起，按次付，不用分别订阅。你问一个问题，AI 自己决定先查流量、再查关键词，还是直接看排名。

更新于 2026-12-26

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

## 实例：做番茄钟网站，该先写哪个词？

对手是 pomofocus.io。先看流量，再看词，最后看排名：五步，7 次调用，合计 $0.0429：

| 第几步 | 查什么 | 返回 |
| --- | --- | --- |
| 1 | `similarweb.sites.metrics`：pomofocus.io | 11 月访问 715 万次，64% 直接打开，29% 来自自然搜索 |
| 2 | `semrush.domains.metrics`：pomofocus.io | 美国自然流量约 10.6 万，其中 5.9 万来自 pomodoro timer 一个词 |
| 3 | `semrush.keywords.metrics`：pomodoro timer | 30 个相关词，其中 aesthetic pomodoro timer 在美国每月约 590 次搜索 |
| 4 | `ahrefs.keywords.metrics`：pomodoro timer | 月搜索 72,000，难度 86，约需 524 个网站链接 |
| 4 | `ahrefs.keywords.metrics`：pomodoro technique | 月搜索 51,000，难度 89，约需 681 个 |
| 4 | `ahrefs.keywords.metrics`：aesthetic pomodoro timer | 难度 45，约需 68 个 |
| 5 | `google_search.results.search`：pomodoro timer online | 第 1 名 pomofocus.io，第 3 名是 studywithme.io 的 aesthetic pomodoro timer 页 |

**结论：别从 pomodoro timer 开始。** 这个词要约 524 个网站链接你，才可能进前 10。而且对手 64% 的访问不经过搜索、直接打开，抄它的关键词拿不到这部分。更现实的是带风格的窄词：aesthetic pomodoro timer 难度 45，约要 68 个网站；一个专做这种风格的页面，已经在 pomodoro timer online 下排到第 3。它在美国每月约 590 次搜索，量不大，适合当第一个页面，再往 online、app 这些词扩。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 可以这样问

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 查 pomofocus.io 的流量和排名词，从最大的词扩展，挑 3 个查 Ahrefs 难度，告诉我该先写哪个，总共不超过 $0.05。 | `similarweb.sites.metrics`, `semrush.domains.metrics`, `semrush.keywords.metrics`, `ahrefs.keywords.metrics` | $0.0420 |
| 看 “pomodoro timer online” 在美国 Google 首页都是谁，各是什么类型的页面。 | `google_search.results.search` | $0.0009 |
| 查这 100 个词的搜索量和难度，挑出每月 1,000 次以上、难度 30 以下的。 | `seo.keywords.metrics.list` | $0.0450 |
| 查 example.com 和我的网站各靠哪些词拿流量，列出它有、我没有的。 | `seo.domains.ranked_keywords.list` | $0.13 |

## 和 Ahrefs、Semrush、Similarweb 自己的 MCP 有什么不同

三家都有官方 MCP，各自要先有订阅，用的是套餐里的额度。DataXAPI 是独立服务，不是任何一家的官方产品：一个地址、一把 Key 查几家，用一次付一次。适合偶尔查、一个问题要跨几家数据，或者把查询放进自己产品里的人。

|  | 要先有什么 | 怎么算用量 |
| --- | --- | --- |
| Ahrefs 官方 MCP | Lite 或以上付费套餐 | 套餐每月的 API 单位，Lite 是 20 万 |
| Semrush 官方 MCP | 查 SEO 数据要 Semrush One 或 SEO Classic 套餐 | Starter、Pro+、Pro、Guru 四档含 5 万 API 单位，更高的两档另买单位包 |
| Similarweb 官方 MCP | 带 API 的订阅：API-only、Business 或 Enterprise | 和 API 共用数据点数 |
| DataXAPI | 一把 Key，不用订阅 | 按次，每次 $0.0009 起 |

读取于 2026-12-26，来自平台自己的文档：[Ahrefs MCP](https://ahrefs.com/mcp) · [Semrush MCP](https://developer.semrush.com/api/v4/semrush-mcp/access/) · [Similarweb MCP](https://developers.similarweb.com/docs/similarweb-mcp)

## 能调的 29 个接口

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/) | `google_search.keywords.related` | $0.0009 |
| [Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/) | `google_search.keywords.history` | $0.0040 |
| [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/) | `similarweb.sites.metrics` | $0.0020 |
| [Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/) | `ahrefs.domains.metrics` | $0.0075 |
| [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/) | `ahrefs.domains.backlinks.list` | $0.0150 |
| [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list/) | `seo.domains.ranked_keywords.list` | $0.0650 |
| [Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/) | `ahrefs.keywords.related` | $0.0055 |
| [批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list/) | `seo.keywords.metrics.list` | $0.0450 |
| [长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list/) | `seo.keywords.suggestions.list` | $0.0450 |
| [网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list/) | `seo.domains.pages.list` | $0.0450 |
| [网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list/) | `seo.backlinks.list` | $0.0500 |
| [网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list/) | `seo.domains.competitors.list` | $0.0300 |
| [两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list/) | `seo.domains.keyword_gap.list` | $0.0350 |
| [网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list/) | `seo.domains.referring_domains.list` | $0.0400 |
| [网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list/) | `seo.domains.anchors.list` | $0.0400 |
| [网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get/) | `web.pages.audit.get` | $0.0010 |
| [网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get/) | `web.pages.speed.get` | $0.0100 |
| [百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get/) | `baidu.keywords.index.get` | $0.0650 |
| [Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/) | `google_search.keywords.comparison.list` | $0.0040 |
| [Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/) | `google_search.keywords.regions.list` | $0.0040 |
| [AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get/) | `ai_search.keywords.volume.get` | $0.0180 + $0.00018/词 |
| [Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/) | `google_search.keywords.volume.get` | $0.162 |
| [Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/) | `google_search.keywords.trending.list` | $0.0040 |
| [Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/) | `google_search.keywords.rising.list` | $0.0040 |
| [Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/) | `similarweb.sites.related` | $0.0020 |
| [Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/) | `similarweb.sites.audience.get` | $0.0020 |
| [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/) | `ahrefs.keywords.metrics` | $0.0080 |
| [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/) | `semrush.domains.metrics` | $0.0080 |
| [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/) | `semrush.keywords.metrics` | $0.0080 |

## 常见问题

### 一次竞品分析大概要花多少？

上面这个例子是 $0.0429。再加前 100 个排名词，多 $0.0650。

### 几家的数字对不上，听谁的？

它们量的东西不同：Similarweb 是所有渠道的访问，Semrush、Ahrefs 是搜索带来的流量，难度分也各算各的。让 AI 在同一家里比大小，别把两家的分数放在一起排。

### 能不能限制 AI 花多少？

能。给这把 Key 设每天或每月上限，到了就停。提问时再写一句“总共不超过 $0.05”，AI 会照着少查几次；每次调用还能带 `max_price`，单次超过这个价就不执行。

## 接着看

- [SEO 数据 API](https://dataxapi.com/zh/apis/seo.md)
- [网站流量查询（免费）](https://dataxapi.com/zh/tools/website-traffic-checker.md)
- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [查网站流量用什么 API？总访问量和自然搜索流量的区别](https://dataxapi.com/zh/answers/website-traffic-api.md)
- [Google 搜索结果 API 多少钱：5 家按每月 1 万次对比](https://dataxapi.com/zh/compare/google-serp-apis.md)
- [Ahrefs MCP](https://dataxapi.com/zh/mcp/ahrefs.md)
- [Semrush MCP](https://dataxapi.com/zh/mcp/semrush.md)
- [Similarweb MCP](https://dataxapi.com/zh/mcp/similarweb.md)

---

按目录修订号 d47997e3f68b38b0、价目版本 197生成。 [网页版](https://dataxapi.com/zh/mcp/seo/)
