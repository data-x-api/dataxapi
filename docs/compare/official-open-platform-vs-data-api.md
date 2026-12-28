# Official open platform or third-party data API? What each gives, by platform

It depends on whose data you want: an official open platform gives the data of the user who authorises your app, which suits an app those users sign in to; to read other people's public content, such as videos and notes for a keyword, any video's comments or any account's videos, use a third-party data API. With DataXAPI one key reads 90+ platforms, and a page of Douyin video search is $0.02, with no platform account or user consent. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do they differ?

Side by side on whose data each reads, the account it needs, cost, upkeep and risk.

| Aspect | Official open platform | Third-party data API (DataXAPI) |
| --- | --- | --- |
| Whose data | The authorising user's own | Public content: any video, comment or account, and keyword search |
| Account and sign-in | A developer account and an app, on some a company's qualification; reviewed scopes, and each user's consent | A key; no platform account and no user consent |
| Cost | By each platform's rules, some of it paid (Weibo's business data API, for one) | Per call, each endpoint's price on its page; a failed call is not charged |
| Upkeep | A signing, consent and field set for each platform, each changing on its own | One shape for every platform: the author in `author`, counts in `metrics`, the next page in `page.next_cursor` |
| Risk | The platform's scopes and limits apply, and going past them can get you limited | Public data only, no posting, and no account of yours |

## What does each platform's open platform give?

The table is what each platform's own documents said on 2026-11-20; the DataXAPI column is the matching endpoint that reads other people's public content.

| Platform | What its open platform gives | Keyword search of others' content | DataXAPI |
| --- | --- | --- | --- |
| Douyin | The authorising user's own videos, followers and the like | Needs its own permission, 抖音视频垂搜（对外） | `douyin.videos.search`, $0.02 a page |
| Xiaohongshu | Only `basic_info` for now (nickname, avatar, gender, region); reading notes is marked planned | None | `xiaohongshu.notes.search`, $0.02 a page |
| Kuaishou | After a qualification, the authorising user's own videos, up to 200 a page | None in its documents | `kuaishou.videos.search`, $0.02 a page |
| Bilibili | The authorising user's own profile, videos, articles, live room, shop and the like | None among its scopes | `bilibili.videos.search`, $0.002 a page |
| Weibo | Ordinary endpoints centre on the authorising user; `comments/show` returns only authorised users' comments | In the business data API, for companies, partly paid | `weibo.posts.search`, $0.002 a page |
| Official Accounts | Only with the credentials of an account you run or that authorised you | None | `wechat.posts.search`, $0.02 a page |

## Which one?

For an app that a platform's users sign in to, managing their own content and data: the official open platform. To read other people's public content for research, monitoring, topics, competitors, or an AI: a data API. The two go together: your own accounts through the platform, other people's public data through the API.

## What does a real call look like?

The request of `douyin.videos.search` is under “Run it”, and a response recorded for real under “What comes back”. The keyword search an open platform asks a permission for is one call on a key here; each video's ID is in `id`, and likes, comments, shares and saves in `metrics`. The code reads the key from the environment variable `DATAXAPI_API_KEY`; with your own key it runs as it is.

## Can a third-party data API read private data?

No. DataXAPI reads public data only and cannot post; your own account's back-end numbers are in each platform's own back end.

## Does a data API need a platform account or user consent?

No. Only DataXAPI's key, in the header `Authorization: Bearer <key>`; in an AI client such as Claude or ChatGPT, through MCP at `https://api.dataxapi.com/mcp`.

## Is the data current?

Calls by ID, keyword or account are fetched at call time, and every response carries `meta.fetched_at`, the time the data was read.

## Official API pricing

- [YouTube Data API quota costs (2026): is it free, what each call spends, and the 100-searches-a-day limit](https://dataxapi.com/official-api-pricing/youtube/?ref=gh-answers)
- [Is the Telegram API free? Bot API, MTProto (api_id) and Gateway pricing (2026)](https://dataxapi.com/official-api-pricing/telegram/?ref=gh-answers)

---

Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/compare/official-open-platform-vs-data-api/?ref=gh-answers)

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Kuaishou video search, $0.02 a call
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  --data-urlencode "query=露营" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

- [Douyin open platform: video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)
- [Xiaohongshu open platform: scopes](https://openaccount.xiaohongshu.com/docs/scope)
- [Kuaishou open platform: the user's videos](https://open.kuaishou.com/platformDocs/openAbility/contentManagement/searchForVideos)
- [Bilibili open platform: scope list](https://member.bilibili.com/arcopen/user/config/scopetype)
- [Weibo open platform: comments/show](https://open.weibo.com/wiki/2/comments/show)
- [Weibo open platform: business data API](https://open.weibo.com/wiki/%E5%95%86%E4%B8%9A%E6%95%B0%E6%8D%AEAPI)
- [WeChat's documentation for Official Accounts](https://developers.weixin.qq.com/doc/subscription/guide/)

## Read next

- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](../answers/social-listening-api-china.md)
- [China social media data API: one key for Xiaohongshu, Douyin, WeChat](../answers/one-key-china-social-data-api.md)
- [How many tokens does a social media API response take in an AI? Every endpoint measured](../answers/social-media-api-token-benchmark.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](../answers/api-response-too-many-tokens.md)
- [Is DataXAPI the same as Alibaba's DataX?](../answers/dataxapi-is-not-datax.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/official-open-platform-vs-data-api/
