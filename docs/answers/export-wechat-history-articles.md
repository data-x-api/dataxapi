# How do I export a WeChat Official Account's past articles in bulk?

WeChat's own interface only reads an account you run, and the old way through the back end has mostly stopped working since July 2026. To export another account's past articles, DataXAPI does it all on one key: list the articles by the account's original ID, read each full text by its link, then read its numbers and comments if you need them. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## One key, five steps

Take as many of these as the job needs.

No code, to look first: type the account's name into the [WeChat Official Account article export (free)](https://dataxapi.com/tools/wechat-article-export/?ref=gh-answers) for its latest 10 articles with each one's reads, no sign-in; for every past article, sign in and go on from the same page.

| Step | Endpoint | You get |
| --- | --- | --- |
| 1. Find the account | `wechat.accounts.search` | Its original ID |
| 2. List its articles | `wechat_mp.accounts.articles.list` | Title, digest, link, time |
| 3. Read the full text | `wechat_mp.articles.get` | The whole article |
| 4. Read the numbers | `wechat_mp.articles.metrics` | Reads, likes, shares |
| 5. Read the comments | `wechat_mp.articles.comments.list` | Featured comments |

## What exporting 500 articles comes to

At about 10 articles a page, listing 500 takes about 50 calls: $0.02 each, about $1. Full text for all 500 at $0.02 each is $10, and their numbers at $0.02 each another $10. So about $21 for everything, or about $1 if titles and links are all you need. A page often holds more than 10, so the list can come to less.

## What reading a batch of accounts really costs

From real calls up to 2026-11-05, counting the 27 times an account was read for 20 pages or more: a page held about 20 articles on average. Half stopped within 38 pages, about $0.76 for the list, and the longest ran 449 pages, $8.96. That is the list alone; full text adds $0.02 an article, so decide which articles you need from the titles first.

You can also work a batch at a time. To your AI: “Read the past articles of these accounts into a table, one account after another. Tell me what it will cost before you start, and what it cost when you finish, then I will give you the next batch.”

## Good to know

The numbers endpoint takes the long link, which the article list gives. The numbers are as they stand now, not a history. A count WeChat shows as 100,000+ comes back as 100001, marked `approximate` as a lower limit.

What you read is public, and being able to read it does not give you the right to republish it. Keep what you do with it within the law and the account's rights.

## After the first export: only what is new

Keep four things for each account: the time of the newest article of the last finished round (`published_at`), the `id` of every article at that time, the `id` of every article whose full text you saved, and a to-read list of new articles whose full text you do not have yet. Tell articles apart by the `id` the list gives: it is made of the `__biz`, `mid` and `idx` of the article's long link, so the lead article and the ones below it in one push are separate articles, and the same article shared with different tracking parameters is one. Read the full text by the `url` the list gives, not by the `id`.

The list has no “since” parameter, so each round starts at the first page and goes newest to oldest, passing `page.next_cursor` as `cursor` for the next page (it works for an hour). New articles are those later than the kept time, and those at the kept time whose `id` you did not keep; older ones you chose to skip before stay skipped. Stop at the end of the first page that holds an article older than the kept time, or when `page.has_more` is false. The articles of one push share a time, so finish that page rather than stopping at the first old one. Only then, with every new article saved or on the to-read list, move the kept time and IDs up to this round's newest. A round that stopped short (a page limit, the cap, a cursor past its hour), or a page whose `warnings` say `items_dropped`, keeps the old ones: the next round reads from the first page again and skips the full text already saved.

A round comes to: list pages × $0.02 a call, plus new articles × $0.02 a call for full text, plus new articles × $0.02 a call if you want their numbers. With 10 new articles and the stop met on the first page, that is $0.22 for the list and full text, or $0.42 with numbers. Each further list page adds $0.02, and full text taken again from the to-read list is counted the same way. The first round has no kept time, so it costs what the export above does.

To cap it: the `X-Max-Price` header on a call means a call that could cost more is not run. For a whole round, open one with `POST /v1/runs`: `max_amount` in dollars as a decimal string such as `0.50`, `max_calls`, and `task_id` and `task_revision` as two labels of your own that start with a letter or digit, such as `wechat-archive` and `2026-12-18`. It answers `data.run_id`; send it as `X-Run-Id` on each call of the round, and a call past the limit is refused before it is charged. A run lasts an hour unless `ttl_seconds` says longer, up to a day. Through MCP, ask for full text with `view` set to `standard`, as MCP's default view cuts long text short, and if the answer says there is more, take the rest with `read_more` before saving. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account live search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.accounts.search` returned, recorded on 2026-11-02. The figures and dates are real; names and text are masked:

| Name | Original ID (id) | Original articles |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [WeChat's documentation for Official Accounts](https://developers.weixin.qq.com/doc/subscription/guide/)
- wechat-article-exporter's README

## Read next

- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- [How does WorkBuddy get WeChat, Douyin and Xiaohongshu data? Connect one MCP server](workbuddy-social-media-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/export-wechat-history-articles/
