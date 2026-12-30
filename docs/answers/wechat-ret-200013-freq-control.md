# WeChat returns ret=200013 freq control when listing an account's articles: what now?

From 2026-07-30, tools that list other accounts' articles through the Official Account back end got ret=200013 on the first page. The author of the best-known one says the interface was closed, so slowing down or waiting is unlikely to help. To go on, use a data API that does not depend on your account's back end. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What happened

wechat-article-exporter's users reported `200013:freq control` on the morning of 2026-07-30, and its README now says the project has stopped: the interface it stood on was closed by WeChat and is unlikely to reopen. Its website went down in October 2026; articles you had already synced stay on your own device. Other open-source tools have the same reports. We found no announcement from WeChat, so that it was closed is the tool author's judgement, not an official statement.

## What you can do

With a data API you give the account's original ID and get a page of its articles: title, digest, link and time. Your own account, its back end and a login are not involved.

Only know the name? Find the original ID first. Then read the full text and the reads of the articles you want.

## Moving a job over from the old tool

The three things people used those tools for, and the call that does each now:

| The job | Endpoint | Price a call |
| --- | --- | --- |
| List an account's articles | `wechat_mp.accounts.articles.list`, with the original ID or the Chinese name as `id` | $0.02; a name adds one lookup |
| Save the full text | `wechat_mp.articles.get`, with the article's link | $0.02 |
| Reads and likes | `wechat_mp.articles.metrics`, with the article's link | $0.02 |

## How often to read, and what it comes to

A page is the articles of about 10 pushes. We read 286 accounts between 2026-12-01 and 12-23: about half the pages held exactly 10 articles and the fullest held 80. Read the first page each day and stop at an article you already have; if none is there, take the next page. Reading 20 accounts once a day by ID is 600 calls a month, $12.00.

For the whole back catalogue, count pushes, not articles: a year of one push a day is about 37 pages, $0.74.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

- wechat-article-exporter's README
- The 200013 report

## Read next

- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](let-your-ai-read-wechat.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/wechat-ret-200013-freq-control/
