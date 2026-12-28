# One API for Amazon, Walmart, eBay and Etsy product data

Yes. One DataXAPI key searches Amazon, Walmart, eBay, Etsy, Temu, Shopee and AliExpress, and each search returns titles, links and images, with prices read almost the same way. The same words on all seven, once each, come to $0.03124. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 a call |
| Search Walmart US by keyword: title, current and original price, rating, review count, seller, image and item ID, about 40 products a call | [`walmart.products.search`](../apis/walmart/products/search.md) | $0.003 a call |
| Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link | [`ebay.products.search`](../apis/ebay/products/search.md) | $0.0003 a call |
| Search Etsy listings by keyword: title, price, currency, images, and the shop's name and ID | [`etsy.products.search`](../apis/etsy/products/search.md) | $0.002 a call |
| Search Temu by keyword: up to 40 products a call with price, review count, images and product ID | [`temu.products.search`](../apis/temu/products/search.md) | $0.003 a call |
| Search Shopee Singapore by keyword: product ID, shop ID, price and images | [`shopee.products.search`](../apis/shopee/products/search.md) | $0.015 a call |
| Search AliExpress by keyword: up to 60 products a call with price, images, shop name and product ID | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | $0.002 a call |
| Search eBay items that have already sold: up to 60 a call, each with its sold price, currency and link, and with view=full the time of sale | [`ebay.sold.list`](../apis/ebay/sold/list.md) | $0.006 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each marketplace give?

All take a keyword, with no developer account at any of them. Prices come in the marketplace's own currency, so convert before you compare.

| Marketplace | Search endpoint | Site and currency | Most in a call | A call |
| --- | --- | --- | --- | --- |
| Amazon | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | US, USD | 250, with rank and ad marks | $0.00594 |
| Walmart | [`walmart.products.search`](../apis/walmart/products/search.md) | US, USD | About 40, with ratings, review counts and sellers | $0.003 |
| eBay | [`ebay.products.search`](../apis/ebay/products/search.md) | US, USD | 60 on sale, with the condition in `view=full` | $0.0003 |
| Etsy | [`etsy.products.search`](../apis/etsy/products/search.md) | USD | 12, with the shop | $0.002 |
| Temu | [`temu.products.search`](../apis/temu/products/search.md) | US, USD | 40, with review counts | $0.003 |
| Shopee | [`shopee.products.search`](../apis/shopee/products/search.md) | Singapore, SGD | 20, with the shop's ID | $0.015 |
| AliExpress | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | USD | 60 | $0.002 |

## Tested: one Logitech M185 on seven marketplaces

On December 22, 2026 we searched `logitech m185 wireless mouse` once on each (`logitech m185` on Shopee), and kept the listings that name the M185, for one new mouse with a price: no multi-packs, cases, renewed or used ones. eBay's condition is read from `ext.condition`; at the others we went by “renewed” or “used” in the title.

| Marketplace | Returned | Named M185 | One, new | Lowest | Median |
| --- | --- | --- | --- | --- | --- |
| Temu | 20 | 12 | 7 | $5.72 | $11.37 |
| eBay, on sale | 60 | 45 | 17 | $8.92 | $13.88 |
| Amazon | 158 | 30 | 10 | $12.99 | $14.93 |
| Walmart | 20 | 10 | 9 | $12.99 | $16.99 |
| Shopee Singapore | 20 | 16 | 14 | S$17.65 | S$23.00 |
| AliExpress | 60 | 5 | 0: parts and cases | — | — |
| Etsy | 11 | 1 | 0: a custom one | — | — |

## Why not take the lowest price in the results?

Because a search returns whatever is related. eBay's lowest with M185 in the title is $3.97, a mouse with no receiver; Amazon's, at $9.99, is a travel case. Keep the model first, then one new item, and what is left can be compared. An AI does this well once the rules are in the prompt.

Once you know which products to watch, Amazon, Temu, AliExpress and Etsy can be looked up by product ID, and eBay's sold prices are a call of their own at $0.006.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Amazon search results with sponsored slots, $0.00594 a call
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'

# Walmart product search, $0.003 a call
npx dataxapi call walmart.products.search 'query=wireless mouse'

# eBay product search, $0.0003 a call
npx dataxapi call ebay.products.search 'query=water bottle'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/temu/products/search" \
  --data-urlencode "query=wireless mouse" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `temu.products.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "5020b3a5-4984-4ba8-a6b7-61e582442413",
  "data": {
    "items": [
      {
        "id": "1346246349172671",
        "url": "https://www.dataxapi.com/examples/1346246349172671",
        "title": "Wireless mouse, everyday edition",
        "price": "6.41",
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/a400f9e92b7b0724.jpg"
        ],
        "metrics": { "reviews": 125 }
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "temu.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:35:48.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "metrics.sold": "capability",
      "shop": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How to have AI compare prices across marketplaces](compare-prices-across-marketplaces-with-ai.md)
- [Does eBay have a sold listings API? What works in 2026](ebay-sold-listings-api.md)
- [Competitor price monitoring API: what a month costs](competitor-price-monitoring-api.md)
- Guide: [How to get eBay sold listings data with an API](../guides/ebay-sold-listings-api.md)
- Guide: [How to track prices on Amazon, eBay, Walmart and Temu with one API](../guides/track-prices-amazon-ebay-walmart-temu.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee/
