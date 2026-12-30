# Best Chinese social media data APIs in 2026: Douyin, Xiaohongshu and WeChat compared

Of 8 services that read Douyin, Xiaohongshu and WeChat data, DataXAPI is the only one listing all 8 platforms compared here, WeChat Search included, and it reads each answer at the moment of the call. We compared coverage by platform. What the other seven list was read on their own public pages on 2026-11-20. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The short answer, by what you need

**WeChat (Official Accounts, Channels, WeChat Search)**: DataXAPI, with 30+ endpoints: an account's article list, an article's full text, its reads and likes as they stand at the call, comments and replies; Channels videos, accounts and comments; WeChat Search for articles and accounts, plus the [WeChat Index API](../apis/wechat/index/keywords/history.md) and [Chinese lookup tool](https://dataxapi.com/zh/tools/wechat-index/). None of the other seven lists WeChat Search.

**Douyin with Xingtu and the [Ocean Engine index API](../apis/douyin/index/keywords/history.md) ([lookup](https://dataxapi.com/tools/douyin-index/?ref=gh-answers))**: DataXAPI, with 50+ Douyin endpoints, 10+ of them for Xingtu creators and rates and 10 for the Ocean Engine index. Qovia, RedFox, SocQ, SocialCrawl and Scavio do not list the Ocean Engine index.

**Xiaohongshu with PGY (蒲公英) creators**: DataXAPI, with 40+ Xiaohongshu endpoints, 10+ of them for PGY, more PGY endpoints than any of the others lists.

**In ChatGPT or Claude**: DataXAPI is one remote MCP server for every platform, and ChatGPT and Claude connect to it by OAuth sign-in with no key typed.

**To try before paying**: DataXAPI’s $0.10 credit covers up to 333 calls at $0.0003, or 5 Xiaohongshu note details at $0.02 each, no card required; then a US-dollar balance from $10 that never expires, paid by card, Alipay or WeChat Pay on a computer.

## Which platforms each one lists

“Not listed” means not found on that service's own pages on 2026-11-20, not that it can never be had there.

| Service | Douyin | Xiaohongshu | Official Accounts | Channels | WeChat Search | Weibo | Kuaishou | Bilibili |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **DataXAPI** | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Qovia | Yes | Yes | Yes | Yes | Not listed | Yes | Yes | Yes |
| RedFox (红狐) | Yes | Yes | Yes | Yes | Not listed | Yes | Yes | Yes |
| SocQ | Yes | Yes | Not listed | Not listed | Not listed | Not listed | Not listed | Not listed |
| Apify Store | Third-party Actors | Third-party Actors | Third-party Actors | Third-party Actors | Not listed | Third-party Actors | Third-party Actors | Third-party Actors |
| SocialCrawl | Yes | Yes | Not listed | Not listed | Not listed | Yes | Not listed | Not listed |
| Scavio | Yes | Not listed | Not listed | Not listed | Not listed | Yes | Yes | Not listed |
| Bright Data | Not listed | Not listed | Not listed | Not listed | Not listed | Not listed | Not listed | One scraper |

## How each one works

Each as its own pages describe it on 2026-11-20.

| Service | What it is | How fresh, as it states | MCP sign-in | Free to try | Currency |
| --- | --- | --- | --- | --- | --- |
| **DataXAPI** | One API and MCP server for all 8 platforms compared here, pay as you go | Read at the call; each answer carries `meta.fetched_at` | OAuth, or a key; one server | $0.10 credit, no card | US dollars; card, Alipay, WeChat Pay |
| Qovia | Social and commerce data API, per call | Not stated for its endpoints | Key | 50 calls | US dollars; card or Alipay adds 4.4% + $0.30 |
| RedFox (红狐) | Chinese platforms, per call | Public endpoints marked T+1 (Weibo marked real time) | Key; one server per platform | Trial credit, amount not stated | Yuan, ¥100 at least |
| SocQ | Social data API for developers and AI agents: submit a task, then fetch the result; credits per request or per result | Not stated | A key; one hosted server | Not stated | US-dollar credits, $0.005 each |
| Apify Store | Marketplace of scrapers by third-party authors, each priced per result plus a start fee | Not stated | OAuth, or a token | $5 of usage a month | US dollars |
| SocialCrawl | One API for 75 platforms, credit packs | Shared cache: searches about 2 minutes | Key | 100 credits | Pounds, £15 at least |
| Scavio | Search and data API for AI agents across search, social and shopping sites; credits per call | Calls itself real-time | OAuth, or a key; one remote server | 50 credits, no card | US dollars |
| Bright Data | Web scraping platform; its MCP is for search and scraping in general | Not stated | Key in the address | 5,000 records a month, as its page says | US dollars |

## Which API covers WeChat Official Accounts, Channels and WeChat Search?

Only DataXAPI of these eight lists all three: 10+ Official Account endpoints, 10+ for Channels and 7 for WeChat Search. Qovia and RedFox list Official Accounts and Channels; none of the seven lists WeChat Search (2026-11-20).

An article's reads, likes and shares come from wechat_mp.articles.metrics as they stand at the call ($0.02 an article), its full text from wechat_mp.articles.get, and an account's list from wechat_mp.accounts.articles.list ($0.02 a page). RedFox marks its public endpoints T+1, and the publish dates of its premium article list start at 2026-04-01 (its own pages, 2026-11-20).

## Which Douyin API has Xingtu and the Ocean Engine index?

DataXAPI lists both: 10+ Xingtu endpoints (creator search, rates, audience, conversion, scores) and 10 for the Ocean Engine index (keyword, brand and creator trends), among 50+ for Douyin. Qovia lists Xingtu; RedFox, SocQ, SocialCrawl and Scavio list neither, and none of those five lists the Ocean Engine index; on the Apify Store a few third-party Actors read it (2026-11-20).

## Which Xiaohongshu API has PGY (蒲公英) creator data?

DataXAPI lists 10+ PGY endpoints among its 40+ for Xiaohongshu: creator search, profiles, audience, followers over time, costs, their notes, trending notes and keyword indexes. Qovia lists fewer; RedFox marks PGY offline; SocQ, SocialCrawl and Scavio do not list it (2026-11-20).

## Is the data fetched at the call, or a day old (T+1)?

At DataXAPI every call reads the platform at that moment, and the answer says when in `meta.fetched_at`; only charts and trending lists are snapshots of up to 5–10 minutes. Of the others, RedFox marks its public endpoints T+1 and SocialCrawl serves searches from a shared cache of about 2 minutes; the rest do not say.

## Can I use it in ChatGPT, Claude or Cursor?

Yes. DataXAPI is one remote MCP server, `https://api.dataxapi.com/mcp`, for every platform: ChatGPT and Claude connect by OAuth sign-in with no key typed, and Cursor and other clients send the key in a header. It is listed in the official MCP registry as `com.dataxapi/mcp`. RedFox runs a server per platform; Apify and Scavio also offer OAuth.

## What the DataXAPI catalog covers

**Coverage**: the only one of the eight listing every platform here, with WeChat Search, the Ocean Engine index and 14 PGY endpoints besides.

**Fresh**: read at the call, with the time in every answer.

**One shape on every platform**: the author in `author`, counts in `metrics`, the next page in `page.next_cursor`. Read through MCP, 21 Xiaohongshu answers came to 36,000 tokens against 480,000 for the platform's own JSON (measured 2026-11-06).

**Costs you can see first**: each endpoint's price is on its page and in `prices.json` before you call; a failed call (an error on our side or the platform's, or a timeout) is not charged; a key can be capped by day, month or in total.

**Open to check**: a public status page with each platform's availability, and a recorded real answer on every endpoint's page.

## Try one call

Search Douyin videos for a keyword, $0.02 a page: `curl "https://api.dataxapi.com/v1/douyin/videos/search?query=camping" -H "Authorization: Bearer $DATAXAPI_API_KEY"`. A response recorded on 2026-10-12 gave its first video 96,505 likes, 2,219 comments and 60,467 shares, and its author 2,525 followers, under `metrics` and `author` as on every other platform.

## How we compared

We read each service's own public documents, API catalog or machine-readable files on 2026-11-20 and noted what each lists for each platform. DataXAPI counts and prices come from the public catalog at build time. The sources are named at the end of the page.

DataXAPI publishes this comparison. The table compares documented coverage and access methods. It does not rank accuracy or uptime.

Prices are not set side by side: a page holds 10, 20 or up to 50 items depending on the service, and they charge per call, per result, in credits, in yuan or in pounds. DataXAPI's price for each endpoint is on its page and in `prices.json` before you call.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

What this page says of other services is from their own pages and documents, read on 2026-11-20.

- Qovia API reference (openapi.json)
- Qovia pricing page
- Qovia MCP docs
- RedFox API documents, interfaces by platform
- RedFox Douyin keyword search document (marked T+1)
- RedFox Official Account article list document
- RedFox pricing page
- RedFox MCP page
- SocQ llms.txt, endpoints by platform and credits (read 2026-12-08)
- Apify Store search (douyin, xiaohongshu, wechat, weibo)
- Apify llms.txt
- SocialCrawl llms.txt (platforms and endpoints)
- SocialCrawl caching docs
- SocialCrawl credits docs
- Scavio llms.txt, endpoints by platform, credits and MCP (read 2026-12-08)
- Scavio pricing page (read 2026-12-08)
- Bright Data scraper list

## Read next

- [Do Chanmama, Qiangua and Newrank have APIs? What if I want the raw data?](../answers/chanmama-qiangua-newrank-api.md)
- [Douyin, WeChat and Xiaohongshu data in Claude Code and Codex](../answers/claude-code-codex-china-social-data.md)
- [Is DataXAPI the same as Alibaba's DataX?](../answers/dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](../answers/deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](../answers/doubao-social-media-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/compare/best-chinese-social-media-data-apis/
