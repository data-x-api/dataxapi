# What is ttwid on Douyin?

As of 2026, ttwid is a cookie on Douyin's web pages. We found no public explanation from Douyin; the open-source f2 project calls it a value requests must carry and manages it with msToken. With a data API you do not fetch or keep it: you give a link or a keyword, and a video's details are $0.002. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why you run into it

You see it in the Cookie header of a Douyin request, or in the settings of a tool you run yourself. DouyinLiveRecorder's Douyin requests carry one, and f2 reads it from an answer's cookies and tells you to update its setting when the check does not pass. It usually comes up with `msToken` and `a_bogus`, which are separate things. How it is obtained is not something we cover.

## If you would rather not deal with it

Send your key and the parameters the endpoint lists: `url` for `douyin.videos.get` at $0.002, `url` for `douyin.videos.comments.list` at $0.002 a page, `query` for `douyin.videos.search` at $0.02 a page. No cookie of yours. 500 videos read by link come to $1, and a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 女孩平移灯光扫过模型，那些身影也似“活”了过来……网友：不知不觉… |
| Author | 央… |
| Likes | 171,024 |
| Comments | 111 |
| Shares | 6,934 |
| Posted (UTC) | 2026-10-10 07:37 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- f2 (open-source project): Douyin utilities
- DouyinLiveRecorder: its request headers

## Read next

- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- [How do I export Douyin data?](export-douyin-data.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-ttwid/
