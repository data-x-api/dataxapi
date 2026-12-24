# Etsy API

DataXAPI searches Etsy by keyword for $0.0020 a call: title, price, images and shop. Look up a listing's price and every image by ID for $0.0003. You need no Etsy shop.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Etsy product search | Keyword · `GET /v1/etsy/products/search` | Product list | $0.0020/call |
| Etsy listing details | Product ID · `GET /v1/etsy/products/get` | Product | $0.0003/call |

## The 2 endpoints for Etsy, and what each returns

- [Etsy listing details](https://dataxapi.com/apis/etsy/products/get.md): Look up one Etsy listing by its ID: title, base price, currency and every image.
- [Etsy product search](https://dataxapi.com/apis/etsy/products/search.md): Search Etsy listings by keyword: title, price, currency, images, and the shop's name and ID.

## Endpoints

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Etsy product search](https://dataxapi.com/apis/etsy/products/search.md) | Keyword · `GET /v1/etsy/products/search` | Product list | $0.0020/call |
| [Etsy listing details](https://dataxapi.com/apis/etsy/products/get.md) | Product ID · `GET /v1/etsy/products/get` | Product | $0.0003/call |

## One real DataXAPI call: every water bottle on Etsy is personalised

`etsy.products.search` for `water bottle` gave 11 listings from $8.50 to $47.40, median $23.61, and every title offers engraving, a photo or a logo. The dearest, $47.40, prints a name and a birth flower on a brand's bottle. The same word on AliExpress that day: 60 products, median $1.52. What sells on Etsy is the personalising.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What Etsy's own API gives, and to whom

Etsy's Open API v3 now mostly serves sellers. A Seller App needs an active Etsy shop in good standing and may be authorised with that shop alone. Commercial Access, for apps used by many sellers, can be requested only by developers who already have an approved Personal App, and new Personal Apps are no longer made.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Without an Etsy shop | No app type for a new developer | Sign up and call |
| Search by keyword | With an approved app | `etsy.products.search`, $0.0020 a call |
| One listing's price and images | With an approved app | `etsy.products.get`, $0.0003 a call |

Read on 2026-12-22 in the platform's own documents: [Etsy: Open API v3 documentation](https://developers.etsy.com/documentation/)

## Good to know before you call

- **Page sizes**: A list returns 12 items a page. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can I get an Etsy API key without a shop?

By Etsy's documents, what a new developer can make is a Seller App, which needs an active shop in good standing; new Personal Apps are no longer available. To read listings and prices, `etsy.products.search` does it for $0.0020 a call.

### What Etsy data can I get through the API?

2 endpoints: products. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Etsy API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/etsy/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Etsy API priced?

Per call, no subscription. From $0.0003 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to have AI compare prices across marketplaces](https://dataxapi.com/answers/compare-prices-across-marketplaces-with-ai.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-24 01:00 UTC. Catalog revision 77ee6af28bb1a495. [HTML version](https://dataxapi.com/apis/etsy/)
