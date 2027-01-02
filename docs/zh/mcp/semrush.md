# Semrush MCP：在 AI 里看竞品的广告和自然流量

用 DataXAPI 的 MCP，Claude、ChatGPT、Cursor 能直接查 Semrush 数据，共 2 个接口：一个查网站的自然流量、广告流量和最多 10 个排名词，一个查关键词的搜索量、难度和相关词，每次 $0.0080，不用先买 Semrush 套餐。最适合让 AI 把几个竞品放在一起比。

更新于 2026-12-26

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

## 实例：四家项目管理软件，谁在花钱买流量？

四个网站各查一次 `semrush.domains.metrics`，都是 Semrush 对美国的估算，广告指 Google 搜索广告，合计 $0.0320：

| 网站 | 每月自然流量 | 每月广告流量 | 每月广告花费 | 投广告的词 |
| --- | --- | --- | --- | --- |
| asana.com | 629,734 | 762 | $3,537 | 71 |
| trello.com | 492,705 | 97 | $626 | 7 |
| clickup.com | 357,414 | 29,463 | $101,646 | 59 |
| monday.com | 273,101 | 38,402 | $192,779 | 310 |

**结论：Monday 和 ClickUp 在买，Asana 和 Trello 几乎不买。** Monday 每月广告约花 $19.3 万，换来 3.8 万次访问，它的自然流量也是四家里最少的。Asana 只花约 $3,500，自然流量却最多，而且不只靠品牌词：一篇讲 time blocking 的文章排在第 3，每月带来约 1.3 万次访问。想少花钱追上来，该学的是 Asana 的文章，不是 Monday 的广告。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 可以这样问

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 比较 asana.com、monday.com、clickup.com、trello.com 在美国的广告流量和自然流量，谁最靠买量？ | `semrush.domains.metrics` | $0.0320 |
| 看 notion.com 在德国的自然流量和带来流量最多的词，和美国比差在哪？ | `semrush.domains.metrics` | $0.0160 |
| 查 “project management software” 的难度，再从相关词里挑 5 个更容易的。 | `semrush.keywords.metrics` | $0.0080 |
| 把用户关于 “gantt chart” 常问的问题列出来，做成一篇文章的小标题。 | `semrush.keywords.metrics` | $0.0080 |

## 和 Semrush 官方 MCP 有什么不同

用 Semrush 官方 MCP 查 SEO 数据，要先有套餐：Semrush One 的 Starter、Pro+，或 SEO Classic 的 Pro、Guru，各含 5 万 API 单位，续订时重置；SEO Classic Business 和 Semrush One Advanced 要另买单位包，200 万起。DataXAPI 是独立服务，不是 Semrush 官方产品：没有订阅，查一个网站付一次钱。偶尔做一次竞品对比、想先看看 Semrush 的数据合不合用，或者把它放进自己的产品，按次更合适。

|  | Semrush 官方 MCP | DataXAPI |
| --- | --- | --- |
| 开始用要什么 | 上面几种套餐之一 | 一把 Key |
| 用量怎么算 | 扣 API 单位，续订时重置 | 按次，每次 $0.0080 |
| 比较 4 个竞品 | 用订阅里的单位 | $0.0320 |

读取于 2026-12-26，来自平台自己的文档：[Semrush MCP 页](https://www.semrush.com/mcp/) · [Semrush 开发者文档：MCP](https://developer.semrush.com/api/v4/semrush-mcp/access/)

## 能调的 2 个接口

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics/) | `semrush.domains.metrics` | $0.0080 |
| [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics/) | `semrush.keywords.metrics` | $0.0080 |

## 常见问题

### 广告花费是真实账单吗？

是 Semrush 按投放的词、名次和点击价估出来的，只算 Google 搜索广告、只算你选的国家。用来比谁投得多很好用，别当成财务数字。

### 能换国家吗？

能。在问题里说“看德国的”，AI 会把 `region` 设成 `DE`。广告在哪些国家投得多，换几个国家各查一次就看得出来，每个国家 $0.0080。

### 总览里的词不够，要更多怎么办？

让 AI 接着用 `seo.domains.ranked_keywords.list`，一次最多 100 个词，带名次和搜索量，$0.0650。同一把 Key，不用另外接。

## 接着看

- [Semrush API](https://dataxapi.com/zh/apis/semrush.md)
- [网站流量查询（免费）](https://dataxapi.com/zh/tools/website-traffic-checker.md)
- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [Google 搜索结果 API 多少钱：5 家按每月 1 万次对比](https://dataxapi.com/zh/compare/google-serp-apis.md)
- [SEO MCP](https://dataxapi.com/zh/mcp/seo.md)
- [Ahrefs MCP](https://dataxapi.com/zh/mcp/ahrefs.md)
- [Similarweb MCP](https://dataxapi.com/zh/mcp/similarweb.md)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/mcp/semrush/)
