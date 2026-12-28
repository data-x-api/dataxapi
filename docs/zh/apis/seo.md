# SEO 数据 API

DataXAPI 的 SEO 数据 API 按次查 Google 关键词、外链和网站页面：一次查 100 个词的搜索量和难度，$0.0450；从一个词拓展 100 个长尾词，$0.0450；一个网站的外链来自哪 100 个网站，$0.0500；哪些页面有搜索流量，$0.0450。没有月费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/ranked_keywords/list` | 自然排名词列表 | $0.0650/次 |
| [批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md) | 一次查多个词 · `POST /v1/seo/keywords/metrics/list` | 关键词数据列表 | $0.0450/次 |
| [网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/pages/list` | 有搜索流量的网页列表 | $0.0450/次 |
| [网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list.md) | 链接 · `GET /v1/seo/backlinks/list` | 外链列表 | $0.0500/次 |

也叫：SEO data

## SEO 数据的 9 个接口，各取什么

- [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md)：用域名查它在 Google（默认美国，可换国家和语言）有排名的关键词：名次、月搜索量、难度、估算流量和落地页，带来流量最多的排在最前，一页最多 100 个。
- [批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md)：一次查最多 100 个词在 Google 的准确数字：月搜索量、难度（0 到 100）、每次点击出价、搜索意图和最近 12 个月的走势，可选 94 个国家和地区。1 个词和 100 个词同价，攒够一批再查；只查一个词用 semrush.keywords.metrics。
- [长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list.md)：从一个词拓展出最多 100 个包含它的长尾词，搜索量高的在前，每个带准确的月搜索量、难度（0 到 100）、每次点击出价、搜索意图和最近 12 个月的走势。
- [网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list.md)：输入域名，看这个网站哪些页面从 Google 拿流量：列出排名关键词最多的页面，最多 100 个，每个带月自然流量估算、流量价值和排进前 3、前 10 的词数。
- [网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list.md)：查谁链接到一个网站或一个网址：最多 100 个来源网站，每个给一条链接的来源页、锚文本、是否 dofollow、首次和最近发现时间、来源权重和垃圾分。
- [网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list.md)：输入域名，看在 Google 搜索里和它抢同一批关键词的网站：最多 50 个，每个带共同关键词数、平均排名、总关键词数和流量估算。YouTube、Reddit 这类什么词都有排名的大站也会出现。
- [两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list.md)：填你的网站和一个对手的网站，查对手在 Google 有排名、你没有的关键词，或两边都有排名的关键词：最多 100 个，给对手带来流量最多的排在最前，带搜索量、难度、点击出价、搜索意图、两边的排名和网页。
- [网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list.md)：输入域名，查有哪些网站链到它：最多 100 个，权重高的在前，每个带外链条数、放链接的网页数、nofollow 数、垃圾分和首次发现时间。
- [网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list.md)：输入域名，查别人链到它时用了哪些文字：最多 100 种，权重高的在前，每种带外链条数、用它的网站数、nofollow 数、垃圾分和首次发现时间。

## 接口

### 关键词 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md) | 一次查多个词 · `POST /v1/seo/keywords/metrics/list` | 关键词数据列表 | $0.0450/次 |
| [长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list.md) | 要查的关键词 · `GET /v1/seo/keywords/suggestions/list` | 关键词数据列表 | $0.0450/次 |

### 域名 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/anchors/list` | 外链锚文本列表 | $0.0400/次 |
| [网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/competitors/list` | 搜索竞争对手列表 | $0.0300/次 |
| [两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list.md) | 网站的域名，如 example.com + 对手网站的域名 · `GET /v1/seo/domains/keyword_gap/list` | 两站对比的关键词列表 | $0.0350/次 |
| [网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/pages/list` | 有搜索流量的网页列表 | $0.0450/次 |
| [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/ranked_keywords/list` | 自然排名词列表 | $0.0650/次 |
| [网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/referring_domains/list` | 引用域名列表 | $0.0400/次 |

### 外链 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list.md) | 链接 · `GET /v1/seo/backlinks/list` | 外链列表 | $0.0500/次 |

## 实例：跑步网站有 6 个题目，一次查完先写哪个

6 个词放进一次 `seo.keywords.metrics.list`，美国数据，$0.0450，和查 100 个词一个价：

先写 marathon training plan：每月 7.4 万次搜索，难度只有 13。best running shoes for flat feet 难度最低，想买鞋的人才会这么搜，适合当第二篇。trail running shoes 搜的人最多，难度也高一倍，放到后面。

| 词 | 月搜索量 | 难度（0 到 100） | 每次点击出价 |
| --- | --- | --- | --- |
| marathon training plan | 74,000 | 13 | $3.97 |
| best running shoes for flat feet | 12,100 | 6 | $1.27 |
| trail running shoes | 135,000 | 28 | $1.26 |
| road running shoes | 49,500 | 24 | $1.36 |
| running socks | 27,100 | 22 | $3.72 |
| how to lace running shoes | 880 | 31 | $0.34 |

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 一个网站的流量在哪些页、外链从哪来

查 python.org，`seo.domains.pages.list` 返回 100 个页面。首页每月约 14.2 万次搜索访问，下载页约 5.5 万次；文档里讲列表和字典的那一页，单独排上了 1,945 个词。`seo.backlinks.list` 返回 100 个链接它的网站，每个给一条：例如 docs.oracle.com 的 Java 文档，用 TimSort 这个词链到 Python 源码里的排序说明。看竞品时，前一个告诉你该写什么，后一个告诉你可以找谁要链接。

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 不订阅专业套件，按次查够不够用

偶尔查几十个域名、给客户做一次诊断、让 AI 代理自己去查数，按次付费就够了，不必为几次查询付一整月。

读取于 2026-12-22，来自平台自己的文档：[Moz API 价格（按量付费的参照）](https://moz.com/products/api/pricing)

## 调用前要知道的

- **每页条数**：列表每页 50 到 100 条，各接口不同。9 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：9 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 外链有两个接口，用哪个？

要看是哪些网站链接了它，用 `seo.backlinks.list`：一次最多 100 个网站，还能只查某一个网页的外链，$0.0500。要 Ahrefs 的 DR，用 `ahrefs.domains.backlinks.list`：一次 20 条，$0.0150。

### 能在 Claude 或 Cursor 里直接查吗？

能。接上 DataXAPI 的 MCP，说“查一下 example.com 的权重、外链和排名前 100 的词，看哪些我能做”，它会自己调这几个接口，合计 $0.0875。

### 通过 API 能拿到 SEO 数据的哪些数据？

9 个接口：关键词、domains、外链。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 SEO 数据 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/seo/domains/ranked_keywords/list`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### SEO 数据 API 怎么收费？

按次收费，没有订阅。一次 $0.0300 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)

## 开源工具（GitHub）

- [拆解竞争对手、批量查网站流量](https://github.com/data-x-api/seo-research-skills)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/seo/)
