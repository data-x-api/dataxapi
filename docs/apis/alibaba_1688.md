# 1688 API

DataXAPI searches 1688 by keyword, or looks up an offer by ID or link for its price range, minimum order, the wholesale price and stock of every variant, ship-from and shipping fee, from $0.0020 a call. No app on 1688's open platform and no merchant to authorise it.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| 1688 search by image | Image URL · `POST /v1/alibaba_1688/products/image/search` | Product list | $0.0150/call |
| 1688 source factory search | Keyword · `GET /v1/alibaba_1688/factories/search` | Factory listing list | $0.0200/call |
| 1688 factory profile | ID · `GET /v1/alibaba_1688/factories/get` | Factory profile | $0.0030/call |
| 1688 product reviews | Product ID or URL · `GET /v1/alibaba_1688/products/reviews/list` | Review list | $0.0150/call |

Also known as: 阿里巴巴1688, 阿里巴巴中国站, 阿里巴巴批发, 1688.com

## The 7 endpoints for 1688, and what each returns

- [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get.md): Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order, each variant's price and stock, ship-from and shipping fee.
- [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search.md): Find similar offers on 1688 from the link of a product photo: the 5 closest, with price, seller and offer ID, and with view=full the minimum order when available.
- [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list.md): Get buyer reviews of a 1688 offer by ID or link: text, rating, the variant bought and date.
- [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search.md): Search 1688 wholesale offers by keyword: up to 60 a page with CNY price, seller and offer ID, each offer once, and with view=full the minimum order.
- [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search.md): Find about 20 factories per page with member IDs, locations, main products and ad flags.
- [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get.md): Check a 1688 factory’s status, staff, floor space, equipment, trade history and minimum order.
- [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list.md): List about 20 offers per factory page with MOQ, unit, volume prices and photos.

## Endpoints

### Products (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search.md) | Image URL · `POST /v1/alibaba_1688/products/image/search` | Product list | $0.0150/call |
| [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search.md) | Keyword · `GET /v1/alibaba_1688/products/search` | Product list | $0.0020/call |
| [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get.md) | Product ID or URL · `GET /v1/alibaba_1688/products/get` | Product | $0.0050/call |
| [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list.md) | Product ID or URL · `GET /v1/alibaba_1688/products/reviews/list` | Review list | $0.0150/call |

### Factories (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search.md) | Keyword · `GET /v1/alibaba_1688/factories/search` | Factory listing list | $0.0200/call |
| [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get.md) | ID · `GET /v1/alibaba_1688/factories/get` | Factory profile | $0.0030/call |
| [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list.md) | Product ID · `GET /v1/alibaba_1688/factories/products/list` | Factory offer list | $0.0150/call |

## One real DataXAPI call: a “¥0.55” cable costs ¥2.05 in the 2 m copper version

A search result shows only the lowest price. DataXAPI's `alibaba_1688.products.get` ($0.0050) puts the minimum order in `ext.minimum_order` and every variant's wholesale price in `ext.variants`. This call returned a minimum order of 1, a ¥1 shipping fee, dispatch from Shenzhen, 72,971 sold, and the price and stock of its 12 variants (with `view=full`; a 13th entry is a note on packaging):

| Variant | Minimum | Unit price | 100 of them | Stock |
| --- | --- | --- | --- | --- |
| 1.0 m, plated copper | 1 | ¥0.55 | ¥55 | 669,697 |
| 1.0 m, pure copper | 1 | ¥1.35 | ¥135 | 927,269 |
| 2.0 m, pure copper | 1 | ¥2.05 | ¥205 | 977,277 |
| Boxed, 1.5 m, composite copper | 1 | ¥1.65 | ¥165 | 895,326 |

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## One real call: 42 sellers of one kind of goods

`alibaba_1688.products.search` for “猫抓板” (cat scratchers) gave 60 offers from 42 sellers on one page, ¥0.70 to ¥56.80 with a median of ¥11.15, and 58 of them with a minimum order of 1. One page shows the price band; then look up the few offers worth it.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## One real call: searching 1688 in English

On December 22 we searched “wireless mouse” and “无线鼠标”: both returned the same 60 offers in a slightly different order, with titles in English and prices in yuan, at a median of ¥14.80. So you can source without Chinese: search in English, take the `id`, and look it up with `alibaba_1688.products.get` for variant prices. In that step the title and the variant names are in the original Chinese.

| Search | First offer | Price | Minimum | Sold |
| --- | --- | --- | --- | --- |
| wireless mouse | Inphic F1S Wireless Bluetooth Three-Mode Mouse… | ¥22 | 3 | 121K+ |
| 无线鼠标 | The same offer | ¥22 | 3 | 121K+ |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## What 1688's open platform gives, and to whom

1688's open platform works by authorisation: but for public data, a call needs the consent of the Alibaba member whose data it is, with an access token that lasts 10 hours and a refresh token to renew it. It is made for linking your own or a client's store: listing goods, placing and managing orders.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Variant prices of any offer | An app, signed calls and a member's authorisation | `alibaba_1688.products.get` with an ID or link, $0.0050 a call |
| Search offers by keyword | An app with the permission for it | `alibaba_1688.products.search`, 60 a page, $0.0020 a call |
| Buyer reviews | For the orders of an authorised store | `alibaba_1688.products.reviews.list`, $0.0150 a call |

Read on 2026-12-22 in the platform's own documents: [1688 open platform: API authorisation](https://open.1688.com/doc/apiAuth.htm)

## Good to know before you call

- **Page sizes**: A list returns 5 to 60 items a page, depending on the endpoint. 3 of the 5 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 4 of the 7 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I get minimum orders and variant prices in bulk?

Page through a keyword search for the offer IDs, then look up each. One search and 60 lookups come to $0.302, and give the price range, minimum order and every variant's price and stock for 60 offers.

### Can I look up an offer from its link?

Yes. `alibaba_1688.products.get` and the reviews endpoint both take a detail.1688.com link as it is.

### What 1688 data can I get through the API?

7 endpoints: products, factories. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the 1688 API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/alibaba_1688/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the 1688 API priced?

Per call, no subscription. From $0.0020 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to source on 1688 and check what it sells for on Amazon](https://dataxapi.com/guides/source-on-1688-and-check-amazon-prices.md)
- [Turn a product link into a listing image and a 9:16 video](https://dataxapi.com/guides/product-link-to-vertical-video.md)
- [Competitor price monitoring API: what a month costs](https://dataxapi.com/answers/competitor-price-monitoring-api.md)
- [1688 image search API: find a seller from a photo](https://dataxapi.com/answers/1688-image-search-api.md)
- [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/alibaba_1688/)
