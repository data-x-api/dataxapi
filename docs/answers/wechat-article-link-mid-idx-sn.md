# What do mid, idx and sn mean in a WeChat article link?

Beside the account's __biz, a WeChat Official Account article's long link carries mid, the send the article went out in, idx, its place in that send, and sn, a check string. A link is only whole with all four. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Each parameter

`idx`: one send can carry several articles, and `idx` is the article's place. WeChat's own documents count it from 1 in the message push (`Idx`, which article of a multi-article message) and from 0 in the comment interface (`index`), so check which one a tool means.

`mid`: as public open-source tools describe it, the number of the send. WeChat's own interfaces call a send `msg_data_id`; that the link's `mid` is the same number is not in WeChat's documents. One open-source exporter calls it `appmsgid`, and the place in the send `itemidx`.

`sn`: a check parameter. As public open-source tools describe it, a link needs `__biz`, `mid`, `idx` and `sn` together before they will read an article's counts. In the links DataXAPI has recorded, `sn` is 32 hexadecimal characters, and WeChat does not open an article without it.

## What DataXAPI takes

`wechat_mp.articles.metrics` takes only the long link with all four, `https://mp.weixin.qq.com/s?__biz=<Base64>&mid=<digits>&idx=2&sn=<32 hex characters>` (placeholders: here the second article of a send). `wechat_mp.articles.get` and `wechat_mp.articles.comments.list` also take the short `/s/` link.

A long link cut before `sn`, or with an `sn` that is not 32 hexadecimal characters, is refused before anything is sent or charged. `wechat_mp.accounts.articles.list` returns long links, so its links go into the counts endpoint as they are.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

- [WeChat developer documents: receiving messages (Idx)](https://developers.weixin.qq.com/doc/subscription/guide/product/message/Receiving_standard_messages.html)
- [WeChat developer documents: listing comments (index)](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment.md)
- wechat-article-exporter (open-source project): article fields
- wechat_articles_spider (open-source project): link check

## Read next

- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [Is there an API for WeChat Official Account articles?](is-there-an-api-for-wechat-official-account-articles.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [An Official Account's history is read: how do I then fetch only new articles each day?](wechat-backfill-then-new-articles.md)
- [How do I sync WeChat Official Account article data to a Feishu Base?](wechat-official-account-feishu-base.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-article-link-mid-idx-sn/
