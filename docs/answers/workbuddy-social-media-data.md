# How does WorkBuddy get WeChat, Douyin and Xiaohongshu data? Connect one MCP server

3 steps: in WorkBuddy's Plugins → MCP servers → Configure MCP add DataXAPI with the address https://api.dataxapi.com/mcp and the header Authorization set to Bearer and your key, save, and ask in words; finding an Official Account, listing its articles and reading 3 is 5 calls, an article at $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What goes in the config?

Or edit `~/.workbuddy/mcp.json` and add an entry under `mcpServers`. Nothing needs installing from the skill market.

| Field | Value |
| --- | --- |
| Name | `dataxapi` |
| `type` | `streamableHttp` |
| `url` | `https://api.dataxapi.com/mcp` |
| `headers` | `Authorization`: `Bearer`, a space, then your API key |

## How do I know it connected?

After saving, the mark beside the server shows whether it connected; if it stays red, try `type` `http`. Then ask it to list DataXAPI's tools: there should be 5, and this costs nothing. A 401 means the key or its `Bearer` is wrong. Do not commit a file with your key in it to a repository.

## Then ask like this

| Ask | Endpoints it uses |
| --- | --- |
| “the last 10 articles of this Official Account, with each one's reads, likes and recommends” | `wechat.accounts.search`, `wechat_mp.accounts.articles.list`, `wechat_mp.articles.metrics` |
| “what the comments under this WeChat article say” | `wechat_mp.articles.comments.list` |
| “the most-liked Douyin videos on camping this week” | `douyin.videos.search` |
| “the most-saved Xiaohongshu notes on coffee, then the comments on the top 5” | `xiaohongshu.notes.search`, `xiaohongshu.notes.comments.list` |

## What it comes to

Finding the account is one `wechat.accounts.search` ($0.02), listing articles one `wechat_mp.accounts.articles.list` ($0.02), reading 3 is three `wechat_mp.articles.get` ($0.02 each), 5 calls in all. These steps follow WorkBuddy's documents as read on the date below; your version's screens may differ.

## Can it build a dashboard that refreshes itself?

Yes. Have it write a script that reads each account's newest posts, keeps each one once by its ID, and writes a page and a CSV file; run on a schedule, it keeps itself up to date. [This guide](../guides/social-media-workbench.md) has a Python script that runs as it is, words to send the AI, and what one refresh costs: $0.002 for a Douyin account, $0.02 for Xiaohongshu and $0.02 for an Official Account.

## Four ways to research topics with WorkBuddy

For a cross-platform shortlist with links to the originals, query public posts with DataXAPI. Ask through MCP or have WorkBuddy write a [Python REST script](../integrations/workbuddy.md). For private account analytics, check the account’s permissions first.

| Approach | Use case | Check first |
| --- | --- | --- |
| Official platform API | Review your own accounts | Your grant does not cover another account’s private analytics. |
| Self-hosted scraper or login-based MCP | Maintain existing authorized scripts | Plan for sign-ins and layout changes. |
| Annual dashboard plan | Read ready-made industry charts | Check export rights before sending rows to an AI. |
| DataXAPI pay per call (no platform login) | Classify public posts by keyword | Requires a DataXAPI key. No inbox, drafts or private follower lists. |

## What does each platform return for the same query?

Ask [WorkBuddy](../integrations/workbuddy.md) to request one page per platform in sequence to stay within the concurrency limit. Keep the title or caption and original link. Deduplicate by platform and `id`. Keep reads, likes and saves in separate columns. Leave missing values blank.

For a successful REST search, read results from `data.items` and the charge from `meta.billing.amount`. The MCP `call` tool returns a summary followed by one item per line. Read the charge next to `Charged` in the summary.

For a 401 check authorization. For a missing object check its ID and visibility. An empty page means no matches on that page. Technical failures are not charged. For REST errors such as a 404, check the top-level `charged` field and, if charged, `amount`. The HTTP status alone cannot tell you whether a call was free.

Three pages cost $0.06. Each additional page is billed separately. Look up `unit`, `price` and `max_charge` by endpoint ID in [prices.json](https://dataxapi.com/prices.json).

| Platform and endpoint | Input parameters | Fields to read per result |
| --- | --- | --- |
| WeChat `wechat.posts.search` | `{"query":"露营装备","type":"article"}` | `title`, `url`, `author.name`. Articles only, excluding Channels. Search omits account IDs. |
| Douyin `douyin.videos.search` | `{"query":"露营装备"}` | Video caption, `url` and likes in `metrics.likes`. |
| Xiaohongshu `xiaohongshu.notes.search` | `{"query":"露营装备"}` | Note `title`, `text`, `url` and `metrics.favorites` when present. |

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

- WorkBuddy: MCP guide
- [WorkBuddy configuration locations (Chinese, checked 2026-12-31)](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide)

## Read next

- [How do I export a WeChat Official Account's past articles in bulk?](export-wechat-history-articles.md)
- [How do I collect WeChat Official Account data? Past articles, reads and comments in bulk](how-to-collect-wechat-official-account-data.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](wechat-export-30-articles-cost-test.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](wechat-ret-200013-freq-control.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/answers/workbuddy-social-media-data/
