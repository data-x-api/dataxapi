# How do I research products to sell on Xiaohongshu: what sells and what buyers say?

1 category word comes to about $0.14: xiaohongshu.shop.products.search gives products with price and units sold, xiaohongshu.shop.products.reviews.list gives what buyers said of the first 5, and xiaohongshu.notes.search shows the notes around that word. All at $0.02 a call. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search the products of Xiaohongshu's shop by terms: title, current and original price in yuan, units sold, picture, shop | [`xiaohongshu.shop.products.search`](../apis/xiaohongshu/shop/products/search.md) | $0.02 a call |
| Get the first page of buyers' reviews of a product of Xiaohongshu's shop by the product's ID: text, rating, variant bought, pictures, likes | [`xiaohongshu.shop.products.reviews.list`](../apis/xiaohongshu/shop/products/reviews/list.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What to take for one word

Try it with 帽子 (hats) or 围巾 (scarves). In one go: `dataxapi run products platform=xiaohongshu query=帽子 products=5 --out hats.csv` writes the reviews of the first 5 products, with each one's name and price, for $0.12.

| Endpoint | What it gives | A page |
| --- | --- | --- |
| `xiaohongshu.shop.products.search` | Title, current and original price in yuan, units sold (`metrics.sold`), a picture, the shop | About 20 |
| `xiaohongshu.shop.products.reviews.list` | Text, rating, variant bought, pictures; takes the product's `id` | About 12, the first page only |
| `xiaohongshu.notes.search` | Notes on the word: title, text, likes, saves, comments, shares | About 20 |

## One way to read the table

This is our suggestion, not a rule. Ask your AI to lay out each word on these lines: “For these words, list units sold, price range, how much the notes are saved, and what the reviews complain about most often.”

| You see | It may mean |
| --- | --- |
| High units sold and many saved notes | Demand is proven, and so the competition is real: look for the gap in the reviews |
| Notes saved a lot, few products selling | People are interested and have not found what to buy |
| The same complaint across several products | A point for your version to fix |

## What it comes to, and what to know

One word: 1 product search, 5 reviews and 1 note search are 7 calls: $0.14. 10 words: $1.40. 2 pages of products add $0.02 a word.

Units sold is what the result card shows at that moment, not sales over a period: read again a week later and subtract for a rough figure of the week's sales. Results have no link to the product and no overall rating or review count. Only Xiaohongshu's own shop is covered here, not goods sold through links elsewhere. DataXAPI reads public data only.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu product search, $0.02 a call
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜'

# Xiaohongshu product reviews, $0.02 a call
npx dataxapi call xiaohongshu.shop.products.reviews.list 'id=67bc0378a2e72600153d3ed1'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu product search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Product reviews and comments from Chinese social media in bulk](product-reviews-chinese-social-media.md)
- [Chinese social media alternative data for investment research](chinese-social-media-alternative-data.md)
- [How do I check Xiaohongshu note search rankings in bulk?](xiaohongshu-search-rank-tracking.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-product-research/
