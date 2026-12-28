# Douyin API for developers: third-party Douyin data APIs and what they return

Douyin Open Platform gives an app the data of the user who authorises it, and its keyword search of videos is not open at present; to read public videos, accounts, comments, hot lists and Xingtu creators, use a third-party data API. DataXAPI has 50+ Douyin endpoints on one key: a page of video search is $0.02, a page of comments $0.002. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Does Douyin have an official API?

Yes: Douyin Open Platform, for organisations such as companies, sole proprietors and public bodies; an individual can build only mini programs and mini games. It reads the profile, fans and posts of the Douyin user who authorises your app, with up to 5,000 fans. Its keyword search of videos (`aweme.dy.video_search`) is marked an experimental ability that is not open at present.

## Three routes, side by side

Pick by the data you want: your own account goes through the open platform; other people's public posts take one of the other two.

| Route | What you get | What it takes |
| --- | --- | --- |
| Douyin Open Platform | The authorising user's own profile, fans and posts | An organisation, each ability applied for and reviewed in 5 to 7 working days |
| An open-source scraper, or your own | What the web pages show | Producing signatures such as `a_bogus` and `msToken` yourself, your own accounts and proxies, and keeping up with changes |
| A third-party data API (DataXAPI) | Public videos, accounts, comments, hot lists, Ocean Engine indexes and Xingtu creators | One key, paid per call; a failed call is not charged |

## What do DataXAPI's Douyin endpoints return?

The groups most used are below; every endpoint, with a recorded response, is on the Douyin API page.

| You want | Endpoint | Notes |
| --- | --- | --- |
| Videos by keyword | `douyin.videos.search` | Newest or most liked first, filtered by time posted; $0.02 a page |
| One video | `douyin.videos.get` | By video ID, or the link or share text pasted as it is |
| Comments and replies | `douyin.videos.comments.list`, `douyin.comments.replies.list` | About 20 a page, with a cursor for the next |
| Accounts and their videos | `douyin.users.get`, `douyin.users.videos.list` | By `sec_uid` or profile link |
| Hot lists and breakout videos | `douyin.trends.list`, `douyin.videos.trending` | Hot searches, rising topics, and boards such as low-follower hits |
| Keyword heat (Ocean Engine) | `douyin.index.keywords.history` | Daily index for up to 5 words a call |
| Xingtu creators and rates | `douyin.xingtu.creators.search`, `douyin.xingtu.creators.rates.get` | Profiles, audiences and the rate of each kind of work |

## Do I need a Douyin account or cookie?

No. You send a DataXAPI key: no Douyin login, no cookie, no signatures to produce. It reads publicly visible data only; it cannot post, like or comment.

Connected to Claude, Cursor or ChatGPT, you can say “search Douyin for camping videos from the last week and get the comments under the 10 most liked”, and the AI calls these endpoints itself.

## How do third-party Douyin APIs differ?

They differ in three places: whether they have Xingtu and the Ocean Engine index, whether data is read at the call or a day later (T+1), and whether they connect straight into ChatGPT and Claude. DataXAPI has 50+ Douyin endpoints, 10+ for Xingtu and 10 for the Ocean Engine index, read at the call.

Eight services side by side: [Best Douyin data APIs](../compare/best-douyin-data-apis.md) (checked 2026-11-20; we make DataXAPI).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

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

- [Douyin Open Platform: joining as a developer](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform)
- [Douyin Open Platform: fan list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-management/user-data/get-fans-list)
- [Douyin Open Platform: video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)

## Read next

- [Douyin MCP server for Claude and Cursor](douyin-mcp.md)
- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I export Douyin data?](export-douyin-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-third-party-data-apis/
