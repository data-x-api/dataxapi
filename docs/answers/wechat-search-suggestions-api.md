# WeChat Search autocomplete suggestions API: getting them in bulk

Use wechat.keywords.related: send 1 keyword and get the about 10 suggestions WeChat Search lists in its box, with their places, at $0.10 a call. In bulk, call it once a word, from an AI or a loop in a script. DataXAPI reads WeChat Search with 7 endpoints, from $0.02 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the suggestions WeChat Search lists in its search box for a keyword, in the order it lists them, about 10 at a time | [`wechat.keywords.related`](../apis/wechat/keywords/related.md) | $0.10 a call |
| Get a keyword's WeChat Index over the last 30 days, one figure a day | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.10 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |
| Get the suggestions Douyin's search box lists as a keyword is typed into it (autocomplete), in the order it lists them, about 10 at a time | [`douyin.keywords.related`](../apis/douyin/keywords/related.md) | $0.02 a call |
| Get the suggestions Xiaohongshu's search box lists as a keyword is typed into it (autocomplete), in the order it lists them | [`xiaohongshu.keywords.related`](../apis/xiaohongshu/keywords/related.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

One suggestion an item: `keyword` is the suggestion, `related_to` the word you asked about, `rank` its place in the box (from 1, the word asked about not counted). Words and places only, with no index.

## How do I get them in bulk?

In an AI: “Get the WeChat Search suggestions for these 50 words and make one table: word, suggestion, place.” It calls once a word. A script is the same loop, one call a word.

To see which word is hotter, `wechat.index.keywords.history` gives its WeChat Index for the last 30 days; for the articles under it, `wechat.posts.search`.

## And Douyin's and Xiaohongshu's suggestions?

They are there too, in the same shape: Douyin's search box suggestions are `douyin.keywords.related` and Xiaohongshu's `xiaohongshu.keywords.related`, at $0.02 a call each. The related words of the platforms' tools are two more: `douyin.index.keywords.related` is Ocean Engine's related words, with relevance and index; `xiaohongshu.pgy.keywords.related` is the words PGY users search before and after a word, with a search index and note counts.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Search suggestions, $0.10 a call
npx dataxapi call wechat.keywords.related 'keyword=咖啡'

# WeChat Index, $0.10 a call
npx dataxapi call wechat.index.keywords.history 'keyword=咖啡'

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

- [How do I check keyword trends in the WeChat Index, in bulk?](wechat-index-keyword-trends.md)
- [Douyin and Xiaohongshu search box suggestions (autocomplete) by API, in bulk](douyin-xiaohongshu-search-suggestions-api.md)
- [WeChat Search for Official Account articles alone, without Channels videos](wechat-search-articles-only.md)
- [How to have an AI collect one kind of WeChat article every week (offers, jobs, tenders)](wechat-weekly-keyword-collection.md)
- [How do I find an industry's hit articles on WeChat Official Accounts?](wechat-official-account-hit-articles-by-industry.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/wechat-search-suggestions-api/
