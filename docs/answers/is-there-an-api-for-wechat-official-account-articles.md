# Is there an API for WeChat Official Account articles?

Yes. With DataXAPI you read a WeChat Official Account (公众号) article by its link, list an account's articles by its original ID, and get an article's reads, likes and featured comments. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What you can read

The article detail takes a link and returns the title, the full text, the time and the account. The article list takes the account's original ID and returns titles, digests, links and times, newest first. The stats return reads, likes, recommends, shares, saves and comments; the comments endpoint returns the featured comments; the profile gives the account's name, IP location, number of original articles and its linked WeChat Channels (视频号) account.

For an industry newsletter, choose stories before fetching full text. The [weekly WeChat digest](../apis/wechat_mp/articles/get.md) shows the itemized bill for two accounts and a sample with source links.

All of it is public: what anyone sees when opening the article. No WeChat account, login or cookie of yours is used.

## Links and IDs

The article detail and the comments take either the long link (with `__biz`, `mid`, `idx` and `sn`) or the short `/s/` link; the stats take only the long one. The links in an account's article list are long links.

An article's `author.id` is the account's original ID, starting with `gh_`. So one article link is enough to reach the account's whole list.

## What it takes

One article link, or the account's `gh_` ID. Any public Official Account can be read this way, not only one you run: no WeChat account or login, no app to register and no review, and each call is paid on its own.

To see what comes back before writing code: type an account's name into the [WeChat Official Account article export (free)](https://dataxapi.com/tools/wechat-article-export/?ref=gh-answers) for its latest 10 articles with their reads, no sign-in.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.accounts.articles.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Article link (masked) | Author | Posted (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Every figure on a WeChat Official Account article and profile: can an API get it? Field by field](wechat-official-account-page-fields.md)
- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [Which APIs get WeChat Official Account data: past articles, full text, reads, comments?](wechat-official-account-data-apis.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [An Official Account's history is read: how do I then fetch only new articles each day?](wechat-backfill-then-new-articles.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/is-there-an-api-for-wechat-official-account-articles/
