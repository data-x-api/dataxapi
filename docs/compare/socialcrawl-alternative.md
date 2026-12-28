# SocialCrawl alternative for Douyin, Xiaohongshu and WeChat data

Scraping Douyin and Xiaohongshu yourself means maintaining logins, anti-bot handling and parsers; a data API is called with a key. SocialCrawl charges 5 credits a row returned on Douyin and Xiaohongshu and has no WeChat; for Official Accounts, Channels, WeChat Search and deeper Douyin and Xiaohongshu data, DataXAPI fits. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-10-29, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## SocialCrawl and DataXAPI side by side

SocialCrawl charges in credits bought in pounds: Starter is £15 for 2,500 credits, £0.006 a credit; Pro is £299 for 150,000, about £0.002 a credit. The pound figures below use these two packs.

| Item | SocialCrawl | DataXAPI |
| --- | --- | --- |
| Douyin search, 20 videos | 5 credits a row returned, 100 for 20: £0.60 on Starter, about £0.20 on Pro; up to 25 rows a call | $0.02 a page |
| Douyin plays | Returned as null; its docs say Douyin does not publish plays off the platform | douyin.videos.metrics gives a video's plays and likes, $0.002 a call |
| Xiaohongshu search, 20 notes | 5 credits a row returned, 100 for 20 | $0.02 a page |
| WeChat | Official Accounts, Channels and WeChat Search not listed on its pages (2026-10-29) | Official Account article lists, text, reads and comments; Channels videos and comments; WeChat Search |
| Other Chinese platforms | Bilibili, Weibo and Zhihu not listed on its pages (2026-10-29); its list has only `kwai` | Kuaishou, Bilibili, Weibo, Zhihu |
| Freshness | Has a cache: profiles about 15 minutes, posts about 10, comments about 5, search about 2 | Fetched at call time; every response carries `meta.fetched_at` |
| Payment | Pounds only | A US-dollar balance from $10; Alipay paying in yuan, or a card; $0.10 on sign-up; the balance never expires |
| MCP | Local only, `npx socialcrawl-mcp`, with the key in `SOCIALCRAWL_API_KEY`; no remote address; OAuth not listed on its pages (2026-10-29) | Remote, `https://api.dataxapi.com/mcp`, with `Authorization: Bearer <key>` or OAuth |

## How DataXAPI differs

**All of WeChat**: Official Account article lists, text, reads and featured comments; Channels videos, collections and comments; articles and videos from WeChat Search. **Deeper Douyin and Xiaohongshu**: beyond search, profiles and comments, Douyin plays, Douyin's Xingtu and trend index, Xiaohongshu comment replies, Xiaohongshu's PGY.

Fetched at call time, with `meta.fetched_at` on every response. A remote MCP address, with OAuth for ChatGPT and Claude connectors and nothing to install. Pages in Chinese and English; Alipay paying in yuan, or a card, into a US-dollar balance.

## When to use DataXAPI

For the Chinese market, for Official Accounts, Channels and WeChat Search, for Bilibili, Weibo and Zhihu, for Douyin play counts and Xiaohongshu comment replies, to connect directly in ChatGPT or Claude, and to pay by Alipay: DataXAPI.

## How to switch

**Douyin**: search becomes douyin.videos.search (`query`, optionally `sort` and `published_within`); profile becomes douyin.users.get and the video list douyin.users.videos.list, both taking `id` (the sec_uid starting `MS4w`) or `url`; a single video becomes douyin.videos.get; comments become douyin.videos.comments.list and replies douyin.comments.replies.list (`id` the comment, `post_id` the video); user search becomes douyin.users.search; the hot search list becomes douyin.trends.list.

**Xiaohongshu**: search becomes xiaohongshu.notes.search, profile xiaohongshu.users.get, the note list xiaohongshu.users.notes.list, note details xiaohongshu.notes.get, comments xiaohongshu.notes.comments.list.

**Everywhere**: the key goes in `Authorization: Bearer <key>`; lists are in `data.items`; for the next page pass `page.next_cursor` back as `cursor`, within the hour.

## Questions

**Can SocialCrawl get Official Account articles?** Its platform list has no WeChat, Official Accounts, Channels or WeChat Search (2026-10-29). DataXAPI's wechat_mp.accounts.articles.list lists an account's articles by its original ID, $0.02 a page.

**Why are SocialCrawl's Douyin plays null?** Its docs say Douyin does not publish plays off the platform. DataXAPI's douyin.videos.metrics returns a video's plays and likes by its ID.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video play count, $0.002 a call
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- SocialCrawl pricing
- SocialCrawl llms.txt
- SocialCrawl llms-full.txt
- SocialCrawl Douyin page
- SocialCrawl Douyin endpoints file
- SocialCrawl Xiaohongshu endpoints file
- SocialCrawl MCP server
- SocialCrawl sitemap (Korean pages)

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](../answers/dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](../answers/deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](../answers/doubao-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](../answers/is-dataxapi-reliable.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](../answers/will-data-api-get-my-account-banned.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/socialcrawl-alternative/
