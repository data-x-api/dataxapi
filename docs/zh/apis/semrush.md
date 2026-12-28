# Semrush API

DataXAPI 按次查 Semrush 数据，没有月费：一个网站的权威度、自然和广告流量、外链和前 10 个词，每次 $0.0080；一个词的搜索量、难度、出价，连同最多 30 个相关词和 30 个问句，每次 $0.0080。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/semrush/domains/metrics` | 网站 SEO 总览 | $0.0080/次 |
| [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics.md) | 要查的关键词 · `GET /v1/semrush/keywords/metrics` | 关键词数据 | $0.0080/次 |

## Semrush 的 2 个接口，各取什么

- [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics.md)：用域名一次查 Semrush 的网站总览：权威度、自然搜索和广告的流量与关键词数、流量价值、外链和引用域名数、AI 可见度，以及带来流量最多的 10 个词。
- [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics.md)：查一个词的 Semrush 数据：月搜索量、难度、每次点击出价、广告竞争度和搜索意图，同一次还给最多 30 个相关词和 30 个问句，各带搜索量和难度。约 6 秒返回，只查一个词要快就用它。

## 接口

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics.md) | 要查的关键词 · `GET /v1/semrush/keywords/metrics` | 关键词数据 | $0.0080/次 |

### 域名 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/semrush/domains/metrics` | 网站 SEO 总览 | $0.0080/次 |

## 用 DataXAPI 实查：GitHub 在美国靠哪些词拿流量

用 `semrush.domains.metrics` 查 `github.com`：权威度 100，美国每月自然流量约 1,699 万，来自 620 万个词；广告只带来约 9,860 次访问，花费约 $69,895。前 10 个词里，第一是自己的品牌词 `github`，第二却是 `siri commands`：一篇个人整理的 Siri 指令清单，每月带来约 16.1 万次访问。竞品靠什么内容拿到意外流量，看这一栏就知道。

| 关键词 | 名次 | 月搜索量 | 带来的访问 | 难度 |
| --- | --- | --- | --- | --- |
| github | 1 | 1,500,000 | 1,200,000 | 91 |
| siri commands | 1 | 1,220,000 | 161,040 | 42 |
| copilot | 4 | 2,740,000 | 120,560 | 100 |
| github copilot | 1 | 90,500 | 72,400 | 93 |

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 再查一个词：trail running shoes

用 `semrush.keywords.metrics` 查越野跑鞋这个词：美国月搜索量 49,500，难度 46。同一次返回的相关词里，`best trail running shoes` 每月搜 135,000 次，难度反而低一点，43。只查原词，会错过这个更大的词。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## Semrush 官方 API 给谁用

给高档套餐的客户用。官方文档写明，SEO API 要有 SEO Classic Business、SEO API 订阅或 Semrush One Advanced 其中之一，每次计费请求还要扣 API 单位；价格页上 Advanced 按月付是 $549。网站排名的词、两个网站的关键词对比、搜索竞争对手、外链明细和引用域名，在 DataXAPI 都能按次查，不用订阅，也可以让 AI 代理自己查。DataXAPI 是独立服务，不是 Semrush 的官方接口。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 怎么付钱 | 先有指定套餐或 API 订阅，再扣 API 单位 | 没有月费，查一次付一次 |
| 查 100 个网站的总览 | 扣 API 单位 | $0.80 |
| 查 100 个词和它们的相关词 | 扣 API 单位 | $0.80 |
| 一个网站的全部排名词和历史 | 有 | 总览给前 10 个词；要前 100 个用 `seo.domains.ranked_keywords.list`，每次 $0.0650 |

读取于 2026-12-26，来自平台自己的文档：[Semrush 开发者文档：怎样获得 API 权限](https://developer.semrush.com/api/v4/get-started/api-access/) · [Semrush 价格页](https://www.semrush.com/pricing/)

## 调用前要知道的

- **给不了的字段**：2 个接口里有 1 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 没有 Semrush 账号能查吗？

能。注册 DataXAPI，用一把 Key 调接口，不用 Semrush 账号。

### 数字是哪个国家的？能换吗？

默认是美国。`region` 填国家代码就能换，比如 `GB`、`DE`、`JP`；流量和名次只算那个国家的，权威度和外链是全球的。

### 能查子域名或单个网页吗？

填主域名。子域名只有权威度和外链，搜索流量会是 `null`；单个网页查不了。

### Semrush 和 Ahrefs 该查哪个？

想一次看清一个竞品，用 Semrush 网站总览：广告流量和前 10 个词都在里面。想判断一个词要多少外链才能排上去，用 Ahrefs 的 `ahrefs.keywords.metrics`，每次 $0.0080。两家的分数算法不同，别混着比。

### 通过 API 能拿到 Semrush 的哪些数据？

2 个接口：关键词、domains。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Semrush API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/semrush/domains/metrics`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Semrush API 怎么收费？

按次收费，没有订阅。2 个接口都是一次 $0.0080。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)

## 开源工具（GitHub）

- [拆解竞争对手、批量查网站流量](https://github.com/data-x-api/seo-research-skills)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/semrush/)
