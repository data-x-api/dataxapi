# What are verifyFp and s_v_web_id on Douyin?

As of 2026, they are one value under two names: s_v_web_id is a cookie on Douyin's web pages, and verifyFp and fp are the request parameters that carry it. We found no public explanation from Douyin; this is how open-source projects use it. With a data API you handle none of them: a video's details are $0.002. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why you run into them

You see them when your own program reads a Douyin video's details. MediaCrawler's code notes that on that address they go with `uifid`, and that the request gets 403 with a body like `Blocked by ArgusSecurityPlugin Uifid Not Found` when these are missing. f2 uses one routine for `verifyFp` and `s_v_web_id`. How the value is obtained is not something we cover.

## If you would rather not deal with them

Each job is one call. A video from its link: `douyin.videos.get`, $0.002. Its comments: `douyin.videos.comments.list`, $0.002 a page. An account's videos: `douyin.users.videos.list`, $0.002 a page. None takes these values, a signature or a cookie from you. One page of videos from 100 accounts comes to $0.20, and a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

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

- MediaCrawler: Douyin request parameters
- f2 (open-source project): Douyin utilities

## Read next

- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- [How do I export Douyin data?](export-douyin-data.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-verifyfp-s-v-web-id/
