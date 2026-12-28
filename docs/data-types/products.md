# Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more

Search products and read one product's price, sales and reviews: DataXAPI has 36 such endpoints on 17 platforms, from $0.0003 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to compare prices, research products, watch competitors' prices and read what buyers say.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| TikTok | [TikTok Shop product detail](../apis/tiktok/shop/products/get.md) | `tiktok.shop.products.get` | $0.002 a call |
| TikTok | [TikTok Shop product reviews](../apis/tiktok/shop/products/reviews/list.md) | `tiktok.shop.products.reviews.list` | $0.002 a call |
| TikTok | [TikTok Shop product search](../apis/tiktok/shop/products/search.md) | `tiktok.shop.products.search` | $0.002 a call |
| TikTok | [TikTok Shop seller products](../apis/tiktok/shop/sellers/products/list.md) | `tiktok.shop.sellers.products.list` | $0.002 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu product detail](../apis/xiaohongshu/shop/products/get.md) | `xiaohongshu.shop.products.get` | $0.02 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu product reviews](../apis/xiaohongshu/shop/products/reviews/list.md) | `xiaohongshu.shop.products.reviews.list` | $0.02 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu product search](../apis/xiaohongshu/shop/products/search.md) | `xiaohongshu.shop.products.search` | $0.02 a call |
| Douyin | [Douyin product search](../apis/douyin/shop/products/search.md) | `douyin.shop.products.search` | $0.025 a call |
| Douyin | [Douyin product detail](../apis/douyin/shop/products/get.md) | `douyin.shop.products.get` | $0.025 a call |
| Douyin | [Douyin product reviews](../apis/douyin/shop/products/reviews/list.md) | `douyin.shop.products.reviews.list` | $0.025 a call |
| 1688 | [1688 product details](../apis/alibaba_1688/products/get.md) | `alibaba_1688.products.get` | $0.005 a call |
| 1688 | [1688 product reviews](../apis/alibaba_1688/products/reviews/list.md) | `alibaba_1688.products.reviews.list` | $0.015 a call |
| 1688 | [1688 product search](../apis/alibaba_1688/products/search.md) | `alibaba_1688.products.search` | $0.002 a call |
| AliExpress | [AliExpress product details](../apis/aliexpress/products/get.md) | `aliexpress.products.get` | $0.003 a call |
| AliExpress | [AliExpress product reviews](../apis/aliexpress/products/reviews/list.md) | `aliexpress.products.reviews.list` | $0.003 a call |
| AliExpress | [AliExpress product search](../apis/aliexpress/products/search.md) | `aliexpress.products.search` | $0.002 a call |
| Amazon | [Amazon product details](../apis/amazon/products/get.md) | `amazon.products.get` | $0.003 a call |
| Amazon | [Amazon product reviews](../apis/amazon/products/reviews/list.md) | `amazon.products.reviews.list` | $0.003 a call |
| Amazon | [Amazon product search](../apis/amazon/products/search.md) | `amazon.products.search` | $0.0003 a call |
| JD.com | [JD.com product details](../apis/jd/products/get.md) | `jd.products.get` | $0.005 a call |
| JD.com | [JD.com product reviews](../apis/jd/products/reviews/list.md) | `jd.products.reviews.list` | $0.02 a call |
| JD.com | [JD.com product search](../apis/jd/products/search.md) | `jd.products.search` | $0.02 a call |
| Xianyu | [Xianyu listing details](../apis/xianyu/products/get.md) | `xianyu.products.get` | $0.015 a call |
| Xianyu | [Xianyu product search](../apis/xianyu/products/search.md) | `xianyu.products.search` | $0.02 a call |
| Etsy | [Etsy listing details](../apis/etsy/products/get.md) | `etsy.products.get` | $0.0003 a call |
| Etsy | [Etsy product search](../apis/etsy/products/search.md) | `etsy.products.search` | $0.002 a call |
| Taobao | [Taobao product search](../apis/taobao/products/search.md) | `taobao.products.search` | $0.03 a call |
| Taobao | [Taobao shop products](../apis/taobao/sellers/products/list.md) | `taobao.sellers.products.list` | $0.015 a call |
| Temu | [Temu product details](../apis/temu/products/get.md) | `temu.products.get` | $0.005 a call |
| Temu | [Temu product search](../apis/temu/products/search.md) | `temu.products.search` | $0.003 a call |
| Alibaba.com | [Alibaba.com product search](../apis/alibaba/products/search.md) | `alibaba.products.search` | $0.002 a call |
| eBay | [eBay product search](../apis/ebay/products/search.md) | `ebay.products.search` | $0.0003 a call |
| Dewu | [Dewu (POIZON) product price](../apis/dewu/products/get.md) | `dewu.products.get` | $0.015 a call |
| Shopee | [Shopee product search](../apis/shopee/products/search.md) | `shopee.products.search` | $0.015 a call |
| Walmart | [Walmart product search](../apis/walmart/products/search.md) | `walmart.products.search` | $0.003 a call |
| Google Search | [Google Shopping search](../apis/google_search/products/search.md) | `google_search.products.search` | $0.001 a call |

