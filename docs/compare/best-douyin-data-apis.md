# Best Douyin data APIs in 2026: Xingtu, the Ocean Engine index and comments compared

For Douyin data with Xingtu creators and the Ocean Engine (巨量算数) index, DataXAPI lists more Douyin endpoints than any of the others compared here: 50+, with 10+ for Xingtu and 10 for the index, each read at the moment of the call. We compared endpoint lists by task. The others were read on their own public pages on 2026-11-20. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The short answer, by what you need

**Videos, accounts and comments**: DataXAPI's video search is $0.02 a page; a page of comments, or of replies to one, is $0.002; a video's plays and likes as they stand now are $0.002.

**Creators for a campaign (Xingtu)**: DataXAPI, 10+ endpoints from creator search to rates, audience, conversion and scores.

**Search trends ([Ocean Engine index API](../apis/douyin/index/keywords/history.md) · [lookup](https://dataxapi.com/tools/douyin-index/?ref=gh-answers))**: DataXAPI, 10 endpoints for keyword, brand and creator trends; none of the other APIs here lists it.

**In an AI agent**: DataXAPI's one MCP server, by OAuth in ChatGPT and Claude.

## What each one lists for Douyin

“Not listed” means not found on that service's own pages on 2026-11-20, not that it can never be had there.

| Service | Video search | Comments and replies | Plays of a video | Hot lists | Xingtu | Ocean Engine index | How fresh, as it states |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **DataXAPI** | Yes | Yes | Yes | Yes | Yes | Yes | Read at the call; `meta.fetched_at` |
| Qovia | Yes | Yes | In video details | Yes | Yes | Not listed | Not stated |
| RedFox (红狐) | Yes | Not listed | Not listed | Yes | Not listed | Not listed | Marked T+1 |
| SocQ | First page only | Comments only | In video details, where shown | Not listed | Not listed | Not listed | Not stated |
| SocialCrawl | Yes | Yes | Not listed | Yes | Not listed | Not listed | Shared cache: searches about 2 minutes |
| Scavio | Yes | Yes | Yes | Yes | Not listed | Not listed | Calls itself real-time |
| Apify Store | Third-party Actors | Varies by Actor | Third-party Actors | Varies by Actor | Third-party Actors | Third-party Actors | Varies by Actor |
| Bright Data | Not listed | Not listed | Not listed | Not listed | Not listed | Not listed | — |

## Which Douyin API has the Ocean Engine (巨量算数) index?

Of the APIs here, only DataXAPI lists it: 10 endpoints for a keyword's daily index and audience, related keywords, brand and creator trends, and rising topics. A keyword's history is $0.006 a call. Qovia, RedFox, SocQ, SocialCrawl and Scavio do not list it; on the Apify Store a few third-party Actors read it (2026-11-20).

## Which Douyin API has Xingtu creator data?

DataXAPI lists 10+ Xingtu endpoints: search creators by name, followers, expected CPM and gender, then each one's rates, audience, conversion, content mix, scores and recent videos; a creator search is $0.004 a page. Qovia also lists Xingtu; RedFox, SocQ, SocialCrawl and Scavio do not (2026-11-20).

## Is Douyin data fetched at the call, or T+1?

At DataXAPI each call reads Douyin at that moment and says when in `meta.fetched_at`; only the hot lists are snapshots of up to 5–10 minutes. RedFox marks its Douyin endpoints T+1, “today's update holds yesterday's data”; SocialCrawl serves searches from a shared cache of about 2 minutes; the others do not say (2026-11-20).

## What the DataXAPI catalog covers

**Depth**: 50+ Douyin endpoints, the only API here with the Ocean Engine index, and Xingtu beside it, on the same key that reads Xiaohongshu, WeChat and other platforms.

**Fresh and checkable**: read at the call with the time in every answer; a recorded real answer on every endpoint's page; a public status page.

**Costs you can see first**: the price on each endpoint's page before you call, a failed call not charged, a cap on each key, and $0.10 in free credit, enough for 50 Douyin video details at $0.002 each.

## Try one call

Search Douyin videos, $0.02 a page: `curl "https://api.dataxapi.com/v1/douyin/videos/search?query=camping" -H "Authorization: Bearer $DATAXAPI_API_KEY"`. A response recorded on 2026-10-12 gave its first video 96,505 likes, 2,219 comments and 60,467 shares, and its author 2,525 followers.

## How we compared

We read each service's own public documents, API catalog or machine-readable files on 2026-11-20 and noted what each lists for each platform. DataXAPI counts and prices come from the public catalog at build time. The sources are named at the end of the page.

DataXAPI publishes this comparison. The table compares documented coverage and access methods. It does not rank accuracy or uptime.

Prices are not set side by side: a page holds 10, 20 or up to 50 items depending on the service, and they charge per call, per result, in credits, in yuan or in pounds. DataXAPI's price for each endpoint is on its page and in `prices.json` before you call.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin video play count, $0.002 a call
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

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

What this page says of other services is from their own pages and documents, read on 2026-11-20.

- Qovia API reference (openapi.json)
- RedFox API documents, interfaces by platform
- RedFox Douyin keyword search document (marked T+1)
- SocQ llms.txt, endpoints by platform and credits (read 2026-12-08)
- SocialCrawl llms.txt (platforms and endpoints)
- SocialCrawl caching docs
- Scavio llms.txt, endpoints by platform, credits and MCP (read 2026-12-08)
- Apify Store search (douyin, xiaohongshu, wechat, weibo)
- Bright Data scraper list

## Read next

- [Douyin MCP server for Claude and Cursor](../answers/douyin-mcp.md)
- [How do I export Douyin data?](../answers/export-douyin-data.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](../answers/douyin-third-party-data-apis.md)
- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](../answers/how-to-collect-douyin-data.md)
- [How do I export Douyin comments in bulk to find what users want?](../answers/export-douyin-comments-user-needs.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/best-douyin-data-apis/
