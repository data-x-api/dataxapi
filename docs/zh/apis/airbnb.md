# Airbnb API

DataXAPI 按目的地搜 Airbnb 房源，带价格、入住日期、评分和评价数，每次 $0.0030；用房源编号取住客评价和房东回复，每次 $0.0030。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Airbnb 房源搜索](https://dataxapi.com/zh/apis/airbnb/listings/search.md) | 关键词 · `GET /v1/airbnb/listings/search` | 短租房源列表 | $0.0030/次 |
| [Airbnb 房源评价](https://dataxapi.com/zh/apis/airbnb/listings/reviews/list.md) | 编号 · `GET /v1/airbnb/listings/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## Airbnb 的 2 个接口，各取什么

- [Airbnb 房源评价](https://dataxapi.com/zh/apis/airbnb/listings/reviews/list.md)：用房源编号取 Airbnb 住客评价：正文、评分、时间和房东回复，可只要某天之后的。
- [Airbnb 房源搜索](https://dataxapi.com/zh/apis/airbnb/listings/search.md)：按目的地搜 Airbnb 房源：标题、页面价格、入住和退房日期、评分、评价数和图片，可翻页。

## 接口

### 房源 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Airbnb 房源搜索](https://dataxapi.com/zh/apis/airbnb/listings/search.md) | 关键词 · `GET /v1/airbnb/listings/search` | 短租房源列表 | $0.0030/次 |
| [Airbnb 房源评价](https://dataxapi.com/zh/apis/airbnb/listings/reviews/list.md) | 编号 · `GET /v1/airbnb/listings/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## 用 DataXAPI 实查：东京第一页的房源，大多在 4.9 分以上

用 `airbnb.listings.search` 搜 `Tokyo`，第一页返回 20 条，其中 17 条评分在 4.9 以上，最低的一条 4.77。每条带页面当时给出的入住日期和总价，日期各不相同，比价时要先对齐日期和晚数。

再取其中一套的评价：20 条里 17 条五星，房东回复了 19 条。

录于 2026-12-18。价格和结果随时在变，再调一次就是当天的。

## Airbnb 官方有没有公开接口

Airbnb 的接口开放给合作伙伴，用途是帮有多套房源的房东把房源导入 Airbnb、自动同步房态和价格。查市场上其他人的房源和评价，不在它的能力里。

读取于 2026-12-22，来自平台自己的文档：[Airbnb：合作伙伴](https://www.airbnb.com/partner)

## 调用前要知道的

- **每页条数**：列表每页 20 条。2 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：2 个接口里有 1 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么只取最近的评价？

传 `since`（起始日期），只返回那天之后的评价。每周跑一次，只为新评价付钱。

### 通过 API 能拿到 Airbnb 的哪些数据？

2 个接口：listings。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Airbnb API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/airbnb/listings/reviews/list`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Airbnb API 怎么收费？

按次收费，没有订阅。2 个接口都是一次 $0.0030。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [Trustpilot、Yelp、Tripadvisor、Airbnb 的评价怎么用接口拿？](https://dataxapi.com/zh/answers/trustpilot-yelp-tripadvisor-reviews-api.md)
- [Zillow 房产数据怎么用接口拿：4 种办法和价格](https://dataxapi.com/zh/compare/zillow-property-data-apis.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-23 01:25 UTC。目录修订号 973ccc0e2a65106f。 [网页版](https://dataxapi.com/zh/apis/airbnb/)
