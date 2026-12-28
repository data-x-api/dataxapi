# eBay API

DataXAPI searches eBay US by keyword: up to 60 live listings for $0.0003 a call, or up to 60 items that have sold, each with its price and sale date, for $0.0060 a call. No eBay developer account and no approval to wait for.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| eBay product search | Keyword · `GET /v1/ebay/products/search` | Product list | $0.0003/call |
| eBay sold listings | Keyword · `GET /v1/ebay/sold/list` | Product list | $0.0060/call |

Also known as: 易贝, ebay.com

## The 2 endpoints for eBay, and what each returns

- [eBay product search](https://dataxapi.com/apis/ebay/products/search.md): Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link, and with view=full the condition and the top of a price range.
- [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list.md): Search eBay items that have already sold: up to 60 a call, each with its sold price, currency and link, and with view=full the time of sale, the condition and whether an offer was accepted.

## Endpoints

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [eBay product search](https://dataxapi.com/apis/ebay/products/search.md) | Keyword · `GET /v1/ebay/products/search` | Product list | $0.0003/call |

### Sold items (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list.md) | Keyword · `GET /v1/ebay/sold/list` | Product list | $0.0060/call |

## One real DataXAPI call: what a Canon M50 sells for

`ebay.sold.list` with `canon eos m50` cost $0.0060 and returned 60 sales, all between December 12 and 17, from $50 to $650 with a median of $352.50. Bodies, kits and one broken camera are mixed in it; the answer “Does eBay have a sold listings API?” shows how to split them. The time of each sale is in `ext.sold_at` and its condition in `ext.condition`: add `view=full` to the request.

You can sort the same result on the page: the [eBay sold price checker](https://dataxapi.com/tools/ebay-sold-prices/), 3 searches a day free.

The live listings of the same keyword come from `ebay.products.search`, $0.0003 for up to 60. Set the two side by side and you see how far asking prices sit above sales.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## What eBay's own APIs give, and to whom

eBay has no open API for sold items. The Finding API, which could search completed listings, was replaced by the Browse API on February 4, 2025, and Browse searches items on sale. The one that gives sales, Marketplace Insights, is “restricted and not open to new users at this time”, in the words of eBay's documents.

The Buy APIs for live listings are open to try in the sandbox. In production they are for eBay partners: you apply through the eBay Partner Network, and the documents say approval is not guaranteed.

| What you need | The platform's own API | With DataXAPI |
| --- | --- | --- |
| Sold prices across eBay | Marketplace Insights, not open to new users | `ebay.sold.list`, $0.0060 a call, up to 60 sales |
| Search of live listings | Browse API, production use by approved partners | `ebay.products.search`, $0.0003 a call, up to 60 items |
| Before the first call | Developer account, an app, a business model to be reviewed | Sign up, take the key, call |

Read on 2026-12-22 in the platform's own documents: [eBay: API deprecation status](https://developer.ebay.com/develop/api-deprecation-status) · [eBay: Buy APIs requirements](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html) · [eBay: Buy API field filters (the Marketplace Insights restriction)](https://developer.ebay.com/api-docs/buy/static/ref-buy-browse-filters.html)

## Good to know before you call

- **Page sizes**: A list returns 60 items a page. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Is there an API for eBay sold prices?

eBay's own, Marketplace Insights, is not open to new users. `ebay.sold.list` takes a keyword and returns up to 60 sales a call, each with its price, currency, sale date and link, for $0.0060 a call.

### How do I price an item from sold listings?

Search the full model name once, split the results by title into single items, kits and faulty ones, and take the median of each group. To see a trend, run it daily and keep the results: 30 calls a month for one model come to $0.18.

### What do live prices for 1,000 models cost?

One search for each: 1,000 calls of `ebay.products.search` come to $0.30, and each brings back up to 60 live listings.

### What eBay data can I get through the API?

2 endpoints: products, sold. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the eBay API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/ebay/products/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the eBay API priced?

Per call, no subscription. From $0.0003 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Does eBay have a sold listings API? What works in 2026](https://dataxapi.com/answers/ebay-sold-listings-api.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis.md)

## Open-source tools on GitHub

- [Compare product prices across shops](https://github.com/data-x-api/ecommerce-data-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/ebay/)
