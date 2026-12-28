# JD.com API

DataXAPI searches JD.com by keyword, and by product ID gets the current price, each variant's price and stock, and buyer reviews, from $0.0050 a call. It covers JD's own stock and third-party shops, and you need neither a shop nor a JD Union account.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| JD.com product search | Keyword · `GET /v1/jd/products/search` | Product list | $0.0200/call |
| JD.com product reviews | Product ID · `GET /v1/jd/products/reviews/list` | Review list | $0.0200/call |
| JD.com variant prices and stock | Product ID · `GET /v1/jd/products/skus/list` | Product variant list | $0.0250/call |
| JD.com product details | Product ID · `GET /v1/jd/products/get` | Product | $0.0050/call |

Also known as: 京东, 京东商城, jingdong

## The 4 endpoints for JD.com, and what each returns

- [JD.com product details](https://dataxapi.com/apis/jd/products/get.md): Look up one JD.com product by ID: title, current price, every image and the shop's ID.
- [JD.com product reviews](https://dataxapi.com/apis/jd/products/reviews/list.md): Page through the buyer reviews of a JD.com product: text, rating and date, up to 10 a page.
- [JD.com product search](https://dataxapi.com/apis/jd/products/search.md): Search JD.com by keyword: 20 products a page with price, review count, shop and product ID.
- [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list.md): List the variants of a JD.com product by ID: name, price and whether each is in stock.

## Endpoints

### Products (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [JD.com product search](https://dataxapi.com/apis/jd/products/search.md) | Keyword · `GET /v1/jd/products/search` | Product list | $0.0200/call |
| [JD.com product details](https://dataxapi.com/apis/jd/products/get.md) | Product ID · `GET /v1/jd/products/get` | Product | $0.0050/call |
| [JD.com product reviews](https://dataxapi.com/apis/jd/products/reviews/list.md) | Product ID · `GET /v1/jd/products/reviews/list` | Review list | $0.0200/call |
| [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list.md) | Product ID · `GET /v1/jd/products/skus/list` | Product variant list | $0.0250/call |

## One real DataXAPI call: price and stock of five Moutai variants

One product ID often holds several years and pack sizes, at prices many times apart. One call of `jd.products.skus.list` ($0.0250):

| Variant | Price | In stock |
| --- | --- | --- |
| Feitian 53% 500 ml, one bottle, by reservation | ¥1,699 | Yes |
| 2026, one bottle | ¥1,832 | Yes |
| 2023, one bottle | ¥2,172 | No |
| 2025, case of 6 | ¥11,668 | Yes |
| 2024, case of 6 | ¥13,505 | Yes |

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## One real call: search “华为手机” and the cheapest are used

`jd.products.search` for “华为手机” (Huawei phone) gave 20 products from ¥669 to ¥9,499, median ¥5,874, 8 of them from JD's own shops. The ¥669 one is an old model from a second-hand shop, so compare prices with the shop's name beside them; every result has it.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What JD's own APIs give, and to whom

JD has two. Its developer centre (宙斯) serves merchants and their software: a store's own goods, orders and delivery. JD Union serves affiliates: product details, best sellers and commissions, while the keyword search `jd.union.open.goods.query` is marked “apply” and needs advanced permission.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Search by keyword | JD Union, with advanced permission | `jd.products.search`, 20 a page, $0.0200 a call |
| Variant prices and stock | Developer centre, for your own store | `jd.products.skus.list`, $0.0250 a call |
| Text of buyer reviews | Not in JD Union's list of APIs | `jd.products.reviews.list`, $0.0200 a call |

Read on 2026-12-22 in the platform's own documents: [JD Union open platform: list of APIs](https://union.jd.com/openplatform/api) · [JD developer centre](https://jos.jd.com/api/index.htm)

## Good to know before you call

- **Page sizes**: A list returns 5 to 20 items a page, depending on the endpoint. 2 of the 3 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 3 of the 4 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I get JD prices and stock without a JD store?

The number in an item.jd.com link is the product ID. `jd.products.get` gives its current price for $0.0050; `jd.products.skus.list` gives each variant's price and whether it is in stock for $0.0250.

### What does watching 200 prices a day cost?

One look at each a day is 6,000 calls a month: $30.00. Look every other day outside sale season and it halves with the calls.

### What JD.com data can I get through the API?

4 endpoints: products. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the JD.com API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/jd/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the JD.com API priced?

Per call, no subscription. From $0.0050 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Competitor price monitoring API: what a month costs](https://dataxapi.com/answers/competitor-price-monitoring-api.md)
- [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/jd/)
