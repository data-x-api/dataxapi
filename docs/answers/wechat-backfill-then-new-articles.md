# An Official Account's history is read: how do I then fetch only new articles each day?

1 call a day per account is usually enough: the article list comes newest first, so read the first page and stop at the first article you already have. At $0.02 a call, 10 accounts cost $0.20 a day, plus $0.02 for the full text of each new article you want. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Reading the history first

From real calls up to 2026-11-05, counting the 27 times an account was read for 20 pages or more: half stopped within 38 pages, about $0.76 for the list, and the longest ran 449 pages, $8.96. A page held about 20 articles on average.

The cursor for the next page lasts 1 hour. Read one account to the end in one go; after a long pause, start that account again from the first page.

## Then each day

| Step | How |
| --- | --- |
| Keep what you have | Save each article's `id`. It is made of the __biz, mid and idx of its long link, so it is the same each time |
| Read from the top | Ask for the first page. Keep going to the next page only if every article on it is new |
| Stop at the first known one | The list is newest first, so everything after it is already yours |
| Fetch only what you need | Full text by the article's `url`, $0.02; reads and likes, $0.02 |

## What it comes to

An example with round numbers: 10 accounts and 10 new articles a day, full text for each, is 10 list calls and 10 full texts, $0.40 a day. Change the numbers to yours; each call states what it cost.

A real run, call by call: exporting one account's latest 30 articles with their reads, in [a measured bill](wechat-export-30-articles-cost-test.md).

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

## Read next

- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [How do I sync WeChat Official Account article data to a Feishu Base?](wechat-official-account-feishu-base.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-backfill-then-new-articles/
