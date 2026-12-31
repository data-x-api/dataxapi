# How do I find an industry's hit articles on WeChat Official Accounts?

10 industry keywords come to about $1.20: search with wechat.posts.search sorted by heat, read each article's numbers with wechat_mp.articles.metrics, and sort by reads. Each call is $0.02. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Find WeChat Official Accounts by name or keyword, closest first: original ID, WeChat ID, name, avatar, owner | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 an item, at least $0.06 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## From keywords: three steps

1. Search. Call `wechat.posts.search` with an industry word, `sort=popular` and `published_within=week`, or `half_year` for a longer look. WeChat Search mixes articles and Channels videos, so keep the items whose `type` is `article`. They carry a title, a digest, the account's name, the time and a link. With `view=full`, check `ext.reads_label` for a displayed read count.

2. Read the numbers. Pass each article's `url` to `wechat_mp.articles.metrics`: `metrics.views` is reads, `metrics.likes` likes, `metrics.shares` shares, `metrics.favorites` saves, `metrics.comments` comments. It takes the long link with `__biz`, `mid`, `idx` and `sn`; a short `/s/` link is not taken.

3. Sort. Above 100,000 reads WeChat shows only “10万+”, so the count comes as 100001 and `approximate` marks it a lower bound. Among those, tell articles apart by shares and likes.

On December 14, 2026 we searched for `query=装修` (home renovation) with `type=article`, `sort=popular`, `published_within=half_year` and `view=full`. All 36 articles on page one had a read label. We converted labels such as 7.1万 to numbers (about 71,000), sorted high to low and fetched metrics for just the top two. They had 71,242 and 61,823 reads. The second led on shares, 1,503 to 740. Keep both columns if you want topics people pass along.

This comparison covers two articles. One search page and two metric lookups cost $0.06 at current rates for three successful calls. Across keywords or pages, keep one row per article `id` with all matching keywords. Different accounts can use the same headline. To rank the full set, look up the long URL for each distinct article, including those without a read label. Failed calls are free.

## From accounts: when you want the industry's regulars

`wechat_mp.accounts.search` finds accounts by keyword, at $0.05635 an account and 5 by default. With `view=full` it adds estimates of active followers and lead-article reads. Pass each account's `id` to `wechat_mp.accounts.articles.list`, about 10 articles a page, then read those articles with the metrics call.

A read count means more beside the account's own usual: 50,000 reads is a hit for an account whose lead articles get 5,000. Use the estimate above as a rough yardstick, or the account's own recent articles.

## From a list: viral articles from low-follower accounts

`wechat_mp.articles.trending` gives a day's list of articles read far beyond what their account usually gets: up to 50 a page, $0.06 a page. `window` is the last 3, 7 or 30 days. Each item has reads, likes, shares and comments; `view=full` adds the account's usual reads (`ext.usual_reads`), how many times its usual reads this article got (`ext.reads_multiple`) and the account's category.

The list cannot be asked for one industry: filter it by title or by the account's category after reading it. Where reads show as 100,000+, the multiple is a lower bound. The top article on the 3-day list read on 2026-11-29 came from an account whose articles usually get 1,273 reads; it got more than 100,000, at least 78.5 times as many.

Its parameters, a recorded response and its price: [the low-follower viral list](../apis/wechat_mp/articles/trending.md).

## What a round comes to

The numbers are as they stand when read. Read an article again a week later to see how far it went.

| Way | Calls | Comes to |
| --- | --- | --- |
| 10 keywords, one page each, numbers for the 50 articles you pick | 10 × $0.02 + 50 × $0.02 | $1.20 |
| 5 accounts, one page each, numbers for their 50 articles | 5 × $0.05635 + 5 × $0.02 + 50 × $0.02 | $1.38175 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Search articles and videos, $0.02 a call
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account name search, $0.05635 an item, at least $0.06 a call
npx dataxapi call wechat_mp.accounts.search 'query=咖啡'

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

- [WeChat Official Account follower count: estimated followers, lead-article reads and posting rate](wechat-official-account-follower-count.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](let-your-ai-read-wechat.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](wechat-article-headline-position.md)
- [Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link](wechat-article-read-count-api.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/answers/wechat-official-account-hit-articles-by-industry/
