# Google 搜索 API

DataXAPI 取 Google 搜索结果每次 $0.0009（1,000 次 $0.90），取 AI 概览每次 $0.00192。同一个 Key 还能查 AI 模式、新闻、地图商户、图片、学术、专利、职位、联想词和月搜索量。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search.md) | 关键词 · `GET /v1/google_search/sources/search` | 搜索结果和正文列表 | $0.0075/次 |
| [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search.md) | 关键词 · `GET /v1/google_search/results/search` | 网页搜索结果列表 | $0.0009/次 |
| [Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search.md) | 关键词 · `GET /v1/google_search/images/search` | 网页图片列表 | $0.0009/次 |
| [Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search.md) | 关键词 · `GET /v1/google_search/scholar/search` | 学术论文列表 | $0.0020/次 |

也叫：Google Search、谷歌搜索

## Google 搜索的 27 个接口，各取什么

- [Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search.md)：按关键词搜 Google，并把最多五个结果网页的正文转成 Markdown 一起返回，适合给 AI 找资料。
- [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search.md)：按关键词取 Google 自然搜索结果：名次、标题、链接和摘要，可指定国家、语言和城市，最多翻两页。
- [Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related.md)：输入一个词，取 Google 搜索框此刻给出的联想词和顺序，可指定国家和语言。
- [Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search.md)：按关键词搜 Google 图片，返回原图链接、尺寸、缩略图和图片所在的网页，一次 20 张。
- [Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search.md)：按关键词搜 Google 学术，返回论文标题、年份、出处、被引次数、摘要和 PDF 链接。
- [Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search.md)：按关键词搜 Google 专利，返回公开号、标题、申请人、发明人、申请日、公开日和 PDF 链接。
- [Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search.md)：按关键词和城市取 Google 搜索给出的本地商户，一次 20 家，含地址、评分、评价数和经纬度。
- [Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search.md)：按关键词搜 Google 新闻，返回标题、媒体、发布时间和链接，有摘要的带摘要，一次最多 20 条。
- [Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history.md)：查一个词在 Google 上的搜索热度走势（0 到 100），默认近 12 个月，可选近 1 小时到 2004 年至今，可指定国家。
- [Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list.md)：把 2 到 5 个词放在同一把尺子上比 Google 搜索热度：每个词一条走势，几个词里最热的那一刻为 100，可选近 1 小时到 2004 年至今，可指定国家。
- [Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list.md)：查 1 到 5 个词在哪些地方搜得多：不填国家给各国，填了给这个国家的各州、各省。一个词给相对热度（最热的地方为 100），几个词给它们在每个地方各占的百分比。
- [Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search.md)：在 Google 航班上查某天从一个机场到另一个机场的航班：单程或往返，每班给价格、航空公司、航班号、起降时刻、中转和总时长。
- [Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list.md)：查一条航线在一段日期里每天的最低机票价，单程或固定天数的往返，一次最多 120 天，一眼看出哪天便宜。
- [Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search.md)：在 Google 酒店上按地点和入住日期查酒店：每家给每晚价和总价、评分、评价数、星级、设施、位置和图片，一次约 20 家。
- [Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get.md)：用酒店编号查一家酒店的详情和各渠道报价：Booking、官网等每家的每晚价、总价和预订链接，加上地址、电话、官网、入住退房时间和设施。
- [Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search.md)：按职位和地点搜 Google 汇总的招聘信息：职位、公司、地点、职位说明和各家申请链接。
- [Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get.md)：查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页。可选国家、美国州、城市。
- [Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get.md)：把问题交给 Google 的 AI Mode，取回回答全文和它引用的网页。可选国家、美国州、城市、整屏截图。
- [Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get.md)：取 Google 美国搜索里 AI 概览展开后的全文和全部引用，问题最长 2,000 个字符。
- [Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search.md)：一次取 Google 美国搜索结果整页：自然结果和名次，加上大家还在问、相关搜索、视频和商品。
- [Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list.md)：把最多 20 个 Google 跳转链接一次还原成真正的网址。
- [Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get.md)：一次查最多 1,000 个词在美国 Google 的月搜索量，附逐月数据。
- [Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list.md)：按国家和时间窗口查 Google 突发热词、搜索量、增长百分比、开始时间、活跃状态和相关搜索，按地区和窗口计一次。
- [Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list.md)：按关键词、国家和窗口取热门与飙升关联词，各最多 25 条，top 给相对分，最高 100，rising 给增长百分比。
- [Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search.md)：按关键词搜 Google 购物，返回各家店的商品标题、现价和原价、店铺、评分和评价数、图片和链接，可选 18 个国家，一次最多 10 个，适合比价。
- [Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search.md)：按关键词搜 Google 视频，返回 YouTube、Facebook 和新闻网站等各处视频的标题、链接、名次和简介，可只看最近一天、一周或一年，一次 10 条。
- [Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search.md)：给一张图片的网址，用 Google Lens 找到网上相同和相似的图片，以及它们出现在哪些网页，一次最多 60 条。适合查盗图、找图片出处和同款。

