# Taobao, JD.com, 1688, Xianyu data API for non-sellers

Yes. Once you sign up, DataXAPI searches Taobao and Tmall, JD.com, 1688 and Xianyu by keyword, with no shop and no app on any of their open platforms. One keyword on all four comes to $0.072; one product by its ID, on JD.com or 1688, is $0.005. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Taobao and Tmall by keyword: title, price in CNY, images, shop name and product ID | [`taobao.products.search`](../apis/taobao/products/search.md) | $0.03 a call |
| Search JD.com by keyword: 20 products a page with price, review count, shop and product ID | [`jd.products.search`](../apis/jd/products/search.md) | $0.02 a call |
| Search 1688 wholesale offers by keyword: up to 60 a page with CNY price, seller and offer ID, each offer once | [`alibaba_1688.products.search`](../apis/alibaba_1688/products/search.md) | $0.002 a call |
| Search second-hand listings on Xianyu (Goofish) by keyword: 20 a call with asking price, images, ID and link | [`xianyu.products.search`](../apis/xianyu/products/search.md) | $0.02 a call |
| List what one Taobao shop sells by its shop ID, up to 20 a call: title, list price, images and product ID | [`taobao.sellers.products.list`](../apis/taobao/sellers/products/list.md) | $0.015 a call |
| Look up one JD.com product by ID: title, current price, every image and the shop's ID | [`jd.products.get`](../apis/jd/products/get.md) | $0.005 a call |
| List the variants of a JD.com product by ID: name, price and whether each is in stock | [`jd.products.skus.list`](../apis/jd/products/skus/list.md) | $0.025 a call |
| Page through the buyer reviews of a JD.com product: text, rating and date, up to 10 a page | [`jd.products.reviews.list`](../apis/jd/products/reviews/list.md) | $0.02 a call |
| Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 a call |
| Find similar offers on 1688 from the link of a product photo: the 5 closest, with price, seller and offer ID | [`alibaba_1688.products.image.search`](../apis/alibaba_1688/products/image/search.md) | $0.015 a call |
| Look up one Xianyu (Goofish) listing by ID: asking price, the seller's description and images, and with view=full whether shipping is free | [`xianyu.products.get`](../apis/xianyu/products/get.md) | $0.015 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each platform give, and for how much?

Prices are in yuan. Every search result on all four has its product ID and link, so tomorrow's can be matched to today's. The counts are the most one call returns.

| What you want | Endpoint | What a call returns | A call |
| --- | --- | --- | --- |
| Search Taobao and Tmall | [`taobao.products.search`](../apis/taobao/products/search.md) | Up to 20: title, price, images, shop | $0.03 |
| What a Taobao shop sells | [`taobao.sellers.products.list`](../apis/taobao/sellers/products/list.md) | Up to 20: title, list price, image | $0.015 |
| Search JD.com | [`jd.products.search`](../apis/jd/products/search.md) | Up to 20 a page, with review counts and the shop | $0.02 |
| One JD.com product's price | [`jd.products.get`](../apis/jd/products/get.md) | Title, current price, every image | $0.005 |
| JD.com variant prices and stock | [`jd.products.skus.list`](../apis/jd/products/skus/list.md) | Up to 5 variants: name, price, in stock or not | $0.025 |
| JD.com buyer reviews | [`jd.products.reviews.list`](../apis/jd/products/reviews/list.md) | Up to 10 a page: text, rating, date | $0.02 |
| Search 1688 | [`alibaba_1688.products.search`](../apis/alibaba_1688/products/search.md) | Up to 60 a page; `view=full` adds the minimum order where the offer states one | $0.002 |
| One 1688 offer | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | Price, images, shop, number sold; `view=full` adds the minimum order, variant prices and stock, ship-from and shipping fee where the offer states them | $0.005 |
| Search Xianyu listings | [`xianyu.products.search`](../apis/xianyu/products/search.md) | Up to 20: title, asking price, images | $0.02 |
| One Xianyu listing | [`xianyu.products.get`](../apis/xianyu/products/get.md) | Asking price, the seller's description, images | $0.015 |

## Who are the platforms' own APIs for?

To run your own store's goods, stock and orders, use the official ones. To read other shops' products and prices, look here first:

