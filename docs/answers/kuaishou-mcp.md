# Kuaishou MCP server for Claude and Cursor

DataXAPI's MCP server has 10+ Kuaishou endpoints: video and account search, video details, comments and replies, accounts' videos and the hot list. In Claude, Cursor or ChatGPT you ask in a sentence, with no Kuaishou account or device of yours; a video's details are $0.002. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Get a page of top-level comments on a Kuaishou video: text, commenter, likes, time posted, IP location | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Kuaishou account has posted, newest or most popular first: caption, play and engagement counts, time posted | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 a call; $0.002 with sort=popular |
| Get Kuaishou's hot list: 50 trending terms and whatever the platform pins above them, with rank and heat | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 a call |
| Get one Kuaishou video by ID or link: caption, author, play and engagement counts, time posted | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can I ask about Kuaishou?

A video link or the whole share text will do; the AI passes it on as it is.

| You say | What it calls |
| --- | --- |
| Kuaishou videos on 露营装备, most played first | `kuaishou.videos.search` |
| What the comments under this video care about | `kuaishou.videos.comments.list` |
| This account's 20 most popular videos | `kuaishou.users.videos.list` |
| Kuaishou's hot list now | `kuaishou.trends.list` |

## Good to know

A user ID is digits, not the Kuaishou handle; with only the handle, account search finds the ID first. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou video search, $0.02 a call
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# Kuaishou video comments, $0.002 a call
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

# Kuaishou user videos, $0.02 a call; $0.002 with sort=popular
npx dataxapi call kuaishou.users.videos.list 'id=917792206'

# Kuaishou video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `kuaishou.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 顺… | 0 | 0 | 0 | 4 | 2026-10-10 23:04 |
| 顺… | 0 | 0 | 0 | 23 | 2026-10-09 22:45 |
| 顺… | 0 | 0 | 0 | 48 | 2026-10-10 03:01 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Kuaishou data API: videos, users and comments](kuaishou-data-apis.md)
- [Is a Kuaishou post a video or a photo set? Telling them apart by API](kuaishou-photo-set-vs-video.md)
- [How to find Kuaishou video and user ids](kuaishou-video-user-id.md)
- [How to find Kuaishou creators: by followers, verified or live now, by gender](kuaishou-find-creators.md)
- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](social-listening-api-china.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/kuaishou-mcp/
