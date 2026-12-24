# SEO 数据 API

DataXAPI 用域名查权重（DR）、自然流量、外链和引用域名数，每次 $0.0075；拉一个网站的前 100 个排名关键词，每次 $0.0650；拓展关键词和难度，每次 $0.0055。没有月费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [域名权重与自然流量](https://dataxapi.com/zh/apis/seo/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/metrics` | 域名权重与流量 | $0.0075/次 |
| [域名外链列表](https://dataxapi.com/zh/apis/seo/domains/backlinks/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/backlinks/list` | 外链列表 | $0.0150/次 |
| [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/ranked_keywords/list` | 自然排名词列表 | $0.0650/次 |
| [关键词拓展与难度](https://dataxapi.com/zh/apis/seo/keywords/related.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/seo/keywords/related` | 建议词列表 | $0.0055/次 |

也叫：SEO data

## SEO 数据的 4 个接口，各取什么

- [域名权重与自然流量](https://dataxapi.com/zh/apis/seo/domains/metrics.md)：用域名一次查权重（DR）、每月自然流量、流量价值、外链数和引用域名数。
- [域名外链列表](https://dataxapi.com/zh/apis/seo/domains/backlinks/list.md)：用域名列出指向它的外链：来源网页、目标网页、标题、锚文本和来源域名的权重。
- [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md)：用域名查它在 Google（默认美国，可换国家和语言）有排名的关键词：名次、月搜索量、难度和落地页，一页最多 100 个。
- [关键词拓展与难度](https://dataxapi.com/zh/apis/seo/keywords/related.md)：输入一个词和国家，拿到相关词和大家常问的问题，附搜索量区间和难度，一次最多 40 个。

## 接口

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [关键词拓展与难度](https://dataxapi.com/zh/apis/seo/keywords/related.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/seo/keywords/related` | 建议词列表 | $0.0055/次 |

### 域名 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [域名外链列表](https://dataxapi.com/zh/apis/seo/domains/backlinks/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/backlinks/list` | 外链列表 | $0.0150/次 |
| [域名权重与自然流量](https://dataxapi.com/zh/apis/seo/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/metrics` | 域名权重与流量 | $0.0075/次 |
| [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/ranked_keywords/list` | 自然排名词列表 | $0.0650/次 |

## 用 DataXAPI 实查：GitHub 的自然流量值多少广告费

用 `seo.domains.metrics` 查 `github.com`：权重 97，每月自然流量约 3,901 万，外链 53 亿条，来自 277 万个域名；这些流量如果买广告，每月大约要 $2,594 万。

| 查什么 | 网站 | 返回 |
| --- | --- | --- |
| `seo.domains.metrics` | github.com | 权重 97，月自然流量 3,901 万 |
| `similarweb.sites.metrics`，每次 $0.0020 | python.org | 月访问 1,041 万，50% 来自自然搜索，平均停留 138 秒 |

录于 2026-12-18。价格和结果随时在变，再调一次就是当天的。

## 不订阅专业套件，按次查够不够用

偶尔查几十个域名、给客户做一次诊断、让 AI 代理自己去查数，按次付费就够了，不必为几次查询付一整月。

读取于 2026-12-22，来自平台自己的文档：[Moz API 价格（按量付费的参照）](https://moz.com/products/api/pricing)

## 调用前要知道的

- **每页条数**：列表每页 20 到 100 条，各接口不同。3 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：4 个接口都能填满它返回的对象的每个字段。

## 常见问题

### 能在 Claude 或 Cursor 里直接查吗？

能。接上 DataXAPI 的 MCP，说“查一下 example.com 的权重、外链和排名前 100 的词，看哪些我能做”，它会自己调这几个接口，合计 $0.0875。

### 通过 API 能拿到 SEO 数据的哪些数据？

4 个接口：关键词、domains。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 SEO 数据 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/seo/domains/metrics`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### SEO 数据 API 怎么收费？

按次收费，没有订阅。一次 $0.0055 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [一个词在 Google 被搜多少次，在 AI 里被问多少次？](https://dataxapi.com/zh/answers/google-search-volume-vs-ai-prompt-volume.md)
- [查网站流量用什么 API？总访问量和自然搜索流量的区别](https://dataxapi.com/zh/answers/website-traffic-api.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-24 22:54 UTC。目录修订号 2ab257e9aaf88344。 [网页版](https://dataxapi.com/zh/apis/seo/)
