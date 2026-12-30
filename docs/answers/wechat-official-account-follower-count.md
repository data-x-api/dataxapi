# WeChat Official Account follower count: estimated followers, lead-article reads and posting rate

1 search gives estimates: WeChat does not publish an account's followers, and wechat_mp.accounts.search finds accounts by name, each with estimated active followers, average lead-article reads and likes, articles a week and when it last published, at $0.05635 an account. They are estimates, not official figures, and may lag. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Official Accounts by name or keyword, closest first: original ID, WeChat ID, name, avatar, owner | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 an item, at least $0.06 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which fields come back?

The estimates are in the full view: ask with `view=full`. `limit` sets how many accounts come back, 5 by default and 15 at most, closest first; you pay for the accounts returned.

| Field | What it is |
| --- | --- |
| `ext.estimated_followers` | Estimated active followers |
| `ext.estimated_headline_reads` | Average reads of the lead article (estimated) |
| `ext.estimated_headline_likes` | Average likes of the lead article (estimated) |
| `ext.estimated_weekly_articles` | Articles a week (estimated) |
| `ext.estimated_last_published_at` | When it last published (estimated) |
| `id`, `username`, `name`, `ext.owner_name` | Original ID, WeChat ID, name, owner |

## How close are the estimates?

Only an account's owner sees its followers, in the account's back end, so these are estimates: good for ranking and shortlisting accounts, not for exact figures. To check an account's real reach, read its latest articles' reads: `wechat_mp.accounts.articles.list` for the list, then `wechat_mp.articles.metrics` for each article's reads, likes and recommends, at $0.02 an article.

Needing the original ID and not the estimates, use `wechat.accounts.search`, charged per call at $0.02, with the name, bio, verification and original articles.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account name search, $0.05635 an item, at least $0.06 a call
npx dataxapi call wechat_mp.accounts.search 'query=咖啡' 'limit=1' 'view=full'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account live search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.accounts.search` returned, recorded on 2026-10-29. The figures and dates are real; names and text are masked:

| Name | Original ID (id) | Est. followers |
| --- | --- | --- |
| 3… | gh_… | 5,409,492 |
| 3… | gh_… | 33,212 |
| 3… | gh_… | 16,046 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search WeChat Official Accounts about coffee, take the top 15, rank them by estimated active followers and list average lead-article reads and articles a week

## Read next

- [Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link](wechat-article-read-count-api.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [How do I find an industry's hit articles on WeChat Official Accounts?](wechat-official-account-hit-articles-by-industry.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-official-account-follower-count/
