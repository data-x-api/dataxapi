# How to search TikTok Shop products and read their reviews

2 endpoints do it: TikTok Shop product search → TikTok Shop product reviews. The worked example below is 6 calls and costs $0.012 in all; a failed call is not charged.

You get the TikTok Shop products for a search term in the United States store, with price, rating and units sold, and the first buyers' reviews of the ones you pick: text, rating, variant bought and photos.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search the products of TikTok Shop in the United States by terms: title, current and original price, rating, units sold, shop | [`tiktok.shop.products.search`](../apis/tiktok/shop/products/search.md) | $0.002 a call |
| Get the first 10 buyers' reviews of a TikTok Shop product in the United States by the product's ID: text, rating, time, variant bought | [`tiktok.shop.products.reviews.list`](../apis/tiktok/shop/products/reviews/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search the US TikTok Shop for “yoga mat”, take the 5 products with the highest `metrics.sold` (leave out products without a sold count), get the first 10 reviews of each, and sum up what buyers like and dislike.

## What the recorded calls returned

- The product search: 23 products on one page and no next page, priced from $6.56 to $849.00.
- 3 of the 23 had no sold count and 13 had no rating; the best seller showed 1,232 sold.
- One product's reviews: 10, with no next page, all rated 5, 7 of them with photos.

## Step by step

### Step 1: TikTok Shop product search

Search the products by your term. Each item has `price`, `original_price`, `rating`, `metrics.sold` and `shop`; the next step takes its `id`. ([TikTok Shop product search](../apis/tiktok/shop/products/search.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.shop.products.search(query="yoga mat")
print(result["data"]["items"])
```

### Step 2: TikTok Shop product reviews

Get the reviews of each product you pick by its `id`, which is also the last segment of the product's link. Each review has `text`, `rating`, `variant`, `images` and `published_at`. ([TikTok Shop product reviews](../apis/tiktok/shop/products/reviews/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.shop.products.reviews.list(id="1732488007561286228")
print(result["data"]["items"])
```

## What the example costs

one search, then the reviews of 5 of the products found

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [TikTok Shop product search](../apis/tiktok/shop/products/search.md) | 1 | $0.002 | $0.002 |
| [TikTok Shop product reviews](../apis/tiktok/shop/products/reviews/list.md) | 5 | $0.002 | $0.01 |
| Total | 6 |  | $0.012 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Both endpoints read the United States store only.
- The search gives the first page of results only, as many products as that page holds (60 at most), with no cursor. For other products, change the search term.
- The reviews are the first 10 as the platform orders them, with no next page.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok Shop product search, $0.002 a call
npx dataxapi call tiktok.shop.products.search 'query=yoga mat'

# TikTok Shop product reviews, $0.002 a call
npx dataxapi call tiktok.shop.products.reviews.list 'id=1732488007561286228'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to search TikTok Shop for “yoga mat”, take the 5 products that sold the most, and sum up what buyers like and dislike in their reviews.

## Read next

- [TikTok Shop product data API without seller authorization](../answers/tiktok-shop-product-data-api.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/tiktok-shop-product-reviews/
