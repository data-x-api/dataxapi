# Which APIs get WeChat Official Account data: past articles, full text, reads, comments?

All of them. WeChat's own interface only manages an account you run. DataXAPI has 8 Official Account endpoints that read any public account on one key: past articles, full text, reads and likes, comments and replies, the account and who is behind it. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get the replies under one comment on a WeChat Official Account article, by the comment's ID and the article's link: text, replier, likes | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 a call |
| Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 a call |
| Find WeChat Official Accounts by name or keyword, closest first: original ID, WeChat ID, name, avatar, owner | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 an item, at least $0.06 a call |
| Get who a WeChat Official Account is registered to, by its original ID: the owner's name, type, registration number, country | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.10 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What each one gives

All eight are priced on the page below. The account search also gives an estimate of active followers and average reads.

| Question | Can it be read? | What you give |
| --- | --- | --- |
| An account's past articles | Yes, page by page, newest first | Original ID |
| An article's full text | Yes | The article's link |
| Reads, likes, shares; recommends with `view=full` | Yes, as they stand now | The long link |
| Comments and replies | The featured ones | The article's link |
| Who is behind an account | Yes | Original ID |
| An account's original ID | Yes, by name or keyword | A name |

## How it differs from WeChat's own interface

WeChat's interface is for running your own account: you register, get an AppID and work on what that account publishes. It does not read other accounts. These endpoints read what is public, and you do not need an account of your own.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [WeChat's documentation for Official Accounts](https://developers.weixin.qq.com/doc/subscription/guide/)

## Read next

- [Every figure on a WeChat Official Account article and profile: can an API get it? Field by field](wechat-official-account-page-fields.md)
- [Is there an API for WeChat Official Account articles?](is-there-an-api-for-wechat-official-account-articles.md)
- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/wechat-official-account-data-apis/
