# Taobao API

DataXAPI searches Taobao and Tmall by keyword for $0.0300 a call: title, price, images and shop. By shop ID it lists what one shop sells for $0.0150. Both return up to 20 a call. You need not be a merchant or have an app on Taobao's open platform.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Taobao product search | Keyword · `GET /v1/taobao/products/search` | Product list | $0.0300/call |
| Taobao shop products | Shop ID · `GET /v1/taobao/sellers/products/list` | Product list | $0.0150/call |

Also known as: 淘宝, 天猫, 淘宝网, tmall

## The 2 endpoints for Taobao, and what each returns

- [Taobao product search](https://dataxapi.com/apis/taobao/products/search.md): Search Taobao and Tmall by keyword: title, price in CNY, images, shop name and product ID.
- [Taobao shop products](https://dataxapi.com/apis/taobao/sellers/products/list.md): List what one Taobao shop sells by its shop ID, up to 20 a call: title, list price, images and product ID.

## Endpoints

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Taobao product search](https://dataxapi.com/apis/taobao/products/search.md) | Keyword · `GET /v1/taobao/products/search` | Product list | $0.0300/call |

### Sellers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Taobao shop products](https://dataxapi.com/apis/taobao/sellers/products/list.md) | Shop ID · `GET /v1/taobao/sellers/products/list` | Product list | $0.0150/call |

## One real DataXAPI call: what the first page of “保温杯” costs

`taobao.products.search` for “保温杯” (thermos cup) returned 20 products from 12 shops, ¥25.80 to ¥183.05 with a median of ¥94. Of the 20 titles, 13 say “good-looking” (高颜值), 9 “large capacity” (大容量) and 3 “Christmas gift” (圣诞礼物).

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## One real call: what one electronics shop has up, and at what price

`taobao.sellers.products.list` with the shop ID of an electronics accessories store returned 20 items on sale at list prices from ¥19.87 to ¥900, median ¥56.20: charging cables, docks, camera batteries. `original_price` is the list price before any discount; for the price a search shows, use `taobao.products.search`.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What Taobao's open platform gives, and to whom

Taobao's product APIs have no search of the whole site. `taobao.products.search` sounds like one, but its document says plainly: it is only for Tmall merchants publishing products, “is not a product search API”, and no product search API is offered at present. Affiliates have a separate promotion search of their own.

The affiliates' product details API, `taobao.tbk.item.details.upgrade.get`, is free and needs no user's authorisation, but you apply for an app and the permission first; it covers promoted goods only, and the fields depend on your permission level.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Search all products by keyword | Its product API says it is not offered | `taobao.products.search`, up to 20, $0.0300 a call |
| Before the first call | An app, permission for the API, signed calls | Sign up, take the key, call |
| What a shop sells | With that shop's authorisation | `taobao.sellers.products.list`, $0.0150 a call |

Read on 2026-12-22 in the platform's own documents: [Taobao open platform: taobao.products.search](https://developer.alibaba.com/docs/api.htm?apiId=5) · [Taobao affiliates: product details API](https://open.taobao.com/api.htm?docId=64757&docType=2)

## Good to know before you call

- **Page sizes**: A list returns 20 items a page. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can I use a Taobao product API without being a merchant?

Yes. Taobao's own product APIs offer no search of the whole site. With DataXAPI you sign up and call: $0.0300 for a search of up to 20 products, $0.0150 for what one shop sells, merchant or not.

### Can I search Taobao in English?

Yes, but it finds different goods. On December 22 “wireless mouse” returned 20 items and “无线鼠标” 17, with none in common: an English search finds listings with English in the title. For what shoppers in China see, search in Chinese. Prices are in yuan.

### How do I watch the price of a kind of goods on Taobao?

Search the same keyword once a day, keep each product's ID, price and date, and match by ID the next day: a new price on the same ID is a price change, a new ID is one that has moved into the results. One keyword for 30 days is $0.90, ten are $9.00. A search returns up to 20, so to see more, make the words narrower, with a model or a size, and search each.

### What Taobao data can I get through the API?

2 endpoints: products, sellers. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Taobao API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/taobao/products/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Taobao API priced?

Per call, no subscription. From $0.0150 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/taobao/)
