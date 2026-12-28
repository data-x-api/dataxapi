# Chinese social media alternative data for investment research

Read consumer and brand signals from the platforms themselves: keyword and brand heat on Douyin, WeChat and Xiaohongshu, Xiaohongshu notes and product reviews, Weibo talk, and creator campaigns. DataXAPI has 500+ endpoints on one key: Douyin's brand index is $0.002 a call, a page of Xiaohongshu note search $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool | [`douyin.index.brands.history`](../apis/douyin/index/brands/history.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get a keyword's WeChat Index over the last 30 days, one figure a day | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.10 a call |
| Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get the first page of buyers' reviews of a product of Xiaohongshu's shop by the product's ID: text, rating, variant bought, pictures, likes | [`xiaohongshu.shop.products.reviews.list`](../apis/xiaohongshu/shop/products/reviews/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which signals are there?

Pick by what you want to watch. An index is a score the platform works out, not a count, and one platform's index cannot be set against another's.

| You watch | Endpoint | What you get |
| --- | --- | --- |
| Brand heat | `douyin.index.brands.history` | A brand's daily search, content and spread index on Douyin, between dates you choose |
| Category and keyword demand | `douyin.index.keywords.history`, `wechat.index.keywords.history`, `xiaohongshu.pgy.keywords.history` | Douyin, up to 5 words a call by day; WeChat Index, the last 30 days; Xiaohongshu, about the last three months |
| What people say | `xiaohongshu.notes.search`, `weibo.posts.search` | Notes and posts by brand or product, with engagement and time posted |
| Product reviews | `xiaohongshu.shop.products.reviews.list` | Review text, rating and variant bought |
| What is hot | `douyin.trends.list`, `weibo.trends.list` | Hot searches and rising topics |
| Marketing spend | `douyin.xingtu.creators.search`, `xiaohongshu.pgy.creators.search` | Xingtu and PGY creators' rates and work |

## What about history?

The index endpoints give daily history (the ranges above). Posts, notes and comments are as they are when fetched: for a time series, fetch on a schedule each day and keep it. Every answer carries the time it was fetched, `meta.fetched_at`, so what you keep is a timestamped panel.

This page is about getting data; it is not investment advice.

## Into your research workflow

Run it on a schedule from Python with the SDK, or connect DataXAPI to Claude or Cursor and say “get the Douyin brand index of these 10 brands for the last 90 days and plot them together”. Field names are the same on every platform, and an answer takes 95% fewer tokens than the platform's raw JSON, so the AI reads more at once.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index brand trends, $0.002 a call
npx dataxapi call douyin.index.brands.history 'brand=泡泡玛特' 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z'

# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# WeChat Index, $0.10 a call
npx dataxapi call wechat.index.keywords.history 'keyword=咖啡'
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

- [How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?](xiaohongshu-keyword-search-index.md)
- [Chinese social media marketing data tools: official tools and APIs](chinese-social-media-marketing-data-tools.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- [How do I research products to sell on Xiaohongshu: what sells and what buyers say?](xiaohongshu-product-research.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/chinese-social-media-alternative-data/
