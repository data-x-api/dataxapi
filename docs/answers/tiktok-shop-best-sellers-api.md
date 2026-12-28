# TikTok Shop best sellers API: official or no seller account

With a TikTok Shop seller's authorisation you can use the official Bestsellers API, out since April 2026: the top 100, with GMV as a range. Without one, DataXAPI gives a market's best-selling products with units sold, price and shop for $0.002 a call, for Malaysia, Thailand, the Philippines, Singapore and Vietnam. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the best-selling TikTok Shop products of a market with units sold, price and shop: Malaysia, Thailand, the Philippines | [`tiktok.shop.products.trending`](../apis/tiktok/shop/products/trending.md) | $0.002 a call |
| List TikTok Shop products by market and category ID: units sold, price, shop and images | [`tiktok.shop.categories.products.list`](../apis/tiktok/shop/categories/products/list.md) | $0.002 a call |
| Get a market's whole TikTok Shop category tree in one call: category ID, name and parent | [`tiktok.shop.categories.list`](../apis/tiktok/shop/categories/list.md) | $0.002 a call |
| Look up a TikTok creator's shop by username: followers, products promoted and total units sold | [`tiktok.shop.creators.get`](../apis/tiktok/shop/creators/get.md) | $0.0015 a call |
| List the products in a TikTok creator's showcase by username: title, price, images and shop ID | [`tiktok.shop.creators.products.list`](../apis/tiktok/shop/creators/products/list.md) | $0.0025 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does the official API give?

On April 14, 2026 TikTok Shop released four Bestsellers APIs; until then the rankings could only be seen in Seller Center. They return the top 100 products, creators, videos and LIVE sessions in the authorised seller's market.

|  | Official Bestsellers API | DataXAPI |
| --- | --- | --- |
| Who can use it | Providers and sellers granted the Bestsellers scope | Anyone who signs up |
| Which market | The authorised seller's | Malaysia, Thailand, Philippines, Singapore or Vietnam, your choice |
| Sales figure | A GMV range, no exact figure | Units sold |
| Period | 1, 7 or 30 days | The ranking at the time you call |

## One real call: what sells in Malaysia

On December 17 the Malaysia ranking held 20 products with 1.53 million units sold in all between them, at a median price of RM12.55. The top sellers were not electronics but plus-size bras, a book and a SIM card:

| Product | Sold | Price |
| --- | --- | --- |
| Plus-size bra, sizes 34 to 52 | 463,866 | RM9.10 |
| Book: Surat Cinta Dari Tuhan | 217,279 | RM47.10 |
| TuneTalk 5G SIM card | 155,767 | RM6.00 |
| Ladies' comfort sandals (LIVE special) | 95,801 | RM44.00 |
| Thai elephant pants | 94,541 | RM6.77 |

## What about one category?

Get the market's category tree with `tiktok.shop.categories.list` (240 categories in one call for Malaysia), pick an ID, and list its products with `tiktok.shop.categories.products.list`. 30 categories a day for a month come to $1.80.

When you know which creator sells it, their username opens the showcase in `tiktok.shop.creators.products.list` and the units sold in all in `tiktok.shop.creators.get`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok Shop best sellers, $0.002 a call
npx dataxapi call tiktok.shop.products.trending 'region=MY'

# TikTok Shop category products, $0.002 a call
npx dataxapi call tiktok.shop.categories.products.list 'region=MY' 'category_id=601450'

# TikTok Shop categories, $0.002 a call
npx dataxapi call tiktok.shop.categories.list 'region=MY'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/shop/products/trending" \
  --data-urlencode "region=MY" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `tiktok.shop.products.trending` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "9ae3f0fb-d327-4181-840b-e048b1216a79",
  "data": {
    "items": [
      {
        "id": "1758932331206991303",
        "url": "https://shop.tiktok.com/view/product/1758932331206991303",
        "title": "Insulated water bottle, 750 ml",
        "price": "20.94",
        "currency": "USD",
        "images": [
          "https://p16-sign-va.tiktokcdn.com/tos-maliva-p-0068/9c13c03f64f96e3718b7~c5_720x720.jpeg",
          "https://p16-sign-va.tiktokcdn.com/tos-maliva-p-0068/8797c9505e6419e91e61~c5_720x720.jpeg"
        ],
        "metrics": { "sold": 12263 },
        "shop": {
          "id": "1752341384498018757",
          "name": "Lumen Outdoor Store"
        }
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
    "capability": "tiktok.shop.products.trending",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:36:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "metrics.reviews": "capability"
    },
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

- [TikTok Shop Partner Center: Bestsellers Analytics Open API launch](https://partner.tiktokshop.com/docv2/page/3dk9557y)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-shop-best-sellers-api/
