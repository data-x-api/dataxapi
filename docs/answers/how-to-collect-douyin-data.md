# How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs

5 ways: your own account's numbers are in Douyin's creator center; the open platform gives only an authorising account's own data; keyword and brand heat is in Ocean Engine's index (巨量算数); for other people's public videos, comments and accounts, in quantity or on a schedule, write a scraper or use a data API. With DataXAPI a video's data is $0.002 and a page of 20 comments $0.002, with no Douyin account of yours. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Creators' rates and campaign results are in Xingtu (巨量星图), for brand and agency accounts; the API reads them too, below.

| Way | What you get | What it takes | For |
| --- | --- | --- | --- |
| The creator center | Your own videos' plays, interactions and followers | Your own account | Reviewing your own account |
| The open platform | What an authorising account itself published | An app, a reviewed permission, the user's consent | Apps that Douyin users sign in to |
| [Ocean Engine index API](../apis/douyin/index/keywords/history.md) · [lookup](https://dataxapi.com/tools/douyin-index/?ref=gh-answers) | Keywords' and brands' Douyin index, related words, audiences | Looking up one at a time on its site | Heat before a campaign |
| Your own scraper | Whatever you can keep working | Signatures such as a_bogus, cookies, proxies, and repairs when the site changes | A developer and much data |
| A data API (DataXAPI) | Videos, comments, accounts, and the index's and Xingtu's data, in one shape | A key, paid per call | Much data, on a schedule, or for an AI |

## What does an API get, at what price?

Pay per call with no subscription. The [status page](https://dataxapi.com/status/?ref=gh-answers) is public. The [terms](https://dataxapi.com/terms/?ref=gh-answers) offer no SLA credits. For 10,000 comments: 500 pages × $0.002, $1.00. An account's 500 videos: 25 pages, $0.05. A failed call is not charged.

| You want | Endpoint | Price |
| --- | --- | --- |
| Videos for a keyword | `douyin.videos.search` | $0.02 for about 8 |
| All of an account's videos | `douyin.users.videos.list` | $0.002 for about 20 |
| A video's caption and numbers | `douyin.videos.get` | $0.002 a video |
| A video's comments | `douyin.videos.comments.list` | $0.002 for about 20 |
| Hashtags by keyword, with views and how many people took part (the latter with `view=full`) | [`douyin.hashtags.search`](../apis/douyin/hashtags/search.md) | $0.02 for about 20 |
| Music by song or performer, with how many have used it | [`douyin.music.search`](../apis/douyin/music/search.md) | $0.02 for about 10 |
| A keyword's Douyin index by day | `douyin.index.keywords.history` | $0.006 for 1 to 5 words |
| A Xingtu creator's median plays, interaction and completion rates | `douyin.xingtu.creators.metrics` | $0.004 a call |

## Will a scheduled job keep running?

When Douyin changes its pages or its signatures (a_bogus, for one), a scraper of your own needs fixing. With a data API that is ours to follow: your request and the fields you read stay the same, stable fields only grow, and a change you must act on is in the changelog first. When a call fails it is retried within the same call, and switched to a backup route where the endpoint has one; if it still gets nothing, you get an error that says why, nothing is charged, and it tells you how long to wait.

Whether each Douyin endpoint is live right now is public on the [status page](https://dataxapi.com/status/?ref=gh-answers). What the signatures are: [a_bogus and X-Bogus on Douyin](douyin-a-bogus-x-bogus.md).

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own Douyin account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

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

For example:

> take this Douyin account's latest 100 videos as a table: caption, time, likes, comments, saves, shares, most liked first

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-15.

- [Douyin creator center](https://creator.douyin.com/)
- [Douyin open platform: video data](https://open.douyin.com/platform/resource/docs/ability/open-data/video-data-solution/)
- [Ocean Engine's index](https://trendinsight.oceanengine.com/)
- [Xingtu](https://www.xingtu.cn/)

## Read next

- [How do I export Douyin data?](export-douyin-data.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [Douyin MCP server for Claude and Cursor](douyin-mcp.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/how-to-collect-douyin-data/
