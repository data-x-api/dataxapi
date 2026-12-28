# How do I collect Bilibili data? The creator center, the open platform, scrapers and data APIs

5 ways: your own account's numbers are in Bilibili's creator center; Bilibili's open platform gives only an authorising uploader's own data, with no search among its scopes; the popular list and single videos can be read by hand on the site; for other people's public videos, comments and uploaders, in quantity or on a schedule, write a scraper or use a data API. With DataXAPI a page of video search is $0.002, with no Bilibili account, cookie or wbi signature of yours. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of replies to a Bilibili comment, by the comment's ID and its video's BV number: text, replier, likes, what it answers | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 a call |
| Get a Bilibili user's profile by user number: name, bio, avatar, verification and what it says, follower and following counts | [`bilibili.users.get`](../apis/bilibili/users/get.md) | $0.002 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |
| Get a page of Bilibili's popular videos: title, description, uploader, views, likes, coins, saves, danmaku count, length, section | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 a call |
| Get Bilibili's current hot search terms, up to 50, with rank, heat and the words the list shows for each | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Side by side on what each gets, the account it needs, cost, upkeep and risk. Prices are DataXAPI's current ones; a failed call is not charged.

| Way | What you get | Account and sign-in | Cost | Upkeep | Risk |
| --- | --- | --- | --- | --- | --- |
| The creator center | Your own videos' plays, interactions and followers | Your own account | Free | None | Your own account only |
| The open platform | The authorising user's own profile, videos, articles, live room and the like; no search among the scopes | A developer account, an app, the user's consent | As the platform's documents say | Follows the platform's scope changes | Nothing of anyone else's |
| By hand on the site | What the pages show: titles, plays, likes, comments, the popular list | A browser | Free, but it is hand work | None | Too slow once there is much |
| Your own scraper | Whatever the web endpoints return | The web endpoints want a wbi signature, and the session and IP are yours to manage | A developer's time, and proxies | Repairs when the signature or the endpoints change | Somewhat faster gets -352, faster still HTTP 412 |
| A data API (DataXAPI) | Video search and details, comments and replies, uploaders and their videos, popular videos and hot searches, in one shape | A key; no platform account of yours | Per call, $0.002 | None on your side | No account of yours, so none is at risk |

## Which way?

To review your own account: the creator center. For an app that uploaders sign in to: the open platform. A few dozen videos now and then: by hand on the site. Other people's videos, comments and uploaders in bulk or on a schedule, or fed to a spreadsheet, BI or an AI: a data API, with no accounts to keep and no code to change after signatures and risk controls.

## What does an API get, at what price?

Three pages of search, then 2 pages of comments under the first 30 videos, are 63 calls, $0.126 in all. 100 uploaders checked weekly come to about 400 calls a month, $0.80.

| You want | Endpoint | Price |
| --- | --- | --- |
| Videos for a keyword, newest or most played first | `bilibili.videos.search` | $0.002 a page |
| A video's plays, likes, coins, favourites and danmaku | `bilibili.videos.get` | $0.002 a video |
| A video's comments and replies | `bilibili.videos.comments.list`, `bilibili.comments.replies.list` | $0.002 a page |
| Uploaders for a keyword, with their followers | [`bilibili.users.search`](../apis/bilibili/users/search.md) | $0.002 for about 20 |
| An uploader and all their videos | `bilibili.users.get`, `bilibili.users.videos.list` | $0.002 for about 30 videos |
| The danmaku of one part of a video, with their times | [`bilibili.videos.danmaku.list`](../apis/bilibili/videos/danmaku/list.md) | $0.002 a call |
| The popular list and hot searches | `bilibili.videos.trending`, `bilibili.trends.list` | $0.002 a call |

## How do I get a video's danmaku?

Two calls. First get the video from `bilibili.videos.get` with `view=full` ($0.002); its `ext.cid` is the number of the video's first part. Then pass that as `cid` to `bilibili.videos.danmaku.list` ($0.002). One call returns each danmaku's (bullet comment's) text, the second it appears at, when it was sent, how it is shown and its colour. You get the danmaku the platform has on show: all of them when there are few, and when there are many, as many as it keeps for the video's length, more on a longer video.

## By the job: a month's bill, and how to spend less

Counted over 30 days at the current prices; a failed call is not charged. Put your own numbers in.

| The job | The calls | A month | To spend less |
| --- | --- | --- | --- |
| New videos of 20 uploaders you follow | The first page of each one's videos every day (`bilibili.users.videos.list`, newest first): 600 calls | $1.20 | Stop at the first video you already have; once a week instead comes to about $0.16 |
| A keyword's new videos and their comments | A page of search, newest first, every day, and a page of comments under the 5 most commented: 30 searches and 150 comment pages | $0.36 | Search results already carry plays and comment counts, so skip the details; fetch comments only where there are many |
| Bilibili's hot searches | `bilibili.trends.list` every hour: 720 calls | $1.44 | If every few hours is enough, our [Bilibili hot search page](https://dataxapi.com/tools/hot-search/bilibili/?ref=gh-answers) is refreshed every 4 hours and free to read |

## What does a real call look like?

The request of `bilibili.videos.search` is under “Run it”, and a response recorded for real under “What comes back”. Each video's ID is in `id`, and its plays, likes, favourites and comments in `metrics`; for the next page pass `page.next_cursor` back as `cursor`. The code reads the key from the environment variable `DATAXAPI_API_KEY`; with your own key it runs as it is.

## Does Bilibili have an official API?

Yes. Bilibili's open platform lets uploaders and developers manage the authorising user's own content: its scopes are that user's own profile, videos, articles, live room, shop and the like, and none is search. To read other people's public videos and comments, use a data API.

## What are a BV number and a mid?

A video is named by its BV number (12 characters starting with BV1), or its link or b23.tv short link pasted as it is; an uploader by the user number (mid), the digits after space.bilibili.com/.

## Is the data current?

Calls by ID, keyword or account are fetched at call time, and every response carries `meta.fetched_at`, the time the data was read.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own Bilibili account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili video search, $0.002 a call
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# Bilibili video detail, $0.002 a call
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# Bilibili video comments, $0.002 a call
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# Bilibili video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/bilibili/videos/search" \
  --data-urlencode "query=机械键盘" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `bilibili.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-20.

- [Bilibili creator center](https://member.bilibili.com/platform/home)
- [Bilibili open platform: scope list](https://member.bilibili.com/arcopen/user/config/scopetype)
- yutto issue 876: -352 and 412

## Read next

- [Bilibili API: videos, comments and uploader data](../answers/bilibili-data-apis.md)
- [Bilibili MCP server for Claude and Cursor](../answers/bilibili-mcp.md)
- [How do I export Bilibili comments in bulk?](../answers/export-bilibili-comments.md)
- [Bilibili video comments, newest first, by API](../answers/bilibili-comments-newest-first.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](../answers/ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/how-to-collect-bilibili-data/