## 接口

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search.md) | 关键词 · `GET /v1/google_search/videos/search` | 网页搜索结果列表 | $0.0015/次 |

### 图片 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search.md) | 关键词 · `GET /v1/google_search/images/search` | 网页图片列表 | $0.0009/次 |

### 关键词 (7)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list.md) | 一次查多个词 + 国家或地区代码 · `POST /v1/google_search/keywords/comparison/list` | 搜索热度序列列表 | $0.0040/次 |
| [Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/google_search/keywords/history` | 搜索热度序列 | $0.0040/次 |
| [Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list.md) | 一次查多个词 · `POST /v1/google_search/keywords/regions/list` | 各地区的搜索热度列表 | $0.0040/次 |
| [Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related.md) | 关键词 · `GET /v1/google_search/keywords/related` | 补全建议列表 | $0.0009/次 |
| [Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/google_search/keywords/rising/list` | 关联搜索列表 | $0.0040/次 |
| [Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list.md) | 国家或地区代码 · `GET /v1/google_search/keywords/trending/list` | 实时热词列表 | $0.0040/次 |
| [Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get.md) | 一次查多个词 · `POST /v1/google_search/keywords/volume/get` | 关键词月度数据列表 | $0.162/次 |

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search.md) | 关键词 · `GET /v1/google_search/products/search` | 商品列表 | $0.0010/次 |

### 搜索与阅读 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search.md) | 关键词 · `GET /v1/google_search/sources/search` | 搜索结果和正文列表 | $0.0075/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search.md) | 关键词 · `GET /v1/google_search/results/search` | 网页搜索结果列表 | $0.0009/次 |

### 学术搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search.md) | 关键词 · `GET /v1/google_search/scholar/search` | 学术论文列表 | $0.0020/次 |

### 专利 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search.md) | 关键词 · `GET /v1/google_search/patents/search` | 专利文献列表 | $0.0009/次 |

### 本地商户 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/google_search/local_results/search` | 本地商户列表 | $0.0003/次 |

### 新闻 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search.md) | 关键词 · `GET /v1/google_search/news/search` | 新闻条目列表 | $0.0007/次 |

### 航班 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search.md) | 出发机场的三字码 + 到达机场的三字码 + 出发日期，写成 2027-03-10 · `GET /v1/google_search/flights/search` | 航班列表 | $0.0030/次 |
| [Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list.md) | 出发机场的三字码 + 到达机场的三字码 + 首个采样日 + 最后采样日 · `GET /v1/google_search/flights/calendar/list` | 每天的最低机票价列表 | $0.0030/次 |

### 酒店 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search.md) | 关键词 + 入住日期，写成 2027-03-10 + 退房日期，要晚于入住日期 · `GET /v1/google_search/hotels/search` | 酒店列表 | $0.0030/次 |
| [Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get.md) | 编号 + 入住日期，写成 2027-03-10 + 退房日期，要晚于入住日期 · `GET /v1/google_search/hotels/get` | 酒店 | $0.0030/次 |

### 职位 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search.md) | 关键词 + 国家或地区代码 + 语言代码 + 所在地，照平台的原话写 · `GET /v1/google_search/jobs/search` | 招聘职位列表 | $0.0020/次 |

### 智能概览 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get.md) | 问题 · `POST /v1/google_search/ai_overviews/get` | AI 回答与来源 | $0.00192/次 |

### 智能模式 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get.md) | 问题 · `POST /v1/google_search/ai_mode/get` | AI 回答与来源 | $0.00372/次 |

### 完整结果 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search.md) | 关键词 · `GET /v1/google_search/full/results/search` | 搜索结果页 | $0.00138/次 |
| [Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get.md) | 问题 · `POST /v1/google_search/full/ai_overviews/get` | AI 回答与来源 | $0.00564/次 |

### 链接还原 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list.md) | 需要还原的链接 · `POST /v1/google_search/links/list` | 链接还原结果列表 | $0.00018/次 |

### 以图搜图 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search.md) | 图片链接 · `GET /v1/google_search/lens/search` | 网页图片列表 | $0.0015/次 |

## DataXAPI 实测：英文 AI 概览里，68% 列了论坛作来源

我们用 57 道买家问题查 AI 概览，每一道都拿到了概览正文，来源中位 8 个网站，比 ChatGPT（4 个）多一倍。英文概览里 68% 列了 Reddit 等论坛，32% 列了 GitHub 一类代码站；中文概览里 63% 列了 CSDN、阿里云这类技术社区。AI 概览只给来源列表，不区分哪些真正用进了正文，这里全部计入。

