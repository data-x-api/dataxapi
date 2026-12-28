# eBay API

DataXAPI 用关键词查 eBay 美国站：一次最多 60 个在售商品，每次 $0.0003；或一次最多 60 条已成交记录，带成交价和成交时间，每次 $0.0060。不用注册 eBay 开发者账号，也不用等它审批。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search.md) | 关键词 · `GET /v1/ebay/products/search` | 商品列表 | $0.0003/次 |
| [eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list.md) | 关键词 · `GET /v1/ebay/sold/list` | 商品列表 | $0.0060/次 |

也叫：易贝

## eBay 的 2 个接口，各取什么

- [eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search.md)：按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接，加 view=full 还有成色和多规格的最高价。
- [eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list.md)：按关键词查 eBay 已经成交的商品，一次最多 60 条，每条有成交价、币种和商品链接，加 view=full 还有成交时间、成色和是否议价成交。

## 接口

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search.md) | 关键词 · `GET /v1/ebay/products/search` | 商品列表 | $0.0003/次 |

### 已售记录 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list.md) | 关键词 · `GET /v1/ebay/sold/list` | 商品列表 | $0.0060/次 |

## 用 DataXAPI 实查：佳能 M50 相机到底卖多少钱

用 `ebay.sold.list` 查 `canon eos m50`，花了 $0.0060，拿到 60 条成交，全部在 12 月 12 日到 17 日之间卖出，成交价 $50 到 $650，中位 $352.50。里面混着单机身、套机和一台坏机，分开算的办法见问答“eBay 有查已成交价格的 API 吗”。成交时间在 `ext.sold_at`、成色在 `ext.condition`，请求里加 `view=full` 就会带上。

同样的结果可以在网页上直接筛：[eBay 成交价查询](https://dataxapi.com/zh/tools/ebay-sold-prices/)，每天免费 3 个词。

同一个关键词的在售商品用 `ebay.products.search` 查，每次 $0.0003，一次最多 60 个。两边一比，就知道现在挂的价比真成交高多少。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## eBay 官方接口给谁用、给什么

eBay 官方没有对外开放的已成交数据接口。以前能查成交的 Finding API 在 2025 年 2 月 4 日下线，由 Browse API 接替，而 Browse API 查的是在售商品。真正给成交记录的 Marketplace Insights API，eBay 文档写的是“受限，目前不对新用户开放”。

在售商品的 Buy API 可以在沙盒里随便试，正式环境只给 eBay 合作伙伴：要通过 eBay Partner Network 申请，文档写明不保证批准。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 全站已成交价格 | Marketplace Insights，不对新用户开放 | `ebay.sold.list`，每次 $0.0060，最多 60 条 |
| 在售商品搜索 | Browse API，正式使用要申请成为合作伙伴 | `ebay.products.search`，每次 $0.0003，最多 60 个 |
| 开始用之前 | 注册开发者、建应用、提交商业模式等审批 | 注册后拿 Key 就能调 |

读取于 2026-12-22，来自平台自己的文档：[eBay：接口下线状态](https://developer.ebay.com/develop/api-deprecation-status) · [eBay：Buy API 使用要求](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html) · [eBay：Buy API 字段筛选（Marketplace Insights 的限制）](https://developer.ebay.com/api-docs/buy/static/ref-buy-browse-filters.html)

## 调用前要知道的

- **每页条数**：列表每页 60 条。每个列表只有一页，没有下一页可取。
- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### eBay 有没有查已成交价格的 API？

eBay 自己的成交数据接口 Marketplace Insights 目前不对新用户开放。用 DataXAPI 的 `ebay.sold.list` 传关键词就能查，一次最多 60 条，每条有成交价、币种、成交时间和商品链接，每次 $0.0060。

### 怎么用成交记录给一件二手货定价？

先用完整型号查一次，再按标题把单品、套装和故障件分开，每组取中位数。想看走势就每天查一次存下来：一个型号一个月 30 次，合计 $0.18。

### 查 1,000 个型号的在售价要多少钱？

一个型号查一次，1,000 次 `ebay.products.search` 合计 $0.30，每次最多带回 60 个在售商品。

### 通过 API 能拿到 eBay 的哪些数据？

2 个接口：商品、sold。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 eBay API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/ebay/products/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### eBay API 怎么收费？

按次收费，没有订阅。一次 $0.0003 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [eBay 有查已成交价格的 API 吗？2026 年还能用的办法](https://dataxapi.com/zh/answers/ebay-sold-listings-api.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/ebay/)
