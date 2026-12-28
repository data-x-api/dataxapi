# Does eBay have a sold listings API? What works in 2026

eBay has none you can sign up for, but DataXAPI searches sold listings across the site by keyword: up to 60 a call with price and sale date, for $0.006. eBay's own Marketplace Insights API is not open to new users, the Finding API was retired in February 2025, and the Browse API covers items on sale only. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search eBay items that have already sold: up to 60 a call, each with its sold price, currency and link, and with view=full the time of sale | [`ebay.sold.list`](../apis/ebay/sold/list.md) | $0.006 a call |
| Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link | [`ebay.products.search`](../apis/ebay/products/search.md) | $0.0003 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which of eBay's APIs has sold prices?

The names sound alike; what you can do with them does not. Checked against eBay's own developer documents on December 22, 2026.

| API | What it searches | Can you use it now |
| --- | --- | --- |
| Finding API (findCompletedItems) | Completed listings, once | Retired February 4, 2025, replaced by the Browse API |
| Browse API | Items on sale | Open in the sandbox; production is for approved partners |
| Marketplace Insights API | Sales | “Restricted and not open to new users at this time” |

## Why not just average the sold prices?

Because one search brings back different things. On December 17 we searched `canon eos m50`: 60 sales in one call, all from December 12 to 17. The median of all is $352.50, yet the 12 with “body” in the title sold at a median of $289, the 28 with the 15-45mm lens at $375, and one marked Broken at $95. Split by title first, then take the median: that is a price you can use.

| Title says | Sold | Median | Lowest to highest |
| --- | --- | --- | --- |
| Body only | 12 | $289 | $207 to $355 |
| With the 15-45mm lens | 28 | $375 | $120 to $545 |
| All | 60 | $352.50 | $50 to $650 |

## How do you call it, and what comes back?

Send a keyword, and the fuller the better: `canon eos m50 body only` is cleaner than `m50`. Each item has its title, sold price, currency, images and link, and with `view=full` in the request, the time of sale in `ext.sold_at`, the condition in `ext.condition` and whether an offer was accepted in `ext.best_offer_accepted`.

Look at accepted offers apart: the buyer bargained, so the price shown can be above what was paid. 13 of the 60 sales above were accepted offers, at a median of $365; without them the other 47 have a median of $348.82. Price from those first and treat the offers as a ceiling.

Try one model first: the [eBay sold price checker](https://dataxapi.com/tools/ebay-sold-prices/?ref=gh-answers) works out the median and splits by condition, 3 searches a day free.

## What if you want months of history?

One call brings back up to 60 recent sales, so search once a day, keep each item by its ID, and a month shows you which way the price is going. One model for a month is 30 calls, $0.18; 100 models come to $18.00.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# eBay sold listings, $0.006 a call
npx dataxapi call ebay.sold.list 'query=canon eos m50' 'view=full'

# eBay product search, $0.0003 a call
npx dataxapi call ebay.products.search 'query=water bottle'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/ebay/sold/list" \
  --data-urlencode "query=canon eos m50" \
  --data-urlencode "view=full" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `ebay.sold.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "0dadf5cc-ce21-4931-94a8-fdb5ab0e3e5a",
  "data": {
    "items": [
      {
        "id": "1292777582385595",
        "url": "https://www.dataxapi.com/examples/1292777582385595",
        "title": "Canon eos m50 with carrying case",
        "price": "269.65",
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/9dee2a4b0ed8167f.jpg"
        ],
        "ext": {
          "sold_at": "2026-12-17T21:22:00.000Z",
          "best_offer_accepted": false,
          "condition": "Used - Good"
        }
      },
      // … 59 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 60
  },
  "warnings": [],
  "meta": {
    "capability": "ebay.sold.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:36:12.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.006",
      "currency": "USD",
      "balance_after": "9.994"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [eBay: API deprecation status](https://developer.ebay.com/develop/api-deprecation-status)
- [eBay: Buy APIs requirements](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html)
- [eBay: Buy API field filters](https://developer.ebay.com/api-docs/buy/static/ref-buy-browse-filters.html)

## Read next

- [One API for Amazon, Walmart, eBay and Etsy product data](one-api-for-amazon-walmart-ebay-temu-shopee.md)
- Guide: [How to get eBay sold listings data with an API](../guides/ebay-sold-listings-api.md)
- Guide: [How to track prices on Amazon, eBay, Walmart and Temu with one API](../guides/track-prices-amazon-ebay-walmart-temu.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/ebay-sold-listings-api/