| 同样的英文题 | 来源网站中位 | 来源里有论坛的回答 |
| --- | --- | --- |
| AI 概览 | 8 个 | 68% |
| AI 模式 | 2 个 | 23% |
| Perplexity | 7 个 | 18% |
| ChatGPT | 4 个 | 2% |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## Google 官方有没有搜索结果接口

以前最常用的 Custom Search JSON API 已经不收新客户，老客户要在 2027 年 1 月 1 日前迁走。Google 给出的替代是 Vertex AI Search，最多搜 50 个指定网站；要全网搜索的，它请你单独联系。我们没有找到取 AI 概览和 AI 模式回答的官方接口。

| 你要什么 | Google 官方 | 用 DataXAPI |
| --- | --- | --- |
| 全网搜索结果 | Custom Search 已停收新客户 | `google_search.results.search`，每次 $0.0009 |
| AI 概览的全文和来源 | 没有找到 | `google_search.ai_overviews.get`，每次 $0.00192 |
| 还在问、相关搜索、视频、商品 | 没有找到 | `google_search.full.results.search`，每次 $0.00138 |
| 地图上的商户 | Places API，另外计费 | `google_search.local_results.search`，每次 $0.0003 |

读取于 2026-12-22，来自平台自己的文档：[Google：Custom Search JSON API](https://developers.google.com/custom-search/v1/overview)

## 调用前要知道的

- **每页条数**：列表每页 5 到 2000 条，各接口不同。21 个列表里有 2 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：27 个接口里有 10 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么用接口抓取 Google AI 概览？

把搜索词传给 `google_search.ai_overviews.get`，返回概览全文 `text` 和引用的网页 `sources`，可选 49 个国家和地区，美国能到各州和城市。1,000 个词合计 $1.92。

### 10,000 次 Google 搜索要多少钱？

自然结果合计 $9.00；要整页（还在问、相关搜索、视频、商品）是 $13.80。没有月费，按次扣。

### 通过 API 能拿到 Google 搜索的哪些数据？

27 个接口：视频、图片、关键词、商品、sources、flights、hotels、full。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Google 搜索 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/google_search/sources/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Google 搜索 API 怎么收费？

按次收费，没有订阅。一次 $0.00018 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand.md)
- [必应搜索 API 停了用什么替代？](https://dataxapi.com/zh/answers/bing-search-api-alternative.md)
- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [Indeed、领英、Glassdoor 的招聘数据有没有 API？](https://dataxapi.com/zh/answers/job-postings-data-api.md)
- [一个词在 Google 被搜多少次，在 AI 里被问多少次？](https://dataxapi.com/zh/answers/google-search-volume-vs-ai-prompt-volume.md)
- [给 AI Agent 用的联网搜索 API 怎么选？](https://dataxapi.com/zh/answers/web-search-api-for-ai-agents.md)
- [网页转 Markdown 用什么 API？给 AI 读网页](https://dataxapi.com/zh/answers/url-to-markdown-api.md)
- [Google AI 概览（AI Overviews）怎么用 API 抓取？](https://dataxapi.com/zh/answers/google-ai-overviews-api.md)
- [Google 学术有没有 API？怎么批量查论文和被引次数](https://dataxapi.com/zh/answers/google-scholar-api.md)
- [DuckDuckGo 有搜索 API 吗？官方接口能拿到什么](https://dataxapi.com/zh/answers/duckduckgo-search-api.md)
- [Google 专利有没有 API？按关键词批量查专利](https://dataxapi.com/zh/answers/google-patents-api.md)
- [换个国家问 ChatGPT，推荐的品牌会变吗？四国实测](https://dataxapi.com/zh/answers/does-chatgpt-recommend-different-brands-by-country.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api.md)
- [批量拿 ChatGPT 网页版回答和引用，每千条多少钱](https://dataxapi.com/zh/compare/chatgpt-answers-and-citations-apis.md)
- [Google 搜索结果 API 多少钱：5 家按每月 1 万次对比](https://dataxapi.com/zh/compare/google-serp-apis.md)
- [GEO 监测花多少钱：订阅工具和按次接口，按每千条回答算](https://dataxapi.com/zh/compare/ai-visibility-tools-vs-api.md)
- [采集 AI 回答的接口怎么选：7 家的覆盖、地区和截图](https://dataxapi.com/zh/compare/ai-answer-data-apis.md)

## 开源工具（GitHub）

- [拆解竞争对手、批量查网站流量](https://github.com/data-x-api/seo-research-skills)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/google_search/)
