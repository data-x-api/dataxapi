# Temu API

DataXAPI searches Temu by keyword, up to 40 products for $0.0030 a call, and looks up one product's title, price, review count, images and shop by ID for $0.0050. No Temu seller account.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Temu product search | Keyword · `GET /v1/temu/products/search` | Product list | $0.0030/call |
| Temu product details | Product ID · `GET /v1/temu/products/get` | Product | $0.0050/call |

Also known as: 拼多多海外版

## The 2 endpoints for Temu, and what each returns

- [Temu product details](https://dataxapi.com/apis/temu/products/get.md): Look up one Temu product by ID: title, price, review count, images and the shop selling it.
- [Temu product search](https://dataxapi.com/apis/temu/products/search.md): Search Temu by keyword: up to 40 products a call with price, review count, images and product ID.

## Endpoints

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Temu product search](https://dataxapi.com/apis/temu/products/search.md) | Keyword · `GET /v1/temu/products/search` | Product list | $0.0030/call |
| [Temu product details](https://dataxapi.com/apis/temu/products/get.md) | Product ID · `GET /v1/temu/products/get` | Product | $0.0050/call |

## One word, three marketplaces: where a wireless mouse is cheapest

The same day, `wireless mouse` on Temu, Walmart and Shopee Singapore: three calls, $0.0210 in all.

| Marketplace | Returned | Median price | Lowest to highest |
| --- | --- | --- | --- |
| Temu | 10 | $5.75 | $1.99 to $25.96 |
| Walmart | 20 | $17.41 | $8.27 to $78.94 |
| Shopee Singapore | 20 | S$63.88 | S$4.91 to S$199 |

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What Temu's own API gives, and to whom

Temu's Partner Platform is for sellers and their service providers: listing goods, stock and orders. Its EU site also has a Research API, which can query a shop's goods, product reviews and the ad library; you apply with a research project and get the keys once it is approved.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Search all products by keyword | The Research API lists goods by shop | `temu.products.search`, $0.0030 a call |
| One product's price and review count | An approved research project, or your own goods | `temu.products.get`, $0.0050 a call |

Read on 2026-12-22 in the platform's own documents: [Temu Partner Platform for EU: Research API](https://partner-eu.temu.com/documentation?menu_code=98501210a0cc465695e6d94e364bb83c) · [Temu Partner Platform](https://partner.temu.com/documentation)

## Good to know before you call

- **Page sizes**: A list returns 40 items a page. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can one API read Temu, Shopee and AliExpress?

Yes, with one key and one set of fields: the title in `title`, the price in `price`, its currency in `currency`. One search on each comes to $0.0200.

### What Temu data can I get through the API?

2 endpoints: products. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Temu API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/temu/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Temu API priced?

Per call, no subscription. From $0.0030 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to have AI compare prices across marketplaces](https://dataxapi.com/answers/compare-prices-across-marketplaces-with-ai.md)
- [Competitor price monitoring API: what a month costs](https://dataxapi.com/answers/competitor-price-monitoring-api.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/temu/)