## What each one returns

- **TikTok Shop product detail**: Get a TikTok Shop product in the United States by its ID: title, description, pictures, rating, reviews, units sold, the shop with its rating, followers and products on sale, and the price and shipping fee its page shows.
- **TikTok Shop product reviews**: Get the first 10 buyers' reviews of a TikTok Shop product in the United States by the product's ID: text, rating, time, variant bought, pictures.
- **TikTok Shop product search**: Search the products of TikTok Shop in the United States by terms: title, current and original price, rating, units sold, shop.
- **TikTok Shop seller products**: Get a page of the products a TikTok Shop seller in the United States has on sale by the seller's ID: title, current and original price, rating, reviews, units sold.
- **Xiaohongshu product detail**: Get a product of Xiaohongshu's shop by its ID: title, current and original price in yuan, pictures, rating, reviews, shop.
- **Xiaohongshu product reviews**: Get the first page of buyers' reviews of a product of Xiaohongshu's shop by the product's ID: text, rating, variant bought, pictures, likes.
- **Xiaohongshu product search**: Search the products of Xiaohongshu's shop by terms: title, current and original price in yuan, units sold, picture, shop.
- **Douyin product search**: Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID).
- **Douyin product detail**: Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from.
- **Douyin product reviews**: Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply.
- **Alibaba.com product search**: Search Alibaba.com by keyword: quoted price, seller and images, up to 25 a call, and with view=full the minimum order.
- **1688 product details**: Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order, each variant's price and stock, ship-from and shipping fee.
- **1688 product reviews**: Get buyer reviews of a 1688 offer by ID or link: text, rating, the variant bought and date.
- **1688 product search**: Search 1688 wholesale offers by keyword: up to 60 a page with CNY price, seller and offer ID, each offer once, and with view=full the minimum order.
- **AliExpress product details**: Look up one AliExpress product by ID: title, description, price, review count, images and shop.
- **AliExpress product reviews**: Page through the buyer reviews of an AliExpress product: text, star rating and date, 20 a page.
- **AliExpress product search**: Search AliExpress by keyword: up to 60 products a call with price, images, shop name and product ID.
- **Amazon product details**: Look up one Amazon US product by ASIN: title, description, current price, currency and every image.
- **Amazon product reviews**: Get the customer reviews on an Amazon product page by ASIN: text, star rating and date posted.
- **Amazon product search**: Search Amazon US by keyword: up to 60 products a page, each with its ASIN, title, image and link, and with view=full the price shown.
- **eBay product search**: Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link, and with view=full the condition and the top of a price range.
- **Dewu (POIZON) product price**: Look up one Dewu (POIZON) product by ID: title, images and its lowest price in CNY, and with view=full the highest of the style.
- **Xianyu listing details**: Look up one Xianyu (Goofish) listing by ID: asking price, the seller's description and images, and with view=full whether shipping is free.
- **Etsy listing details**: Look up one Etsy listing by its ID: title, base price, currency and every image.
- **Etsy product search**: Search Etsy listings by keyword: title, price, currency, images, and the shop's name and ID.
- **JD.com product details**: Look up one JD.com product by ID: title, current price, every image and the shop's ID.
- **JD.com product reviews**: Page through the buyer reviews of a JD.com product: text, rating and date, up to 10 a page.
- **JD.com product search**: Search JD.com by keyword: 20 products a page with price, review count, shop and product ID.
- **Shopee product search**: Search Shopee Singapore by keyword: product ID, shop ID, price and images.
- **Taobao product search**: Search Taobao and Tmall by keyword: title, price in CNY, images, shop name and product ID.
- **Taobao shop products**: List what one Taobao shop sells by its shop ID, up to 20 a call: title, list price, images and product ID.
- **Temu product details**: Look up one Temu product by ID: title, price, review count, images and the shop selling it.
- **Temu product search**: Search Temu by keyword: up to 40 products a call with price, review count, images and product ID.
- **Walmart product search**: Search Walmart US by keyword: title, current and original price, rating, review count, seller, image and item ID, about 40 products a call.
- **Xianyu product search**: Search second-hand listings on Xianyu (Goofish) by keyword: 20 a call with asking price, images, ID and link.
- **Google Shopping search**: Search Google Shopping by keyword: product title, current and original price, seller, rating, review count, image and link across stores, in 18 countries, up to 10 a call.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok Shop seller products, $0.002 a call
npx dataxapi call tiktok.shop.sellers.products.list 'id=8651645720603103776'

# Xiaohongshu product search, $0.02 a call
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜'

# Douyin product reviews, $0.025 a call
npx dataxapi call douyin.shop.products.reviews.list 'id=3846910479511454147'

# TikTok Shop seller products: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.shop.sellers.products.list 'id=8651645720603103776' --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
