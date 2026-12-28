# How to have AI compare prices across marketplaces

Give the AI one source that reads them all, and say how to compare. With DataXAPI's MCP server in Claude, ChatGPT or Cursor, one sentence searches 6 marketplaces, Amazon, Walmart, Temu, AliExpress, Etsy and Shopee, for $0.03094 in all. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 a call |
| Search Walmart US by keyword: title, current and original price, rating, review count, seller, image and item ID, about 40 products a call | [`walmart.products.search`](../apis/walmart/products/search.md) | $0.003 a call |
| Search Temu by keyword: up to 40 products a call with price, review count, images and product ID | [`temu.products.search`](../apis/temu/products/search.md) | $0.003 a call |
| Search AliExpress by keyword: up to 60 products a call with price, images, shop name and product ID | [`aliexpress.products.search`](../apis/aliexpress/products/search.md) | $0.002 a call |
| Search Etsy listings by keyword: title, price, currency, images, and the shop's name and ID | [`etsy.products.search`](../apis/etsy/products/search.md) | $0.002 a call |
| Search Shopee Singapore by keyword: product ID, shop ID, price and images | [`shopee.products.search`](../apis/shopee/products/search.md) | $0.015 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## First: does the same word mean the same goods everywhere?

On one day we ran the same word on several. The table shows the price band each returned, not one product compared: a wireless mouse has a median on Temu about a third of Walmart's, but the goods differ, 8 of Walmart's 20 being Logitech and 4 of Temu's 10 Acer; and every water bottle on Etsy is personalised, so it cannot be set beside AliExpress's. See that first, then pick one model and compare it.

| Search | Marketplace | Returned | Median price | Lowest to highest |
| --- | --- | --- | --- | --- |
| wireless mouse | Temu | 10 | $5.75 | $1.99 to $25.96 |
| wireless mouse | Walmart | 20 | $17.41 | $8.27 to $78.94 |
| wireless mouse | Shopee Singapore | 20 | S$63.88 | S$4.91 to S$199 |
| water bottle | AliExpress | 60 | $1.52 | $0.33 to $208.48 |
| water bottle | Etsy | 11 | $23.61 | $8.50 to $47.40 |

## What to paste to your AI

“Use DataXAPI to search Logitech M185 on Amazon, Walmart, Temu and AliExpress, once each. Keep only single new items with that model in the title, no bundles, accessories or used ones. Convert prices to US dollars at today's rate and give me one table with a link on each row. Where a marketplace does not have it, say so; do not fill in a similar one. Spend no more than $0.05.”

Three parts of it matter. It names the full model and asks for “not there” where it is not, so the AI does not fill in a look-alike. It asks for one currency. And it sets a spending limit, which the agent then passes with each call.

## What does the AI do with that sentence?

With the MCP server connected, the AI has a few new tools and uses them in turn. Here is Walmart, with what came back on December 22, 2026:

| Step | Tool and what it sends | What comes back |
| --- | --- | --- |
| 1. Find the endpoint | `find`: search products by keyword on Walmart | `walmart.products.search`, its parameters and price; this step is free |
| 2. Search one | `call`: `walmart.products.search` with `query` logitech m185 wireless mouse and `max_price` 0.01 | 20 products with title, price, currency and link; $0.003 |
| 3. Search the next | `call` again with another endpoint | The same field names, so it all goes in one table |
| 4. Match the model | The AI applies your rules to the titles | Of 20, 10 name the M185 and 9 are one new mouse with a price; the lowest is $12.99 |

## Are the fields the same, or does each need its own code?

The main ones are the same: the title in `title`, the price in `price`, its currency in `currency` and the link in `url`, so one parser reads them all. A shop or a review count comes where the marketplace gives one. Prices come in the marketplace's own currency: convert them before comparing across countries.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Amazon search results with sponsored slots, $0.00594 a call
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'

# Walmart product search, $0.003 a call
npx dataxapi call walmart.products.search 'query=wireless mouse'

# Temu product search, $0.003 a call
npx dataxapi call temu.products.search 'query=wireless mouse'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/walmart/products/search" \
  --data-urlencode "query=wireless mouse" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `walmart.products.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "3a1029ee-4d72-4a77-99d1-bc17a48b4c07",
  "data": {
    "items": [
      {
        "id": "1434656856297470",
        "url": "https://www.dataxapi.com/examples/1434656856297470",
        "title": "Wireless mouse with carrying case",
        "price": "12.99",
        "original_price": null,
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/f3fd26f47fdd75cf.jpg"
        ],
        "rating": 4.6,
        "metrics": { "reviews": 2082 },
        "shop": { "name": "Summit Gear Shop" }
      },
      // … 46 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 47
  },
  "warnings": [],
  "meta": {
    "capability": "walmart.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-24T00:34:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "shop.id": "capability",
      "metrics.sold": "capability"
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

- [One API for Amazon, Walmart, eBay and Etsy product data](one-api-for-amazon-walmart-ebay-temu-shopee.md)
- [Competitor price monitoring API: what a month costs](competitor-price-monitoring-api.md)
- Guide: [How to track prices on Amazon, eBay, Walmart and Temu with one API](../guides/track-prices-amazon-ebay-walmart-temu.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/compare-prices-across-marketplaces-with-ai/
