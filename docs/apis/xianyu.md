# Xianyu API

DataXAPI searches second-hand listings on Xianyu (Goofish) by keyword, lists all one seller has up, and reads what is trending, from $0.0020 a call. You need neither a Xianyu shop nor a service provider's licence.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Xianyu product search | Keyword · `GET /v1/xianyu/products/search` | Product list | $0.0200/call |
| Xianyu trending searches | No input · `GET /v1/xianyu/keywords/trending` | Shopping search term list | $0.0020/call |
| Xianyu listing details | Product ID · `GET /v1/xianyu/products/get` | Product | $0.0150/call |
| Xianyu seller listings | Seller ID · `GET /v1/xianyu/sellers/products/list` | Product list | $0.0040/call |

Also known as: 闲鱼, goofish

## The 4 endpoints for Xianyu, and what each returns

- [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get.md): Look up one Xianyu (Goofish) listing by ID: asking price, the seller's description and images, and with view=full whether shipping is free.
- [Xianyu trending searches](https://dataxapi.com/apis/xianyu/keywords/trending.md): Get the terms trending on Xianyu (Goofish) right now, in rank order: what second-hand buyers are looking for.
- [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search.md): Search second-hand listings on Xianyu (Goofish) by keyword: 20 a call with asking price, images, ID and link.
- [Xianyu seller listings](https://dataxapi.com/apis/xianyu/sellers/products/list.md): Page through everything one Xianyu (Goofish) seller has listed: title, asking price and images.

## Endpoints

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xianyu trending searches](https://dataxapi.com/apis/xianyu/keywords/trending.md) | No input · `GET /v1/xianyu/keywords/trending` | Shopping search term list | $0.0020/call |

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search.md) | Keyword · `GET /v1/xianyu/products/search` | Product list | $0.0200/call |
| [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get.md) | Product ID · `GET /v1/xianyu/products/get` | Product | $0.0150/call |

### Sellers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xianyu seller listings](https://dataxapi.com/apis/xianyu/sellers/products/list.md) | Seller ID · `GET /v1/xianyu/sellers/products/list` | Product list | $0.0040/call |

## One real DataXAPI call: what earbuds are listed for

`xianyu.products.search` for “蓝牙耳机” (Bluetooth earbuds) returned 20 listings from ¥9.90 to ¥68, median ¥26, 16 of them under ¥30. The top searches that day (`xianyu.keywords.trending`) were hot-water bottles, electric scooters and children's down jackets.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What Xianyu's open platform gives, and to whom

Xianyu's open platform is for service providers and merchants with a Xianyu shop. It publishes goods in bulk and handles orders and shipping; it has no search of the whole market. You submit a provider's documents for review, then apply for an Appkey.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Asking prices across the market | Not among its abilities | `xianyu.products.search`, $0.0200 a call |
| What one seller has listed | Your own shop only | `xianyu.sellers.products.list`, $0.0040 a call |
| Before the first call | Provider sign-up, review, an Appkey | Sign up, take the key, call |

Read on 2026-12-22 in the platform's own documents: [Xianyu open platform](https://open.goofish.com/)

## Good to know before you call

- **Page sizes**: A list returns 10 to 20 items a page, depending on the endpoint. 1 of the 3 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 3 of the 4 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I watch the price of one model on Xianyu?

Search one fixed keyword a day and keep each listing's ID, price and date: a lower price on the same ID is a seller giving way, a new ID is new stock. One keyword for a month is 30 calls, $0.60. These are asking prices, so read the market by the median and not by the lowest.

### What Xianyu data can I get through the API?

4 endpoints: keywords, products, sellers. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Xianyu API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/xianyu/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Xianyu API priced?

Per call, no subscription. From $0.0020 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/xianyu/)
