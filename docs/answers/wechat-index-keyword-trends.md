# How do I check keyword trends in the WeChat Index, in bulk?

20 keywords come to $2 a round: wechat.index.keywords.history gives a keyword's WeChat Index over the last 30 days, one figure a day, at $0.10 a word. DataXAPI reads WeChat Search with 7 endpoints, from $0.02 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a keyword's WeChat Index over the last 30 days, one figure a day | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.10 a call |
| Get the suggestions WeChat Search lists in its search box for a keyword, in the order it lists them, about 10 at a time | [`wechat.keywords.related`](../apis/wechat/keywords/related.md) | $0.10 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where to look it up by hand

WeChat's own page for it says “微信指数已升级为小程序” (the WeChat Index has become a mini program) and shows a code to open it, as we read it on 2026-11-04. So you look words up inside WeChat. For dozens of words, or a table kept over time, take them by key.

## What the two endpoints give

`wechat.index.keywords.history` takes one `keyword` a call and returns `points`: each `date` with its `composite_index`. The range is the last 30 days and cannot be chosen, so for a longer line read each word once a month and keep what you get: 12 × $0.10, $1.20, for a year of one word.

`wechat.keywords.related` gives what WeChat Search suggests in its box for a word, about 10, in the order it lists them. Words and places only, with no index: pick from them, then read the index of those you want. One seed word and its 10 suggestions come to 11 calls at $0.10: $1.10.

## How to read it

The WeChat Index is WeChat's score of attention across its search, articles, Moments and more. It is not a number of searches, and it cannot be compared with Douyin's or Xiaohongshu's. Compare a word with itself over time, or with other words on WeChat. Days are calendar days in China time (UTC+8).

With an AI that has DataXAPI connected: “Read the WeChat Index of these 5 words and tell me which rose in the last 30 days, and on which days they jumped.” That is 5 calls: $0.50. A jump is worth checking against what happened that day: `wechat.posts.search` with the word shows what was being written.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Index, $0.10 a call
npx dataxapi call wechat.index.keywords.history 'keyword=咖啡'

# WeChat Search suggestions, $0.10 a call
npx dataxapi call wechat.keywords.related 'keyword=咖啡'

# WeChat Search articles and videos, $0.02 a call
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# WeChat Search articles and videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.posts.search` returned, recorded on 2026-10-17. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Posted (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [WeChat Search autocomplete suggestions API: getting them in bulk](wechat-search-suggestions-api.md)
- [WeChat Search for Official Account articles alone, without Channels videos](wechat-search-articles-only.md)
- [How to have an AI collect one kind of WeChat article every week (offers, jobs, tenders)](wechat-weekly-keyword-collection.md)
- [How do I find an industry's hit articles on WeChat Official Accounts?](wechat-official-account-hit-articles-by-industry.md)
- [Douyin and Xiaohongshu search box suggestions (autocomplete) by API, in bulk](douyin-xiaohongshu-search-suggestions-api.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/wechat-index-keyword-trends/
