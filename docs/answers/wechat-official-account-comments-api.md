# How do I get the comments on someone else's WeChat article? Featured comments and replies by link

1 article link is enough: wechat_mp.articles.comments.list takes the link and gives a page of the article's featured comments, with text, commenter, likes, reply count, time posted, IP location and whether it is pinned, at $0.02 a call; the replies under one comment come from wechat_mp.comments.replies.list, at $0.02. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get the replies under one comment on a WeChat Official Account article, by the comment's ID and the article's link: text, replier, likes | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which link?

Paste it as it is: the long link with `__biz`, `mid`, `idx` and `sn`, the short `/s/` link, or a share text with one of them in it. No WeChat account or cookie of yours is used.

A WeChat article shows only the comments its author features, so those are what come back; one not featured is shown to nobody. An article whose comments are off has none to get.

## All the comments on an account's articles?

Find the account's original ID by name with `wechat.accounts.search` ($0.02), take its articles with `wechat_mp.accounts.articles.list` ($0.02 a page), whose links are long links, and give each to the comment endpoint. A page of comments on each of 10 articles is 10 comment calls and 2 to find them.

The reply endpoint takes the comment's ID and the article's link, and gives the first batch only, with no further pages.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article comments, $0.02 a call
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account comment replies, $0.02 a call
npx dataxapi call wechat_mp.comments.replies.list 'id=4898789068743115328' 'post_id=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account article comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.comments.replies.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Posted (UTC) |
| --- | --- | --- | --- |
| 遇到过同样的情况，过了保质期才开封，但食用后发现虽然没开封，但醋… | c… | 7 | 2026-10-12 13:12 |
| 扔了吧，重新买一瓶安全点也不贵，关键是过期太久了，而且受光照等储… | X… | 6 | 2026-10-12 13:46 |
| 这个太危险了！有纪念意义，但是不可食用啦… | 上… | 8 | 2026-10-12 13:51 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get this WeChat article's featured comments, rank them by likes and sum up what people say

## Read next

- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)
- [Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link](wechat-article-read-count-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-comments-api/
