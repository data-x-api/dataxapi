# What is __biz in a WeChat article link?

__biz is the part of a WeChat Official Account (公众号) article's long link that names the account, written in Base64. DataXAPI's article endpoints take the whole long link; __biz is not the gh_ original ID the account endpoints take. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What it is and where you see it

An article's long link looks like `https://mp.weixin.qq.com/s?__biz=<Base64>&mid=<digits>&idx=1&sn=<32 hex characters>` (placeholders, not a real article). `__biz` names the account; `mid`, `idx` and `sn` name the article within it.

We found no official description of it. As public open-source tools describe it, it is the Base64 of a number that stands for the account, and one such project converts it to and from the account's ID used in WeChat's own back end.

## What DataXAPI does with it

`wechat_mp.articles.get`, `wechat_mp.articles.comments.list` and `wechat_mp.articles.metrics` take the long link as `url`; the first two also take the short `/s/` link. An article's `id` in the answer is the article's `__biz`, `mid` and `idx` joined by `_`: it says which article it is, but an article is fetched by its `url`, not by this `id`.

`wechat_mp.accounts.get` and `wechat_mp.accounts.articles.list` take the account's original ID, starting with `gh_`. A `__biz` given there is refused before anything is charged; an article's `author.id` from `wechat_mp.articles.get` is the original ID to use.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article comments, $0.02 a call
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.articles.metrics` returned, recorded on 2026-10-29. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Likes | 2,235 |
| Comments | 6 |
| Shares | 9,041 |
| Favorites | 97 |
| Recommendations (full) | 605 |
| Reads | ≥ 100,001 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- wechat_articles_spider (open-source project): converting __biz
- wechat_articles_spider (open-source project): __biz described

## Read next

- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [Is there an API for WeChat Official Account articles?](is-there-an-api-for-wechat-official-account-articles.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [An Official Account's history is read: how do I then fetch only new articles each day?](wechat-backfill-then-new-articles.md)
- [How do I sync WeChat Official Account article data to a Feishu Base?](wechat-official-account-feishu-base.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-biz/
