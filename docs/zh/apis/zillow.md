# Zillow API

DataXAPI 按城市搜 Zillow 房源，一页 20 套，每次 $0.0030；用房源链接查售价、户型、面积、Zestimate 估价和租金估价，每次 $0.0020。不用向 Zillow 申请权限。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Zillow 房源搜索](https://dataxapi.com/zh/apis/zillow/listings/search.md) | 关键词 · `GET /v1/zillow/listings/search` | 在售或出租房源列表 | $0.0030/次 |
| [Zillow 房源详情与估价](https://dataxapi.com/zh/apis/zillow/listings/get.md) | 链接 · `GET /v1/zillow/listings/get` | 在售或出租房源 | $0.0020/次 |

## Zillow 的 2 个接口，各取什么

- [Zillow 房源搜索](https://dataxapi.com/zh/apis/zillow/listings/search.md)：按城市和州搜 Zillow 房源：地址、卧室数、卫生间数、面积和房源链接，一页 20 套，可翻页。
- [Zillow 房源详情与估价](https://dataxapi.com/zh/apis/zillow/listings/get.md)：用房源链接查 Zillow 上的地址、户型、面积、售价、状态，以及 Zestimate 估价和租金估价。

## 接口

### 房源 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Zillow 房源搜索](https://dataxapi.com/zh/apis/zillow/listings/search.md) | 关键词 · `GET /v1/zillow/listings/search` | 在售或出租房源列表 | $0.0030/次 |
| [Zillow 房源详情与估价](https://dataxapi.com/zh/apis/zillow/listings/get.md) | 链接 · `GET /v1/zillow/listings/get` | 在售或出租房源 | $0.0020/次 |

## 用 DataXAPI 实查：奥斯汀 20 套房，再算其中一套的租售比

用 `zillow.listings.search` 搜 `Austin, TX`，第一页 20 套，面积中位 2,425 平方英尺，14 套是三到四居。另用 `zillow.listings.get` 查同城的一套：三居两卫，1,104 平方英尺，页面价格和 Zestimate 都是 $198,900，租金估价每月 $1,494。

用两个估价可以粗算毛租金回报：1,494 × 12 ÷ 198,900，约 9%，没有扣税费、保险和维护。用它给一批房源排个先后，再逐套细看。

录于 2026-12-18。价格和结果随时在变，再调一次就是当天的。

## Zillow 官方接口给谁用

Zillow 有 Zestimate 接口，覆盖美国约 1 亿套房，但写明主要给企业做商业用途，要先提交申请，通过它的 Bridge 平台调用。做研究的，它建议用可以免费下载的 CSV，那是按城市和社区汇总的数据，没有单套房。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 按城市搜在挂房源 | 公开的接口里没有 | `zillow.listings.search`，每次 $0.0030 |
| 单套房的 Zestimate | Bridge，企业申请 | `zillow.listings.get`，每次 $0.0020 |
| 城市和社区的走势 | 免费 CSV | 自己按房源汇总 |

读取于 2026-12-22，来自平台自己的文档：[Zillow Group：Zestimate API](https://www.zillowgroup.com/developers/api/zestimate/zestimates-api/) · [Zillow Group：公开数据](https://www.zillowgroup.com/developers/public-data/)

## 调用前要知道的

- **每页条数**：列表每页 20 条。每个列表都能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。
- **给不了的字段**：2 个接口里有 1 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 查 1,000 套房的估价要多少钱？

先搜出 1,000 套（50 页）再逐套查，合计 $2.15。

### 通过 API 能拿到 Zillow 的哪些数据？

2 个接口：listings。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Zillow API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/zillow/listings/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Zillow API 怎么收费？

按次收费，没有订阅。一次 $0.0020 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [Zillow 房产数据怎么用接口拿：4 种办法和价格](https://dataxapi.com/zh/compare/zillow-property-data-apis.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-24 01:00 UTC。目录修订号 77ee6af28bb1a495。 [网页版](https://dataxapi.com/zh/apis/zillow/)
