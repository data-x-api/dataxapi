# How to choose a social media data API: failed-call charges, MCP and Chinese platforms

Writing your own scraper means looking after logins, blocks and parsing; a data API takes one key. Compare 4 things first: whether a failed call is charged, whether there is MCP and files for AI to read, how deep Douyin, Xiaohongshu and WeChat go, and how you pay. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-10-29, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Compare these four first

**Failed calls**: timeouts, service errors, deleted objects. Most services say failures are free, but what counts as a failure differs: some go by HTTP status, others count timeouts and failed lookups too.

**MCP and files for AI**: a remote address or a local install; OAuth sign-in or a key; the key in a header or in the URL. Files such as `llms.txt` and `openapi.json` decide whether an AI can read the endpoints by itself.

**Chinese platforms**: most services have Douyin and Xiaohongshu; they differ on comments, replies and play counts. WeChat is where they differ widely: Official Account article lists, reads, text and comments, Channels videos, WeChat Search; each service covers only part of it. Also check whether data is fetched at call time or updated a day later.

**Payment and currency**: US dollars, pounds or yuan; whether Alipay works; the least top-up; whether the balance expires.

## Options side by side

The table is not a ranking. A cell saying the other side's page does not list something means just that.

| Option | MCP and files for AI | Douyin, Xiaohongshu, WeChat | Payment |
| --- | --- | --- | --- |
| SocialCrawl | Local only, `npx socialcrawl-mcp`, with the key in an environment variable; `llms.txt`, `llms-full.txt`, an `llms` file for each platform | Douyin, Xiaohongshu; WeChat not listed on its pages (2026-10-29) | Pounds only on its pages; 100 credits on sign-up; credits never expire |
| RedFox (红狐) | One remote MCP server per platform, with the `REDFOX_API_KEY` header; OAuth not listed on its pages (2026-10-29); `llms.txt` answered 404 (2026-10-29) | Douyin, Xiaohongshu, Official Accounts, Channels; its public endpoints are largely marked T+1, updated a day later | Yuan, ¥100 at least |
| Bright Data | The hosted address takes the token in the URL, or local `npx` | Not listed on its pages (2026-10-29) | US dollars |
| DataXAPI | One remote server, `Authorization: Bearer` with a key, or OAuth; `llms.txt`, `llms-full.txt`, a `.md` version of each page, `openapi.json`, `prices.json` | Douyin, Xiaohongshu; Official Account article lists, text, reads and comments, Channels videos and comments, WeChat Search | A US-dollar balance from $10; Alipay paying in yuan, or a card; $0.10 on sign-up; the balance never expires |

## How DataXAPI differs

**Xingtu and PGY**: 11 Xingtu endpoints, from finding creators to rates, audiences, conversion and metrics; 7 PGY endpoints, from finding creators to audiences, metrics and keyword indexes. Product reviews from Xiaohongshu and TikTok Shop too, all under one key.

**Against Qovia**: a new Qovia account gets 50 trial calls; DataXAPI gives $0.10 in credit, enough for 5 WeChat article calls at $0.02 each. Paying Qovia by card or Alipay adds a 4.4% + $0.30 fee, and USDT 2% + $0.30; at DataXAPI what you top up is what you get. Its WeChat endpoints are four: account search, article lists, reads and Channels search, with no Official Account text or comments, Channels videos or WeChat Search listed. Its MCP docs have Claude Desktop bridged through `mcp-remote` and Node.js, and list no OAuth connection for ChatGPT (2026-11-03).

**WeChat coverage**: Official Account article lists, text, reads and featured comments, Channels videos and comments, and articles and videos from WeChat Search, all under one key. Calls by ID, keyword or account are fetched at call time, and every response carries `meta.fetched_at`.

**MCP**: one remote server, `https://api.dataxapi.com/mcp`, for every platform; clients that take a header send `Authorization: Bearer <key>`, and ChatGPT and Claude connectors sign in with OAuth, with no key typed. Pages are in Chinese and English, and `llms.txt`, `openapi.json` and `prices.json` are public.

## When to use DataXAPI

For Official Account reads, text and comments, for Channels videos and WeChat Search, for the figures as they stand now, to connect by OAuth in ChatGPT or Claude, and to start small by Alipay or in dollars: DataXAPI.

## How to try it on DataXAPI

**Douyin**: search videos with douyin.videos.search (`query`, optionally `sort` and `published_within`); comments with douyin.videos.comments.list (the video ID as `id`), $0.002 a page. **Xiaohongshu**: search notes with xiaohongshu.notes.search (`query`, `sort`).

**Official Accounts**: the article list from wechat_mp.accounts.articles.list (the original ID starting `gh_` as `id`), with reads from wechat_mp.articles.metrics (the long link as `url`), $0.02 an article. The key goes in `Authorization: Bearer <key>`; for the next page pass `page.next_cursor` back as `cursor`, within the hour.

## What to check on the trial

**Whether the fields are there**: call it once for the object you use most, with `view=full` for every field; what the endpoint cannot give is listed in `meta.unavailable`.

**How fresh**: read `meta.fetched_at` in the answer and hold it against the platform's figures right now.

**Paging**: pass `page.next_cursor` back as `cursor` and check that the second page follows on with nothing repeated.

**Speed**: send a short run at 1 a second and watch the `X-RateLimit-Remaining` header; after a top-up it is 5 a second, and can be raised for large volumes.

**Cost**: read the price on the endpoint's page before calling, or send `X-Max-Price`; `meta.billing.amount` in each answer is what that call cost.

## Questions

**Which give Official Account reads?** DataXAPI gives them by article with wechat_mp.articles.metrics, as they stand at the call. RedFox's public endpoints are marked T+1.

**How many requests a second, and what about large volumes?** At DataXAPI it is per account: 1 a second on the free trial, 5 a second after the first top-up; for large volumes and companies it can be raised, and endpoints made to order.

**Which connect by OAuth in ChatGPT?** DataXAPI does, with no key to enter. Qovia's MCP page has Claude Desktop bridge a key through `mcp-remote`.

## Four ways to monitor brand mentions on a small budget

Start a daily digest with one brand term and one page each on Douyin and Xiaohongshu. Over 30 days that is 60 searches costing $1.20. Deduplicate by platform and post ID, then fetch comments only for posts worth reviewing. Hits are a sample. See [DataXAPI prices](https://dataxapi.com/prices.json) for additional pages.

| Approach | Use case | Check first |
| --- | --- | --- |
| Official platform API | Review feedback on your posts | Check whether the grant covers platform search. |
| Self-hosted scraper or login-based MCP | Maintain custom collection rules | Budget for monitoring, parser fixes and backfills. |
| Annual dashboard plan | Share alerts and reports across shifts | Check term limits, seats and export rights. |
| DataXAPI pay per call (no platform login) | Send a few public searches to a sheet daily | Define your own alerts. Comments and details cost extra. |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

- Qovia MCP docs
- SocialCrawl pricing
- SocialCrawl llms.txt
- SocialCrawl Douyin page
- SocialCrawl MCP server
- RedFox pricing
- RedFox MCP
- RedFox platforms
- RedFox llms.txt (404)
- Bright Data MCP on GitHub
- Apify MCP on GitHub
- Apify pricing
- Apify Store pricing models

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](../answers/dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](../answers/deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](../answers/doubao-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](../answers/is-dataxapi-reliable.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](../answers/will-data-api-get-my-account-banned.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-31. The same page on the site: https://dataxapi.com/compare/social-media-data-apis/
