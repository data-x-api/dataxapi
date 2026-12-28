# Amazon product data API pricing: 5 services compared

At 10,000 product lookups a month, the lowest bill is $15 and the highest $99, and what sets the services apart is the monthly fee and whether you use it up. DataXAPI has no monthly fee: 10,000 offer lookups come to $20.00, 10,000 product details to $30.00, and if you make only 500, you pay $1.50. DataXAPI's endpoints here are from $0.0003 a call, and a failed call is not charged; what others do was checked on 2026-12-22, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up one Amazon US product by ASIN: title, description, current price, currency and every image | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 a call |
| List who else sells an ASIN: each seller's name, price, currency and condition, with the Buy Box offer first | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | $0.002 a call |
| Get the customer reviews on an Amazon product page by ASIN: text, star rating and date posted | [`amazon.products.reviews.list`](../apis/amazon/products/reviews/list.md) | $0.003 a call |
| Search Amazon US by keyword: up to 60 products a page, each with its ASIN, title, image and link, and with view=full the price shown | [`amazon.products.search`](../apis/amazon/products/search.md) | $0.0003 a call |
| See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 a call |
| Get the Amazon US Best Sellers of a category: products in rank order with price, review count and images | [`amazon.products.trending`](../apis/amazon/products/trending.md) | $0.003 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do 10,000 lookups a month cost?

Prices were read from each service's pricing page on December 22, 2026: what 10,000 lookups in a month cost, and what 500 do. At low volume the monthly fee is most of the bill.

| Service | 10,000 lookups | 500 lookups | How it charges |
| --- | --- | --- | --- |
| **DataXAPI** | Offers $20.00, details $30.00 | Offers $1.00, details $1.50 | By the call, no monthly fee |
| Oxylabs | $15 | $15 | From $15 a month, Amazon pages at $0.50 per 1,000 |
| OpenWeb Ninja | $25 | $2.50 | $25 a month for 10,000, or $0.005 a request |
| Rainforest API | $83 (billed yearly) | $23 (billed yearly) | By credits: $83 a month for 10,000, $23 for 500 |
| Canopy API | $99 | $4 | 100 a month free, then $0.01 each; $99 a month for 20,000 |

## Count what one call brings back, too

Beside the price of a call, look at how much it returns. A search page has up to 60 products for $0.0003; a search with rank and ad marks, up to 250 for $0.00594; a page of Best Sellers, 20 for $0.003. What one search answers does not need a lookup for each product.

## One product: its price, its offers and its reviews

On December 22, 2026 we made one call of each for the Logitech M185 mouse, ASIN `B004YAVF8I`. The price and a page of reviews for 100 products come to $0.60.

| What you want | Endpoint | What came back | A call |
| --- | --- | --- | --- |
| Price | `amazon.products.get` | $12.99, with title, description and images | $0.003 |
| Who sells it, for how much | `amazon.products.offers.list` | 11 offers: new from $12.99 (Amazon itself) up to $18.99, used from $8.05 | $0.002 |
| Review text | `amazon.products.reviews.list` | 10 in full with rating and date: 8 of five stars and 2 of four, the latest from December 2 | $0.003 |
| Review count and search rank | `amazon.enhanced.products.search` | Searching logitech m185 wireless mouse: 5th, not an ad, 46,400 reviews | $0.00594 |

## Who are Amazon's own APIs for?

The Creators API, which takes over from the deprecated PA-API 5, is for affiliates: its prerequisites are an Associates account and, for the product API, at least 10 qualifying sales in the past 30 days, and none of its four operations returns review text. The Selling Partner API needs a seller account's authorisation and mostly runs that seller's own store.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Amazon product details, $0.003 a call
npx dataxapi call amazon.products.get 'id=B004YAVF8I'

# Amazon seller offers, $0.002 a call
npx dataxapi call amazon.products.offers.list 'id=B004YAVF8I'

# Amazon product reviews, $0.003 a call
npx dataxapi call amazon.products.reviews.list 'id=B004YAVF8I'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/amazon/products/offers/list" \
  --data-urlencode "id=B004YAVF8I" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `amazon.products.offers.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "52e8f6ac-0493-4b2d-af2e-15c756fc2206",
  "data": {
    "items": [
      {
        "product_id": "1161070817334561",
        "id": null,
        "name": "Maya Chen",
        "price": "12.99",
        "currency": "USD",
        "condition": "New"
      },
      // … 10 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 11
  },
  "warnings": [],
  "meta": {
    "capability": "amazon.products.offers.list",
    "result_status": "complete",
    "fetched_at": "2026-12-22T09:55:41.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- Amazon: Creators API
- Oxylabs pricing
- OpenWeb Ninja Amazon data API
- Rainforest API pricing
- Canopy API

## Read next

- [Competitor price monitoring API: what a month costs](../answers/competitor-price-monitoring-api.md)
- [How to have AI compare prices across marketplaces](../answers/compare-prices-across-marketplaces-with-ai.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](../answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- Guide: [How to track prices on Amazon, eBay, Walmart and Temu with one API](../guides/track-prices-amazon-ebay-walmart-temu.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/amazon-product-data-apis/
