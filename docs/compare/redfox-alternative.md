# RedFox alternative for Chinese social media data

Writing your own scraper means looking after logins, blocks and parsing; a data API takes one key. RedFox's public endpoints update the next day (T+1), and its minute-level database goes only to enterprise users who have paid ¥3,000 or spent ¥10,000. DataXAPI reads at call time for everyone. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-10-29, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## RedFox and DataXAPI side by side

| Item | RedFox (红狐) | DataXAPI |
| --- | --- | --- |
| Freshness | Douyin, Xiaohongshu and Official Account endpoints are all marked T+1, updated once a day with the day before; the real-time store (minute-level) is for enterprise users only, from a ¥3,000 top-up or ¥10,000 spent | Fetched at call time; every response carries `meta.fetched_at` |
| Douyin comments | No comments endpoint in its Douyin list, as its pages stand (2026-10-29) | $0.002 a page |
| Payment | ¥100 at least, ¥1 = 10 credits | $10 at least, a US-dollar balance; Alipay paying in yuan, or a card; $0.10 on sign-up; the balance never expires |
| Auth and MCP | One remote MCP server per platform, with the `REDFOX_API_KEY` header; also a local npm package; OAuth not listed on its pages (2026-10-29) | One remote server, `https://api.dataxapi.com/mcp`, with `Authorization: Bearer <key>` or OAuth |
| Files for AI | `llms.txt` answered 404 (2026-10-29) | `llms.txt`, `/zh/llms.txt`, `llms-full.txt`, a `.md` version of each page, `openapi.json`, `prices.json` |
| Languages | Chinese; the home page has a language button, and an English version was not confirmed for this page | Chinese and English |

## How DataXAPI differs

Calls by ID, keyword or account are fetched at call time for every customer, with `meta.fetched_at` on each response. An article posted today, or reads that just went up, can be read now.

Every platform is on one MCP address, and ChatGPT and Claude connectors sign in with OAuth. The pages are in Chinese and English, and `llms.txt` and the other files for AI are public. A US-dollar balance, paid by Alipay or card, from $10 rather than ¥100 up front.

## When to use DataXAPI

To follow today's topics and what was just published, to have current figures for monitoring and campaign reviews, to read Douyin comments, to have one address for every platform in an AI client, or not to need an enterprise threshold for live data: DataXAPI.

## How to switch

**Official Accounts**: the article list becomes wechat_mp.accounts.articles.list (the `gh_` original ID as `id`), with reads from wechat_mp.articles.metrics (the long link as `url`). RedFox's `readCount` is `metrics.views`, `likeCount` is `metrics.likes`, and `watchCount` (wow) is `ext.recommends` with `view=full`. Fetching an article by its link becomes wechat_mp.articles.get; article search becomes wechat.posts.search.

**Xiaohongshu and Douyin**: post search becomes xiaohongshu.notes.search or douyin.videos.search (`query`); an account's posts become xiaohongshu.users.notes.list or douyin.users.videos.list (`id` or `url`). Xiaohongshu top-level comments are an async job on RedFox; DataXAPI's xiaohongshu.notes.comments.list returns a page in one call.

**Auth and paging**: the key goes in `Authorization: Bearer <key>`. RedFox pages by adding 20 to `offset`; DataXAPI passes `page.next_cursor` back as `cursor`, good for an hour.

## Questions

**Is RedFox's data real time?** Its public Douyin, Xiaohongshu and Official Account endpoints are all marked T+1, updated once a day with the day before. Its minute-level real-time store is for enterprise users only.

**What do RedFox's volume tiers count?** Its pricing page says cumulative calls across the account in one place, and its fee calculator on the same page says daily requests; the two do not agree. Account subscriptions and paid backfill are outside the tiers.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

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

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- RedFox pricing
- RedFox enterprise
- RedFox Official Account endpoints
- RedFox Official Account article list endpoint
- RedFox Xiaohongshu endpoints
- RedFox Douyin endpoints
- RedFox Channels endpoints
- RedFox video transcript endpoint
- RedFox tool endpoints
- RedFox AI search endpoints
- RedFox platforms
- RedFox MCP
- RedFox llms.txt (404)
- RedFox home page

## Read next

- [Douyin, WeChat and Xiaohongshu data in Claude Code and Codex](../answers/claude-code-codex-china-social-data.md)
- [China social data MCP for Claude and Cursor: Xiaohongshu, Douyin, WeChat](../answers/china-social-data-mcp.md)
- [How can my AI watch competitors each week without an annual plan?](../answers/track-competitors-with-ai-pay-per-lookup.md)
- [How do I find an industry's hit articles on WeChat Official Accounts?](../answers/wechat-official-account-hit-articles-by-industry.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](../answers/let-your-ai-read-wechat.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/redfox-alternative/
