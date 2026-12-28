# Amazon API

DataXAPI reads Amazon US product data from $0.0003 a call: keyword search, details by ASIN, sellers' offers, customer reviews, stock and Best Sellers. No Associates account and no affiliate sales to reach first.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Amazon product search | Keyword · `GET /v1/amazon/products/search` | Product list | $0.0003/call |
| Amazon search results with sponsored slots | Keyword · `GET /v1/amazon/enhanced/products/search` | Product and placement list | $0.00594/call |
| Amazon stock level | Product ID · `GET /v1/amazon/products/stock/get` | Stock reading | $0.0150/call |
| Amazon AI shopping assistant answers | Question · `POST /v1/amazon/assistant/get` | AI answer and sources | $0.01356/call |

Also known as: 亚马逊, 亚马逊美国站, amazon.com, amazon us

## The 8 endpoints for Amazon, and what each returns

- [Amazon product details](https://dataxapi.com/apis/amazon/products/get.md): Look up one Amazon US product by ASIN: title, description, current price, currency and every image.
- [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list.md): List who else sells an ASIN: each seller's name, price, currency and condition, with the Buy Box offer first.
- [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list.md): Get the customer reviews on an Amazon product page by ASIN: text, star rating and date posted.
- [Amazon product search](https://dataxapi.com/apis/amazon/products/search.md): Search Amazon US by keyword: up to 60 products a page, each with its ASIN, title, image and link, and with view=full the price shown.
- [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get.md): Check by ASIN how many units of an Amazon product can be bought now, and whether a purchase limit applies.
- [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending.md): Get the Amazon US Best Sellers of a category: products in rank order with price, review count and images.
- [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get.md): Ask the AI shopping assistant on Amazon a question and get its full answer with any sources it gives: see what it recommends, and whether you are in it. Options include country.
- [Amazon search results with sponsored slots](https://dataxapi.com/apis/amazon/enhanced/products/search.md): See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call.

## Endpoints

### Products (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Amazon product search](https://dataxapi.com/apis/amazon/products/search.md) | Keyword · `GET /v1/amazon/products/search` | Product list | $0.0003/call |
| [Amazon product details](https://dataxapi.com/apis/amazon/products/get.md) | Product ID · `GET /v1/amazon/products/get` | Product | $0.0030/call |
| [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get.md) | Product ID · `GET /v1/amazon/products/stock/get` | Stock reading | $0.0150/call |
| [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list.md) | Product ID · `GET /v1/amazon/products/offers/list` | Seller offer list | $0.0020/call |
| [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list.md) | Product ID · `GET /v1/amazon/products/reviews/list` | Review list | $0.0030/call |
| [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending.md) | Keyword · `GET /v1/amazon/products/trending` | Product list | $0.0030/call |

### Shopping assistant (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get.md) | Question · `POST /v1/amazon/assistant/get` | AI answer and sources | $0.01356/call |

### Enhanced search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Amazon search results with sponsored slots](https://dataxapi.com/apis/amazon/enhanced/products/search.md) | Keyword · `GET /v1/amazon/enhanced/products/search` | Product and placement list | $0.00594/call |

## One real DataXAPI call: one ASIN, offers 13 times apart

The price on a product page says nothing of the sellers beside it. One call of `amazon.products.offers.list` for one ASIN ($0.0020) brought back 10 offers:

| Price | Offers | Condition |
| --- | --- | --- |
| $18.97 (the Buy Box seller's too) | 2 | New |
| $29.99 | 1 | New |
| $138.72 | 1 | Used, like new |
| $249.99 | 6 | New |

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## One real call: who is advertising on a search

`amazon.enhanced.products.search` with `summer running shoes` returned 104 products in one call, each with its position, price, rating and whether it is sponsored. The sponsored slots were at 4, 50, 99 and 104, the median price was $43.69, and 13 products had over 10,000 reviews. Run daily, it shows how your product and your rivals' ads move.

Recorded on 2026-12-18. Prices and results change; run it again for today's.

## What Amazon's own APIs give, and to whom

Amazon has two APIs, each for its own users. The Creators API, which takes over from the deprecated PA-API 5, is for affiliates: its prerequisites are an Amazon Associates account and, to access the product API through it, at least 10 qualifying sales in the past 30 days. It has four operations, search, items by ASIN, variations and browse nodes, and none returns review text.

The Selling Partner API is for sellers and vendors, under a seller account's authorisation: their own orders, shipments, payments and inventory, with some offer data by ASIN.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Current price of any product | Creators API, with 10 affiliate sales in the past 30 days | `amazon.products.get`, $0.0030 a call |
| Review text and stars | Not among the Creators API's four operations | `amazon.products.reviews.list`, $0.0030 a call |
| Every seller's offer | SP-API, with a seller account | `amazon.products.offers.list`, $0.0020 a call |
| Best Sellers of a category | None of the four operations is a ranking | `amazon.products.trending`, $0.0030 a call |

Read on 2026-12-22 in the platform's own documents: [Amazon: Creators API introduction and prerequisites](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) · [Amazon: registering for the Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/onboarding/register-for-creators-api) · [Amazon: what the Selling Partner API is](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api)

## Good to know before you call

- **Page sizes**: A list returns 10 to 250 items a page, depending on the endpoint. 1 of the 5 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 5 of the 8 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can I get Amazon prices without an Associates account?

Yes. Call `amazon.products.get` with an ASIN for $0.0030: title, description, current price, currency and images. Amazon's own Creators API asks for an Associates account and, for the product API, 10 qualifying sales in the past 30 days.

### What does watching 100 competing products cost?

One look at each ASIN a day is 3,000 calls a month: $9.00 for product details, or $6.00 for the sellers' offers.

### Can I see where my product ranks for a keyword?

Yes. `amazon.enhanced.products.search` gives each product's position and whether it is sponsored, up to 250 a call for $0.00594. Find your ASIN in the list and you have its rank.

### What Amazon data can I get through the API?

8 endpoints: products, assistant, enhanced. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Amazon API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/amazon/products/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Amazon API priced?

Per call, no subscription. From $0.0003 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to track Amazon competitors: price, sellers and rank](https://dataxapi.com/guides/track-amazon-competitor-prices.md)
- [How to source on 1688 and check what it sells for on Amazon](https://dataxapi.com/guides/source-on-1688-and-check-amazon-prices.md)
- [How to have AI compare prices across marketplaces](https://dataxapi.com/answers/compare-prices-across-marketplaces-with-ai.md)
- [Competitor price monitoring API: what a month costs](https://dataxapi.com/answers/competitor-price-monitoring-api.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [1688 image search API: find a seller from a photo](https://dataxapi.com/answers/1688-image-search-api.md)
- [Amazon product data API pricing: 5 services compared](https://dataxapi.com/compare/amazon-product-data-apis.md)
- [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/amazon/)
