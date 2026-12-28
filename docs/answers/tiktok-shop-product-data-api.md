# TikTok Shop product data API without seller authorization

4 endpoints, no seller authorization: TikTok Shop's official API is for sellers and their partners to run their own shops, with the shop's authorization. To read any product, DataXAPI gets US-store products by search term, product ID or shop ID, with price, rating, units sold and reviews, at $0.002 a call. DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search the products of TikTok Shop in the United States by terms: title, current and original price, rating, units sold, shop | [`tiktok.shop.products.search`](../apis/tiktok/shop/products/search.md) | $0.002 a call |
| Get a TikTok Shop product in the United States by its ID: title, description, pictures, rating, reviews, units sold | [`tiktok.shop.products.get`](../apis/tiktok/shop/products/get.md) | $0.002 a call |
| Get the first 10 buyers' reviews of a TikTok Shop product in the United States by the product's ID: text, rating, time, variant bought | [`tiktok.shop.products.reviews.list`](../apis/tiktok/shop/products/reviews/list.md) | $0.002 a call |
| Get a page of the products a TikTok Shop seller in the United States has on sale by the seller's ID: title, current and original price | [`tiktok.shop.sellers.products.list`](../apis/tiktok/shop/sellers/products/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which endpoint gives what?

A product page's price runs about a shipping fee above the list's and the search's; take the list price from search. The US store only, at present.

| Endpoint | Takes | Gives |
| --- | --- | --- |
| `tiktok.shop.products.search` | A search term | Title, price and list price, rating, units sold, shop |
| `tiktok.shop.products.get` | Product ID (the link's last part) | Description, images, rating, reviews, units sold, the page's price and shipping fee, and the shop's rating, followers and products on sale |
| `tiktok.shop.products.reviews.list` | Product ID | The first 10 reviews: text, rating, time, variant, photos |
| `tiktok.shop.sellers.products.list` | Shop ID | The shop's products on sale, 20 a page |

## How many calls for product research?

5 search terms, one page each, about 240 products, are 5 calls; 30 picked for detail and reviews add 60. Each is $0.002; a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok Shop product search, $0.002 a call
npx dataxapi call tiktok.shop.products.search 'query=yoga mat'

# TikTok Shop product detail, $0.002 a call
npx dataxapi call tiktok.shop.products.get 'id=1732488007561286228'

# TikTok Shop product reviews, $0.002 a call
npx dataxapi call tiktok.shop.products.reviews.list 'id=1732488007561286228'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search the TikTok Shop US store for yoga mat, take the 20 best sellers, get each one's detail and first 10 reviews, and sum up what the bad reviews complain about

## Read next

- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-shop-product-data-api/
