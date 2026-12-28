# Ahrefs API

DataXAPI 按次查 Ahrefs 数据，不用买年费：一个词的难度分和月搜索量每次 $0.0080，网站权重（DR）和自然流量每次 $0.0075，20 条外链每次 $0.0150，最多 40 个相关词每次 $0.0055。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/ahrefs/domains/metrics` | 域名权重与流量 | $0.0075/次 |
| [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list.md) | 网站的域名，如 example.com · `GET /v1/ahrefs/domains/backlinks/list` | 外链列表 | $0.0150/次 |
| [Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/ahrefs/keywords/related` | 建议词列表 | $0.0055/次 |
| [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics.md) | 要查的关键词 · `GET /v1/ahrefs/keywords/metrics` | 关键词数据 | $0.0080/次 |

## Ahrefs 的 4 个接口，各取什么

- [Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics.md)：用域名一次查 Ahrefs 数据：权重（DR）、每月自然流量、流量价值、外链数和引用域名数。小站没有月流量时，可以用 semrush.domains.metrics 查自然流量。
- [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list.md)：用域名列出 Ahrefs 收录的、指向它的外链：来源网页、目标网页、标题、锚文本和来源域名的权重。
- [Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related.md)：输入一个词和国家，拿到 Ahrefs 的相关词和大家常问的问题，附搜索量区间和难度档次，一次最多 40 个。要查一个词的准确搜索量和难度分，用 ahrefs.keywords.metrics。
- [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics.md)：查你输入的这一个词在 Ahrefs 的准确数字：难度分（0 到 100）、月搜索量、每次点击出价，以及排进前 10 大约要多少个网站的外链。要扩展相关词，用 ahrefs.keywords.related；通常要 12 到 29 秒，只要搜索量、想快点，用 semrush.keywords.metrics。

## 接口

### 关键词 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics.md) | 要查的关键词 · `GET /v1/ahrefs/keywords/metrics` | 关键词数据 | $0.0080/次 |
| [Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/ahrefs/keywords/related` | 建议词列表 | $0.0055/次 |

### 域名 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list.md) | 网站的域名，如 example.com · `GET /v1/ahrefs/domains/backlinks/list` | 外链列表 | $0.0150/次 |
| [Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/ahrefs/domains/metrics` | 域名权重与流量 | $0.0075/次 |

## 用 DataXAPI 实查：做“seo tools”这个词有多难

用 `ahrefs.keywords.metrics` 查 `seo tools` 在美国的数字：月搜索量 300,000，难度 79（满分 100），每次点击出价 $5.06，想排进前 10 大约要 329 个网站给你外链。新站看到最后这个数，就知道该先换个长尾词。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 四种 Ahrefs 数据，各用哪个接口

两个关键词接口别用混：已经有词、要准确数字，用 `ahrefs.keywords.metrics`；还没想好做哪些词、要找灵感，用 `ahrefs.keywords.related`，它给的搜索量是区间，难度是简单、中等、困难这样的档次。下表是真实返回，第一行查于 12 月 26 日，其余查于 12 月 18 日。

| 要查什么 | 接口和每次价格 | 查了什么 | 返回 |
| --- | --- | --- | --- |
| 一个词的准确难度和搜索量 | [Ahrefs 关键词难度与搜索量](/zh/apis/ahrefs/keywords/metrics/)，$0.0080 | seo tools | 难度 79，月搜索量 300,000 |
| 从一个词扩展出更多词 | [Ahrefs 关键词拓展](/zh/apis/ahrefs/keywords/related/)，$0.0055 | coffee | 40 个词，如 coffee near me：搜索量超过 100 万，难度简单 |
| 网站权重和自然流量 | [Ahrefs 域名权重与自然流量](/zh/apis/ahrefs/domains/metrics/)，$0.0075 | github.com | DR 97，月自然流量 3,901 万，引用域名 277 万个 |
| 谁链接了一个网站 | [Ahrefs 域名外链列表](/zh/apis/ahrefs/domains/backlinks/list/)，$0.0150 | github.com | 20 条外链，带锚文本和来源网站的 DR |

录于 2026-12-18。价格和结果随时在变，再调一次就是当天的。

## Ahrefs 官方 API 给谁用

给付费订阅 Ahrefs 的团队用。官网价格页上，Lite 每月 $129、Standard 每月 $249、Advanced 每月 $449，都写着包含 API 和 MCP。官方 API 按额度扣：每次计费请求至少 50 个单位，返回的行数和字段越多扣得越多。外链明细、引用域名、网站排名的词、两个网站的关键词对比，在 DataXAPI 都能按次查，不用订阅，也可以让 AI 自己查。DataXAPI 是独立服务，不是 Ahrefs 的官方接口。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 怎么付钱 | 先订阅，每月 $129 起，再按额度扣 | 没有月费，查一次付一次 |
| 查 100 个词的难度 | 用套餐里的额度 | $0.80 |
| 查 100 个网站的 DR 和流量 | 用套餐里的额度 | $0.75 |
| 完整外链库和历史数据 | 有 | 没有，每个网站给 20 条外链 |

读取于 2026-12-26，来自平台自己的文档：[Ahrefs 价格页](https://ahrefs.com/pricing) · [Ahrefs API 文档：额度怎么扣](https://docs.ahrefs.com/api/docs/limits-consumption)

## 调用前要知道的

- **每页条数**：列表每页 20 到 40 条，各接口不同。每个列表只有一页，没有下一页可取。
- **给不了的字段**：4 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 没有 Ahrefs 账号能查吗？

能。注册 DataXAPI，用一把 Key 调接口，不用 Ahrefs 账号，也没有月费。

### 一次能查很多个关键词的难度吗？

一次查一个词，每次 $0.0080；100 个词就调 100 次，合计 $0.80，可以同时发多个请求。只要一批词的月搜索量、不要难度，用 `google_search.keywords.volume.get`，一次最多 1,000 个，$0.162。

### Ahrefs 的难度和 Semrush 的难度为什么不一样？

两家各算各的，同一个词的分数不能直接比。选一家从头用到尾，再拿两个词互相比，才有意义。Ahrefs 这边另给排进前 10 大约要多少个网站的外链。

### 能让 Claude 或 ChatGPT 直接查 Ahrefs 数据吗？

能。接上 DataXAPI 的 MCP，说“查这 10 个词的 Ahrefs 难度和搜索量，挑出难度低于 30 的”，它会自己调接口，合计 $0.0800。

### 通过 API 能拿到 Ahrefs 的哪些数据？

4 个接口：关键词、domains。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Ahrefs API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/ahrefs/domains/metrics`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Ahrefs API 怎么收费？

按次收费，没有订阅。一次 $0.0055 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [一个词在 Google 被搜多少次，在 AI 里被问多少次？](https://dataxapi.com/zh/answers/google-search-volume-vs-ai-prompt-volume.md)
- [查网站流量用什么 API？总访问量和自然搜索流量的区别](https://dataxapi.com/zh/answers/website-traffic-api.md)

## 开源工具（GitHub）

- [拆解竞争对手、批量查网站流量](https://github.com/data-x-api/seo-research-skills)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/ahrefs/)
