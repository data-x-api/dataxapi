# Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link

1 call an article: wechat_mp.articles.metrics takes the article's long link and gives its reads, likes, recommends, shares, saves and comments as they are now, at $0.02 an article; it works on anyone's account, with no login. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which counts?

An article read more than 100,000 times shows “10万+”, and its reads come back as 100001, marked as a lower bound, not an exact count. An article with comments off has no comment count, not 0.

| Field | What it is |
| --- | --- |
| `metrics.views` | Reads |
| `metrics.likes` | Likes |
| `ext.recommends` | Recommends (在看) |
| `metrics.shares` | Shares |
| `metrics.favorites` | Saves |
| `metrics.comments` | Comments |

## Can WeChat's own interfaces read it?

Only for your own account. The Official Account statistics interfaces, such as the daily reads of published content (`/datacube/getarticleread`) and its detailed data (`/datacube/getarticletotaldetail`), are called from your server with your own account's access_token, and only verified company Official Accounts and Service Accounts may call them; individuals' and unverified accounts cannot. `getarticleread` covers one day per call, yesterday at the latest, and WeChat suggests asking after 8 a.m. the next day; it gives each article's readers and where they came from (account messages, chats, Moments, WeChat Search and so on). WeChat has no interface for another account's read counts.

For any account's articles, use `wechat_mp.articles.metrics` above: no login, no verification, and no waiting for the next day. Sources: WeChat's developer documents, [statistics interfaces](https://developers.weixin.qq.com/doc/subscription/guide/product/analysis_data/analysis_data.html) and [daily reads of published content](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.md), checked 2026-12-02.

## Where does the long link come from?

Only the long link with `__biz`, `mid`, `idx` and `sn` is taken, not the short `/s/` one. `wechat_mp.accounts.articles.list` gives long links ($0.02 a page), so an account's last 10 articles' reads are 1 list call and 10 calls for their counts.

## Can I get the text and the reads in one call?

Yes, with `wechat_mp.articles.full.get`, $0.04 an article, with the same long link. It returns the title, text, time published and account, with the reads, likes, shares, saves and comments as they are now; `view=full` adds the recommends (在看). For the counts alone, `wechat_mp.articles.metrics` above is enough; its recommends also need `view=full`.

To write a [weekly WeChat digest](../apis/wechat_mp/articles/get.md) without collecting read counts, shortlist articles first, then fetch the selected stories.

Its parameters, a recorded response and its price: [WeChat article with its counts](../apis/wechat_mp/articles/full/get.md).

What reading an account's latest 30 articles one by one costs and how long it takes: [a measured bill](wechat-export-30-articles-cost-test.md).

No code, one article: sign in and use the [WeChat article read count lookup](https://dataxapi.com/tools/wechat-article-reads/?ref=gh-answers).

No code, the reads of each of an account's latest 10 articles: type its name into the [WeChat Official Account article export (free)](https://dataxapi.com/tools/wechat-article-export/?ref=gh-answers), no sign-in.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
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

For example:

> list this Official Account's last 10 articles with each one's reads, likes and recommends, ranked by reads

## Read next

- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [WeChat Official Account follower count: estimated followers, lead-article reads and posting rate](wechat-official-account-follower-count.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-article-read-count-api/
