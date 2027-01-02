# Ahrefs MCP：在 AI 里查关键词难度和外链

用 DataXAPI 的 MCP，Claude、ChatGPT、Cursor 能直接查 Ahrefs 数据：关键词难度和搜索量、域名权重、外链、相关词，共 4 个接口，每次 $0.0055 起，不用先买 Ahrefs 套餐。把一串候选词丢给 AI，它逐个查完，直接告诉你先写哪个。

更新于 2026-12-26

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

## 实例：新开的咖啡博客，5 个题目先写哪个？

5 个词各查一次 `ahrefs.keywords.metrics`，美国数据，合计 $0.0400：

| 词 | 月搜索量 | 难度 | 进前 10 约需多少网站链接 | 先后 |
| --- | --- | --- | --- | --- |
| pour over coffee | 37,000 | 5 | 6 | 第 1 篇 |
| coffee to water ratio | 6,400 | 3 | 4 | 第 2 篇 |
| aeropress recipe | 2,000 | 4 | 5 | 第 3 篇 |
| best coffee grinder | 52,000 | 22 | 24 | 有排名后再写 |
| how to make cold brew | 没有返回 | 25 | 29 | 先核搜索量 |

**结论：先写 pour over coffee。** 它每月搜索 37,000 次，难度只有 5，大约 6 个网站链接你就有机会进前 10。coffee to water ratio 更容易，但搜的人少得多，适合当第二篇，再从里面链回第一篇。best coffee grinder 搜索量最大，要约 24 个网站链接，等前两篇有了排名再写。只看搜索量会从 grinder 开始，那是这里头第二难的一个。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 可以这样问

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 查这 5 个词的 Ahrefs 难度和搜索量，按“新站先写哪个”排序：pour over coffee、coffee to water ratio、aeropress recipe、best coffee grinder、how to make cold brew。 | `ahrefs.keywords.metrics` | $0.0400 |
| 从 “cold brew” 扩展出相关词，挑难度是简单的。 | `ahrefs.keywords.related` | $0.0055 |
| 比较这三个网站的 DR 和引用域名数，谁的外链基础最强？ | `ahrefs.domains.metrics` | $0.0225 |
| 列出 example.com 的 20 条外链，按来源网站的 DR 排，挑 5 个我也可能拿到的。 | `ahrefs.domains.backlinks.list` | $0.0150 |

## 和 Ahrefs 官方 MCP 有什么不同

Ahrefs 官方 MCP 包含在付费套餐里，从 Lite 起；每次最多拿多少行、每月多少 API 单位，由套餐决定，Lite 是每次 100 行、每月 20 万单位。DataXAPI 是独立服务，不是 Ahrefs 官方产品：没有套餐，查一次付一次，同一把 Key 还能查 Semrush、Similarweb 和 Google 搜索结果。每月只查几十到几百次，或者要把查询放进自己产品里，按次更合适。

|  | Ahrefs 官方 MCP | DataXAPI |
| --- | --- | --- |
| 开始用要什么 | Lite 或以上套餐，每月 $129 起 | 一把 Key |
| 用量怎么算 | 扣套餐里的 API 单位 | 按次，每次 $0.0055 起 |
| 查 100 个词的难度 | 用套餐里的单位 | $0.80 |
| 还能查什么 | 你账号里的 Ahrefs 项目和工具 | Semrush、Similarweb、Google 和社媒、电商数据 |

读取于 2026-12-26，来自平台自己的文档：[Ahrefs MCP 页](https://ahrefs.com/mcp) · [Ahrefs MCP 文档](https://docs.ahrefs.com/mcp/docs/introduction) · [Ahrefs 价格页](https://ahrefs.com/pricing)

## 能调的 4 个接口

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics/) | `ahrefs.domains.metrics` | $0.0075 |
| [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list/) | `ahrefs.domains.backlinks.list` | $0.0150 |
| [Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related/) | `ahrefs.keywords.related` | $0.0055 |
| [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics/) | `ahrefs.keywords.metrics` | $0.0080 |

## 常见问题

### AI 一次能查多少个词？

一次调用查一个词，AI 会一个接一个或同时查。给它 20 个词，就是 20 次调用，$0.16。词多就先用 `seo.keywords.metrics.list`，一次最多 100 个词的搜索量和难度，$0.0450，再只对挑出来的几个查 Ahrefs。

### 为什么有的词没有搜索量？

有的词只返回难度，搜索量是 `null`，像上面的 how to make cold brew。这表示这次没拿到，不等于没人搜，换 Google 关键词搜索量再查一次。

### 能看我自己网站的 Ahrefs 项目吗？

这里查的是公开的域名和关键词数据，填任何网站都行，自己的网站也按域名查。

## 接着看

- [Ahrefs API](https://dataxapi.com/zh/apis/ahrefs.md)
- [网站流量查询（免费）](https://dataxapi.com/zh/tools/website-traffic-checker.md)
- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [一个词在 Google 被搜多少次，在 AI 里被问多少次？](https://dataxapi.com/zh/answers/google-search-volume-vs-ai-prompt-volume.md)
- [SEO MCP](https://dataxapi.com/zh/mcp/seo.md)
- [Semrush MCP](https://dataxapi.com/zh/mcp/semrush.md)
- [Similarweb MCP](https://dataxapi.com/zh/mcp/similarweb.md)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/mcp/ahrefs/)
