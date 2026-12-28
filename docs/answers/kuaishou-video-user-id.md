# How to find Kuaishou video and user ids

A video ID is the part starting with 3x after kuaishou.com/short-video/ in its web link; a user ID is digits, not the Kuaishou handle. With only a v.kuaishou.com short link or the whole share text, give it to DataXAPI's video details endpoint as it is, $0.002, and the answer carries the video's and the author's IDs. DataXAPI reads Kuaishou with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Kuaishou video by ID or link: caption, author, play and engagement counts, time posted | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 a call |
| Get a Kuaishou user's profile by user ID: name, handle, bio, follower, following and post counts, total likes, verification | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 a call |
| Search Kuaishou accounts by terms, a page at a time, with only verified accounts or only those live now, by gender, or ordered by followers | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 a call |
| Get a page of top-level comments on a Kuaishou video: text, commenter, likes, time posted, IP location | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 a call |
| Get a page of the replies under a Kuaishou comment, by the comment's ID and its video's ID: text, replier, likes, time posted, IP location | [`kuaishou.comments.replies.list`](../apis/kuaishou/comments/replies/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do the two IDs look like?

A comment ID comes in the comment endpoint's answer and goes with the video ID to get replies.

| ID | Example | From |
| --- | --- | --- |
| Video ID | `3x5pf8ia4zc76tc` | `kuaishou.com/short-video/3x…`; `id` in search and video lists |
| User ID | `917792206` | A video's `author.id`, or account search |
| Kuaishou handle | A name the account chose | Not taken as is; `kuaishou.users.search` turns it into a user ID |

## How do I use share text?

The app copies a whole passage ending in “点击链接，打开【快手】直接观看！”; put all of it into `url` without picking out the link, and the short link is opened once to see which video it leads to.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou video detail, $0.002 a call
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# Kuaishou user profile, $0.02 a call
npx dataxapi call kuaishou.users.get 'id=917792206'

# Kuaishou user search, $0.02 a call
npx dataxapi call kuaishou.users.search 'query=人民日报'

# Kuaishou user search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call kuaishou.users.search 'query=人民日报' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `kuaishou.videos.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Author | 人… |
| Likes | 214,274 |
| Comments | 2,420 |
| Shares | 1,615 |
| Views | 4,677,862 |
| Posted (UTC) | 2026-10-07 02:29 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Kuaishou data API: videos, users and comments](kuaishou-data-apis.md)
- [How to find Kuaishou creators: by followers, verified or live now, by gender](kuaishou-find-creators.md)
- [Kuaishou MCP server for Claude and Cursor](kuaishou-mcp.md)
- [Is a Kuaishou post a video or a photo set? Telling them apart by API](kuaishou-photo-set-vs-video.md)
- [How to read the IP location of accounts and comments in bulk: 28 endpoints on 8 platforms](ip-location-by-platform.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/kuaishou-video-user-id/
