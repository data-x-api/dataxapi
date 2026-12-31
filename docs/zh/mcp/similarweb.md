# Similarweb MCP：在 AI 里查网站流量，找投放网站

用 DataXAPI 的 MCP，Claude、ChatGPT、Cursor 能直接查 Similarweb 数据：网站流量、访客画像、相似网站，共 3 个接口，每次 $0.0020，不用 Similarweb 订阅。给 AI 一个网站，它能找出同类网站、逐个查流量，再挑出适合你投放或合作的。

更新于 2026-12-24

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

## 实例：AllTrails 太贵，徒步装备该投哪个小一点的网站？

先用 `similarweb.sites.related` 找出 20 个相似网站，再对其中 3 个和 AllTrails 自己各查一次 `similarweb.sites.metrics`，合计 $0.0100：

| 网站 | 11 月访问 | 比 9 月 | 每次停留 | 直接打开 | 访客最多的国家 |
| --- | --- | --- | --- | --- | --- |
| alltrails.com | 967 万 | -43% | 2 分 39 秒 | 28% | 美国 63% |
| outdooractive.com | 212 万 | -48% | 2 分 28 秒 | 34% | 德国 33% |
| gaiagps.com | 52 万 | -35% | 5 分 16 秒 | 63% | 美国 68% |
| wta.org | 36 万 | -67% | 2 分 3 秒 | 21% | 美国 92% |

**结论：投美国人群，先谈 gaiagps.com。** 68% 的访问来自美国，每次停留 5 分 16 秒，约是 AllTrails 的两倍，63% 是直接打开的。wta.org 有 92% 来自美国，适合只投本地的品牌。outdooractive.com 最大，但主要是德国和意大利的人，要做欧洲再选它。还有一点只看一个月看不出来：四家从 9 月到 11 月都跌了 35% 到 67%，谈价时要看最近一个月，别拿旺季的数字算。

相似网站列表里也带访问量，那是粗略的量级，比如 outdooractive.com 写着约 615 万，单独查 11 月是 212 万。先用列表挑，再逐个查准。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 可以这样问

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 找和 alltrails.com 相似的网站，查前 3 个的流量和主要国家，挑一个适合投美国徒步人群的。 | `similarweb.sites.related`, `similarweb.sites.metrics` | $0.0080 |
| 这 10 个网站近三个月的访问量是涨还是跌？做成表。 | `similarweb.sites.metrics` | $0.0200 |
| figma.com 的访客主要多大年纪，还对什么感兴趣？ | `similarweb.sites.audience.get` | $0.0020 |
| 比较我和两个竞品：谁更靠搜索，谁更靠直接打开？ | `similarweb.sites.metrics` | $0.0060 |

## 和 Similarweb 官方 MCP 有什么不同

Similarweb 官方 MCP 要有带 API 的订阅（API-only、Business 或 Enterprise），用账号里的 API Key 登录，查询扣的是和 API 一样的数据点数。DataXAPI 是独立服务，不是 Similarweb 官方产品：自己注册就能用，查一个网站付一次。适合投放前快速筛网站、偶尔看竞品，或者在自己的产品里查流量的人。

|  | Similarweb 官方 MCP | DataXAPI |
| --- | --- | --- |
| 开始用要什么 | 带 API 的订阅和账号里的 API Key | 一把 Key |
| 用量怎么算 | 扣数据点数，查得越复杂扣得越多 | 按次，每次 $0.0020 |
| 筛 50 个投放网站 | 扣数据点数 | $0.10 |

读取于 2026-12-26，来自平台自己的文档：[Similarweb 开发者文档：MCP](https://developers.similarweb.com/docs/similarweb-mcp)

## 能调的 3 个接口

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics/) | `similarweb.sites.metrics` | $0.0020 |
| [Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related/) | `similarweb.sites.related` | $0.0020 |
| [Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get/) | `similarweb.sites.audience.get` | $0.0020 |

## 常见问题

### 能看多久以前的流量？

每次返回最近三个月，逐月给出。想看更长的走势，让 AI 每月查一次存下来。

### 访客画像怎么拿？

访客画像是按任务提交的，AI 先提交、再取结果，每次 $0.0020。网站流量和相似网站当场返回。

### 流量数字能当真吗？

都是 Similarweb 的估算。用来比几个网站谁大、谁在涨，很合适；和对方谈价前，还是请他们给后台截图。

## 接着看

- [Similarweb API](https://dataxapi.com/zh/apis/similarweb.md)
- [网站流量查询（免费）](https://dataxapi.com/zh/tools/website-traffic-checker.md)
- [查网站流量用什么 API？总访问量和自然搜索流量的区别](https://dataxapi.com/zh/answers/website-traffic-api.md)
- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [SEO MCP](https://dataxapi.com/zh/mcp/seo.md)
- [Ahrefs MCP](https://dataxapi.com/zh/mcp/ahrefs.md)
- [Semrush MCP](https://dataxapi.com/zh/mcp/semrush.md)

---

按目录修订号 d47997e3f68b38b0、价目版本 197生成。 [网页版](https://dataxapi.com/zh/mcp/similarweb/)
