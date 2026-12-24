# AliExpress API

DataXAPI searches AliExpress by keyword, up to 60 products for $0.0020 a call, and gets a product's details or its buyer reviews by ID for $0.0030. No seller authorisation.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| AliExpress product search | Keyword · `GET /v1/aliexpress/products/search` | Product list | $0.0020/call |
| AliExpress product reviews | Product ID · `GET /v1/aliexpress/products/reviews/list` | Review list | $0.0030/call |
| AliExpress product details | Product ID · `GET /v1/aliexpress/products/get` | Product | $0.0030/call |

Also known as: 速卖通, 全球速卖通

## The 3 endpoints for AliExpress, and what each returns

- [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get.md): Look up one AliExpress product by ID: title, description, price, review count, images and shop.
- [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list.md): Page through the buyer reviews of an AliExpress product: text, star rating and date, 20 a page.
- [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search.md): Search AliExpress by keyword: up to 60 products a call with price, images, shop name and product ID.

## Endpoints

### Products (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search.md) | Keyword · `GET /v1/aliexpress/products/search` | Product list | $0.0020/call |
| [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get.md) | Product ID · `GET /v1/aliexpress/products/get` | Product | $0.0030/call |
| [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list.md) | Product ID · `GET /v1/aliexpress/products/reviews/list` | Review list | $0.0030/call |

## One real DataXAPI call: 60 water bottles, half under $1.52

`aliexpress.products.search` for `water bottle` returned 60 products from $0.33 to $208.48, median $1.52. The first page of reviews on another product held 20, averaging 4.85 stars. Read the price band first, then the reviews.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What AliExpress's open platform gives, and to whom

AliExpress's documents say that before calling any Open API, a seller must first authorise the app and an access token be obtained. What it manages is that seller's own products, orders and stock.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Search other sellers' products | A seller's authorisation, for their own goods | `aliexpress.products.search`, $0.0020 a call |
| Buyer reviews | For an authorised store | `aliexpress.products.reviews.list`, 20 a page, $0.0030 a call |

Read on 2026-12-22 in the platform's own documents: [AliExpress Open Platform: developer documentation](https://openservice.aliexpress.com/doc/doc.htm)

## Good to know before you call

- **Page sizes**: A list returns 20 to 60 items a page, depending on the endpoint. 1 of the 2 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 3 of the 3 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### What do 500 reviews of a product cost?

At 20 a page, 25 pages come to $0.0750, each review with its stars, text and date.

### What AliExpress data can I get through the API?

3 endpoints: products. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the AliExpress API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/aliexpress/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the AliExpress API priced?

Per call, no subscription. From $0.0020 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to have AI compare prices across marketplaces](https://dataxapi.com/answers/compare-prices-across-marketplaces-with-ai.md)
- [Competitor price monitoring API: what a month costs](https://dataxapi.com/answers/competitor-price-monitoring-api.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-24 01:00 UTC. Catalog revision 77ee6af28bb1a495. [HTML version](https://dataxapi.com/apis/aliexpress/)
