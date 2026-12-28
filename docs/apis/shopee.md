# Shopee API

DataXAPI searches Shopee Singapore by keyword for $0.0150 a call, and lists every variant of a product with whether it can be bought for $0.0015. No Shopee seller account.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Shopee product search | Keyword · `GET /v1/shopee/products/search` | Product list | $0.0150/call |
| Shopee product variants | Product ID + Shop ID · `GET /v1/shopee/products/skus/list` | Product variant list | $0.0015/call |

Also known as: 虾皮, 虾皮购物, 虾皮商城

## The 2 endpoints for Shopee, and what each returns

- [Shopee product search](https://dataxapi.com/apis/shopee/products/search.md): Search Shopee Singapore by keyword: product ID, shop ID, price and images.
- [Shopee product variants](https://dataxapi.com/apis/shopee/products/skus/list.md): List every variant of a Shopee product by product and shop ID, and whether each can be bought now.

## Endpoints

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Shopee product search](https://dataxapi.com/apis/shopee/products/search.md) | Keyword · `GET /v1/shopee/products/search` | Product list | $0.0150/call |
| [Shopee product variants](https://dataxapi.com/apis/shopee/products/skus/list.md) | Product ID + Shop ID · `GET /v1/shopee/products/skus/list` | Product variant list | $0.0015/call |

## One real DataXAPI call: a phone case with 100 variants

`shopee.products.skus.list` on one phone case returned 100 variants, colour by phone model, all of them available, for $0.0015. How finely a rival splits its variants says more than its title does.

`shopee.products.search` for `wireless mouse` returned 20 products from S$4.91 to S$199, median S$63.88, with Logitech and Razer models at the top.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What Shopee's open platform gives, and to whom

Shopee's documents name two kinds of developers it serves: software providers for sellers, and sellers who can develop. Its APIs cover orders, products and marketing, to run your own shop or one that authorised you.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Search products and prices | For your own or an authorised shop | `shopee.products.search`, $0.0150 a call |
| Variants of any product | With the shop's authorisation | `shopee.products.skus.list`, $0.0015 a call |

Read on 2026-12-22 in the platform's own documents: [Shopee Open Platform: introduction](https://open.shopee.com/developer-guide/4)

## Good to know before you call

- **Page sizes**: A list returns 20 to 500 items a page, depending on the endpoint. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Where do the shop ID and product ID come from?

Every search result has both: `id` is the product and `shop.id` the shop. Pass the two to `shopee.products.skus.list`.

### What Shopee data can I get through the API?

2 endpoints: products. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Shopee API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/shopee/products/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Shopee API priced?

Per call, no subscription. From $0.0015 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to have AI compare prices across marketplaces](https://dataxapi.com/answers/compare-prices-across-marketplaces-with-ai.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/shopee/)
