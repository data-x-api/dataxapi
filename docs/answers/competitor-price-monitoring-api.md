# Competitor price monitoring API: what a month costs

Look each product up by its ID on a schedule with DataXAPI, keep every price and compare: Amazon, JD.com, Temu, AliExpress and 1688 are covered. There is no monthly fee, you pay for the lookups: 100 Amazon products once a day come to $9.00 a month, or $6.00 to watch the sellers' offers, up to 50 a lookup. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up one Amazon US product by ASIN: title, description, current price, currency and every image | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 a call |
| List who else sells an ASIN: each seller's name, price, currency and condition, with the Buy Box offer first | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | $0.002 a call |
| See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 a call |
| Look up one JD.com product by ID: title, current price, every image and the shop's ID | [`jd.products.get`](../apis/jd/products/get.md) | $0.005 a call |
| Look up one Temu product by ID: title, price, review count, images and the shop selling it | [`temu.products.get`](../apis/temu/products/get.md) | $0.005 a call |
| Look up one AliExpress product by ID: title, description, price, review count, images and shop | [`aliexpress.products.get`](../apis/aliexpress/products/get.md) | $0.003 a call |
| Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 a call |
| Enter a Shopify store's domain and get up to 250 of its products in one call: title, price and images | [`shopify.sellers.products.list`](../apis/shopify/sellers/products/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do 100 products cost a month on each marketplace?

One look at each product a day, 30 days: 3,000 lookups.

| Marketplace | Endpoint | What a lookup shows | A month |
| --- | --- | --- | --- |
| Amazon | [`amazon.products.get`](../apis/amazon/products/get.md) | Current price, title, images | $9.00 |
| Amazon sellers | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | Up to 50 sellers' prices and conditions | $6.00 |
| JD.com | [`jd.products.get`](../apis/jd/products/get.md) | Current price, shop | $15.00 |
| Temu | [`temu.products.get`](../apis/temu/products/get.md) | Price, review count, shop | $15.00 |
| AliExpress | [`aliexpress.products.get`](../apis/aliexpress/products/get.md) | Price, review count, shop | $9.00 |
| 1688 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | Wholesale price, units sold; each variant's price with `view=full` | $15.00 |
| A Shopify store | [`shopify.sellers.products.list`](../apis/shopify/sellers/products/list.md) | Prices of up to 250 products in one call | $0.06 (once a day; a store of up to 250 in one call) |

## How do you spend less?

Three ways. Where one search shows them, do not look each up: a search on Amazon returns up to 250 products for $0.00594, with rank and ad marks. Sort products into tiers, the main rivals daily and the rest weekly. And look less often at what does not move: a price unchanged for a week can go to every other day. Set alerts apart, past 3% only, so nobody reads the same numbers daily.

## What should you keep from each lookup?

The product ID, the time, the price and its currency: those four are enough to draw the line. Where the seller is returned, keep it too. Keep the currency with the price, or numbers from two sites will be compared as if they were one. Note the name of a sale when there is one, so you can later tell a promotion from a real cut.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Amazon product details, $0.003 a call
npx dataxapi call amazon.products.get 'id=B004YAVF8I'

# Amazon seller offers, $0.002 a call
npx dataxapi call amazon.products.offers.list 'id=B004YAVF8I'

# Amazon search results with sponsored slots, $0.00594 a call
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/amazon/products/get" \
  --data-urlencode "id=B004YAVF8I" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `amazon.products.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "d813e7d9-1b47-416b-bd74-faef4bad6c76",
  "data": {
    "item": {
      "id": "1971674090369824",
      "url": "https://www.dataxapi.com/examples/1971674090369824",
      "title": "Merino wool hiking socks, 3 pairs",
      "description": "Cushioned sole, reinforced heel. Machine washable.",
      "price": "12.99",
      "currency": "USD",
      "images": [
        "https://images.dataxapi.com/examples/e490f381a633d554.jpg",
        "https://images.dataxapi.com/examples/6d6b094a4079bb0c.jpg",
        // … 8 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "amazon.products.get",
    "result_status": "complete",
    "fetched_at": "2026-12-22T09:55:43.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "original_price": "capability",
      "rating": "capability",
      "shop": "capability",
      "metrics": "capability"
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

- [Taobao, JD.com, 1688, Xianyu data API for non-sellers](taobao-jd-1688-xianyu-product-data-api.md)
- [How do I match a 1688 factory profile to its live product catalog?](1688-factory-profile-catalog-match.md)
- [How to have AI compare prices across marketplaces](compare-prices-across-marketplaces-with-ai.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](one-api-for-amazon-walmart-ebay-temu-shopee.md)
- Guide: [How to track prices on Amazon, eBay, Walmart and Temu with one API](../guides/track-prices-amazon-ebay-walmart-temu.md)
- Guide: [Taobao, 1688 and JD.com price API without a seller account, in English](../guides/taobao-1688-jd-prices-without-a-seller-account.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/competitor-price-monitoring-api/