| Platform | Who the official API serves | Keyword search of the whole site |
| --- | --- | --- |
| Taobao and Tmall | Merchants and their software; affiliates have a set of their own | The product API's document says none is offered at present; the affiliate one covers promoted goods only |
| JD.com | The developer centre serves merchants, JD Union affiliates | In JD Union, with advanced permission |
| 1688 | Software that links a store. Data that is not public needs a member's authorisation, with an access token that lasts 10 hours | With an app and the permission for it |
| Xianyu | Service providers and merchants with a Xianyu shop | Not among its abilities |

## Tested: how prices for a Logitech M185 search compare

On December 23, 2026 we searched “罗技M185 无线鼠标” (Logitech M185 wireless mouse) once on each, for $0.072, and kept the listings with M185 in the title. Accessories, other models and used items are still among them, so this is the spread of a search, not one mouse compared:

| Platform | Returned | Named M185 | Lowest | Median |
| --- | --- | --- | --- | --- |
| JD.com | 20 | 13 | ¥61.20 | ¥94 |
| 1688 | 60 | 20 | ¥9 | ¥38.85 |
| Taobao and Tmall | 20 | 19 | ¥19 | ¥34 |
| Xianyu (asking prices, new and used) | 20 | 20 | ¥12 | ¥18.88 |

## How do you get from a search to true matches?

Do not start from the lowest price: it is often something else. The ¥9 on 1688 is another mouse with M185 in its title, the ¥19 ones on Taobao include a receiver sold alone, and two of the three at ¥12 on Xianyu come without a receiver. Filter titles by the model, read the median for the rough price level, then open the links, check the variant, and keep the product IDs of the true matches. From then on, look those up by ID on JD.com, 1688 and Xianyu; on Taobao, run the same search each day and match by product ID the items that appear both times.

## How do you get 1688 minimum orders and variant prices in bulk?

A search gives the offer IDs, a lookup gives each variant's price. Two pages of search give up to 120 IDs; drop the repeats and look up each, for at most $0.604. Add `view=full` to the lookup: the minimum order is in `ext.minimum_order`, and each variant's price and stock in `ext.variants`. An offer that states no minimum or shipping fee leaves it empty, so do not count it as 0. With only a photo of the product, `alibaba_1688.products.image.search` finds the 5 closest offers for $0.015.

## Can you search in English?

On 1688, yes: on December 22 “wireless mouse” and “无线鼠标” returned the same 60 offers, with titles in English. Taobao takes English too, but finds different goods: the two searches gave 20 and 17 items with none in common, because English finds listings with English in the title. For what shoppers in China see, search Taobao in Chinese.

## What does a daily price check cost a month?

One keyword on all four, once a day for 30 days: $2.16. A fixed list of 100 JD.com products, once a day: $15.00; 100 offers on 1688: $15.00. A new account has $0.10 of free credit, enough for one search on all four, with no card. Errors are not charged. With the MCP server connected, you can also ask Claude, Cursor or another AI assistant to search and compare: name the model and say “new, single items only”.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Taobao product search, $0.03 a call
npx dataxapi call taobao.products.search 'query=保温杯'

# JD.com product search, $0.02 a call
npx dataxapi call jd.products.search 'query=华为手机'

# 1688 product search, $0.002 a call
npx dataxapi call alibaba_1688.products.search 'query=数据线'

# JD.com product search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call jd.products.search 'query=华为手机' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/taobao/products/search" \
  --data-urlencode "query=保温杯" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `taobao.products.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "4cdfc67d-e012-4a8b-a5e4-d35444818baa",
  "data": {
    "items": [
      {
        "id": "1390414548271301",
        "url": "https://www.dataxapi.com/examples/1390414548271301",
        "title": "保温杯 经典款",
        "price": "169",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/154575643d2597f6.jpg",
          "https://images.dataxapi.com/examples/c576d1ec1d3f3b95.jpg",
          // … 2 more
        ],
        "shop": { "name": "小满生活馆" }
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "taobao.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:37:01.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.03",
      "currency": "USD",
      "balance_after": "9.97"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-23.

- Taobao open platform: taobao.products.search
- Taobao affiliates: product details API
- JD Union open platform: list of APIs
- 1688 open platform: API authorisation
- Xianyu open platform

## Read next

- [Competitor price monitoring API: what a month costs](competitor-price-monitoring-api.md)
- [How do I match a 1688 factory profile to its live product catalog?](1688-factory-profile-catalog-match.md)
- Guide: [Taobao, 1688 and JD.com price API without a seller account, in English](../guides/taobao-1688-jd-prices-without-a-seller-account.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/
