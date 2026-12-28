# How to get WeChat Official Account article reads and likes

2 endpoints do it: WeChat Official Account articles → WeChat Official Account article stats. The worked example below is 11 calls and costs $0.22 in all; a failed call is not charged.

You get the reads, likes, recommends (推荐), shares, saves and comments of each recent article of a WeChat Official Account (公众号), as they stand when you call.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to get the reads and likes of the 10 latest articles of the WeChat Official Account gh_13c97ab93ce8, and sort them by reads. Use the long links from the article list (a short `/s/` link is not taken), and read a count of 100001 as “100,000+”, not an exact number.

## What the recorded calls returned

- The article list: 10 articles, with a next page, all published on 2026-10-12, each with the long link the stats take.
- One article's stats: 100001 reads, marked as a lower bound in `approximate`, with 2,235 likes, 6 comments, 9,041 shares, 97 favorites and 605 recommends.
- The stats answer held counts only: no title, time or author.

## Step by step

### Step 1: WeChat Official Account articles

List the account's latest articles by its original ID (`gh_…`). Each item's `url` is the article's long link, and the next step takes it. ([WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.accounts.articles.list(id="gh_13c97ab93ce8")
print(result["data"]["items"])
```

### Step 2: WeChat Official Account article stats

Call the stats once for each article, with its long link as `url`. `metrics.views` is reads, `metrics.likes` is likes (点赞) and `ext.recommends` is recommends (推荐, once called 在看); `metrics.shares`, `metrics.favorites` and `metrics.comments` are shares, saves and comments. ([WeChat Official Account article stats](../apis/wechat_mp/articles/metrics.md), $0.02 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.articles.metrics(url="https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc")
print(result["data"]["item"])
```

## What the example costs

one page of the account's articles, then the stats of each of those 10 articles

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) | 1 | $0.02 | $0.02 |
| [WeChat Official Account article stats](../apis/wechat_mp/articles/metrics.md) | 10 | $0.02 | $0.20 |
| Total | 11 |  | $0.22 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- The stats take only the long link, with `__biz`, `mid`, `idx` and `sn` in it. The links in the article list are of that kind; a short `/s/` link is not taken here.
- Above 100,000 reads WeChat shows only “10万+”. The count then comes as 100001, and `approximate` marks `metrics.views` as a lower bound.
- The stats are counts and nothing else: title, time and author come from the article list or the article detail. Each call gives the counts at that moment; to follow an article over time, call again later.
- No code: type the account's name into the [WeChat Official Account article export (free)](https://dataxapi.com/tools/wechat-article-export/?ref=gh-answers) for its latest 10 articles with each one's reads, likes, recommends, shares and comments, free, no sign-in.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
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

For example:

> Use DataXAPI to get the reads and likes of the 10 latest articles of the WeChat Official Account gh_13c97ab93ce8, and sort them by reads.

## Read next

- [Is a WeChat article the headline or a second article? Telling them apart by API](../answers/wechat-article-headline-position.md)
- [Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link](../answers/wechat-article-read-count-api.md)
- [An Official Account's history is read: how do I then fetch only new articles each day?](../answers/wechat-backfill-then-new-articles.md)
- [How do I sync WeChat Official Account article data to a Feishu Base?](../answers/wechat-official-account-feishu-base.md)
- [How can my AI watch competitors each week without an annual plan?](../answers/track-competitors-with-ai-pay-per-lookup.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/wechat-article-reads-and-likes/
