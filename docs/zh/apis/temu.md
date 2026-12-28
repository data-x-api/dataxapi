# Temu API

DataXAPI 按关键词搜 Temu 商品，一次最多 40 个，每次 $0.0030；用商品号查标题、价格、评价数、图片和店铺，每次 $0.0050。不用 Temu 卖家账号。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Temu 商品搜索](https://dataxapi.com/zh/apis/temu/products/search.md) | 关键词 · `GET /v1/temu/products/search` | 商品列表 | $0.0030/次 |
| [Temu 商品详情](https://dataxapi.com/zh/apis/temu/products/get.md) | 商品编号 · `GET /v1/temu/products/get` | 商品 | $0.0050/次 |

也叫：拼多多海外版

## Temu 的 2 个接口，各取什么

- [Temu 商品详情](https://dataxapi.com/zh/apis/temu/products/get.md)：用 Temu 商品号查标题、价格、评价数、图片和所属店铺。
- [Temu 商品搜索](https://dataxapi.com/zh/apis/temu/products/search.md)：按关键词搜 Temu 商品，一次最多 40 个，含价格、评价数、图片和商品号。

## 接口

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Temu 商品搜索](https://dataxapi.com/zh/apis/temu/products/search.md) | 关键词 · `GET /v1/temu/products/search` | 商品列表 | $0.0030/次 |
| [Temu 商品详情](https://dataxapi.com/zh/apis/temu/products/get.md) | 商品编号 · `GET /v1/temu/products/get` | 商品 | $0.0050/次 |

## 同一个词查三家：无线鼠标在哪更便宜

同一天用 `wireless mouse` 分别查 Temu、沃尔玛和 Shopee 新加坡站，三次调用合计 $0.0210：

| 平台 | 返回 | 中位标价 | 最低到最高 |
| --- | --- | --- | --- |
| Temu | 10 个 | $5.75 | $1.99 到 $25.96 |
| 沃尔玛 | 20 个 | $17.41 | $8.27 到 $78.94 |
| Shopee 新加坡 | 20 个 | S$63.88 | S$4.91 到 S$199 |

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## Temu 官方接口给谁用、给什么

Temu 的合作伙伴平台面向卖家和服务商，做上新、库存和订单。欧洲站另有一套研究接口，能查店铺商品、商品评价和广告库，要先提交研究项目，批准后才发密钥。

| 你要什么 | 平台官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 按关键词搜全站商品 | 研究接口按店铺查商品 | `temu.products.search`，每次 $0.0030 |
| 查一个商品的价格和评价数 | 要研究项目获批，或是自己的商品 | `temu.products.get`，每次 $0.0050 |

读取于 2026-12-22，来自平台自己的文档：[Temu 欧洲合作伙伴平台：Research API](https://partner-eu.temu.com/documentation?menu_code=98501210a0cc465695e6d94e364bb83c) · [Temu 合作伙伴平台](https://partner.temu.com/documentation)

## 调用前要知道的

- **每页条数**：列表每页 40 条。每个列表只有一页，没有下一页可取。
- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### Temu、Shopee、速卖通能用一个接口都查吗？

能，用同一个 Key，主要字段也一样：标题在 `title`，价格在 `price`，币种在 `currency`。三家各搜一次合计 $0.0200。

### 通过 API 能拿到 Temu 的哪些数据？

2 个接口：商品。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Temu API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/temu/products/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Temu API 怎么收费？

按次收费，没有订阅。一次 $0.0030 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么让 AI 自动跨平台比价？一句话查六个电商平台](https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai.md)
- [竞品价格监控用什么接口？按次付费，一个月多少钱](https://dataxapi.com/zh/answers/competitor-price-monitoring-api.md)
- [有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis.md)

## 开源工具（GitHub）

- [多平台商品比价](https://github.com/data-x-api/ecommerce-data-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/temu/)
