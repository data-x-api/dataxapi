# How do I collect WeChat Official Account data? Past articles, reads and comments in bulk

4 ways: your own account's numbers are in the Official Account back end's analytics, and the official interface also serves only the accounts you run; other people's articles can be copied by hand, exported with an open-source tool, or read in bulk through a data API. With DataXAPI a page of about 10 of an account's past articles is $0.02, and an article's reads, likes, ‘wows’ and shares $0.02, with no WeChat or Official Account of yours. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Another account's read counts are not on the web page; they show only when each article is opened in WeChat.

| Way | What you get | What it takes | For |
| --- | --- | --- | --- |
| The back end, the official interface | Your own account's reads, shares, followers and users | Your own account | Reviewing your own account |
| By hand | Titles and text; reads only inside WeChat | One article at a time | A few dozen |
| An open-source exporter | An account's past articles and text | Signing in to your own account's back end; often stopped by ‘freq control’ | A few accounts now and then |
| A data API (DataXAPI) | Past articles, text, reads, likes and wows, top comments, WeChat Search's articles | A key, paid per call | Much data, on a schedule, or for an AI |

## What does an API get, at what price?

An account's 200 articles: 20 pages of the list, $0.40, and 200 read counts, $4.00, $4.40 in all; the whole text adds $4.00. Reads are as they stand when read, so read again a few days later to see growth. A failed call is not charged.

To try it free first: type an account's name into the [WeChat Official Account article export (free)](https://dataxapi.com/tools/wechat-article-export/?ref=gh-answers) for its latest 10 articles with each one's reads and likes, no sign-in.

| You want | Endpoint | Price |
| --- | --- | --- |
| An account by name | `wechat.accounts.search` | $0.02 for about 8 |
| An account's past articles | `wechat_mp.accounts.articles.list` | $0.02 for about 10 |
| An article's text | `wechat_mp.articles.get` | $0.02 an article |
| Reads, likes, wows, shares, saves | `wechat_mp.articles.metrics` | $0.02 an article |
| Top comments | `wechat_mp.articles.comments.list` | $0.02 for about 20 |
| Articles for a keyword | `wechat.posts.search` | $0.02 for about 20 |

## Will a scheduled job keep running?

When WeChat changes its article pages or how their numbers are read, a script of your own needs fixing. With a data API that is ours to follow: your request and the fields you read stay the same, stable fields only grow, and a change you must act on is in the changelog first. When a call fails it is retried within the same call, and switched to a backup route where the endpoint has one; if it still gets nothing, you get an error that says why, nothing is charged, and it tells you how long to wait.

Whether each Official Account endpoint is live right now is public on the [status page](https://dataxapi.com/status/?ref=gh-answers).

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own WeChat or Official Account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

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

> take the latest 30 articles of the Official Account ‘…’ as a table: title, time, reads, likes, wows, link, most read first

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-15.

- [WeChat Official Accounts Platform](https://mp.weixin.qq.com/)
- [WeChat's documentation for Official Accounts](https://developers.weixin.qq.com/doc/subscription/guide/)

## Read next

- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](let-your-ai-read-wechat.md)
- [WeChat MCP server: Official Accounts and Channels in Claude and Cursor](wechat-mcp.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/how-to-collect-wechat-official-account-data/
