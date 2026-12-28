# Kuaishou data API: videos, users and comments

Kuaishou Open Platform reads the authorising user's own videos, and its documents list no comment or search endpoint; to find videos by keyword and read any video's details and comments or any account's videos, use a third-party data API. DataXAPI has 10+ Kuaishou endpoints: a video's details or a page of its comments is $0.002, a page of video search $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Get one Kuaishou video by ID or link: caption, author, play and engagement counts, time posted | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 a call |
| Get a page of top-level comments on a Kuaishou video: text, commenter, likes, time posted, IP location | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 a call |
| Search Kuaishou accounts by terms, a page at a time, with only verified accounts or only those live now, by gender, or ordered by followers | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 a call |
| Get a Kuaishou user's profile by user ID: name, handle, bio, follower, following and post counts, total likes, verification | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 a call |
| Get a page of the videos a Kuaishou account has posted, newest or most popular first: caption, play and engagement counts, time posted | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 a call; $0.002 with sort=popular |
| Get Kuaishou's hot list: 50 trending terms and whatever the platform pins above them, with rank and heat | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Does Kuaishou have an official API?

Yes. Kuaishou Open Platform needs a qualification first, with company, legal representative and admin details, before an app can be made. Its video endpoints (`/openapi/photo/list`, `/openapi/photo/info`) read the authorising user's own videos, up to 200 a page; we found no comment or search endpoint in its documents.

## What do DataXAPI's Kuaishou endpoints return?

A video ID is the part of its link that starts with 3x; a user ID is digits (not the Kuaishou handle). With only a link or share text, paste it into `url` as it is.

| You want | Endpoint | Price |
| --- | --- | --- |
| Videos by keyword | `kuaishou.videos.search` | $0.02 a page |
| Accounts by keyword | `kuaishou.users.search` | $0.02 a page |
| One video: plays and engagement | `kuaishou.videos.get` | $0.002 |
| Comments and replies | `kuaishou.videos.comments.list`, `kuaishou.comments.replies.list` | $0.002 a page |
| An account and its videos | `kuaishou.users.get`, `kuaishou.users.videos.list` | $0.02 a page, newest or most popular first |
| The hot list | `kuaishou.trends.list` | $0.002, 50 trending terms |

## What makes scraping Kuaishou hard?

The web pages want a device identity (parameters such as `did` and `kww`) and a login, and ask for verification once requests come fast. With a data API you send a key: no account, cookie or device.

For example, one page of video search and a page of comments under 20 of the videos is 1 × $0.02 + 20 × $0.002, $0.06 in all. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou video search, $0.02 a call
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# Kuaishou video detail, $0.002 a call
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# Kuaishou video comments, $0.002 a call
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [Kuaishou Open Platform: getting started](https://open.kuaishou.com/platformDocs/newGuide/entry)
- [Kuaishou Open Platform: the user's videos](https://open.kuaishou.com/platformDocs/openAbility/contentManagement/searchForVideos)

## Read next

- [Kuaishou MCP server for Claude and Cursor](kuaishou-mcp.md)
- [How to find Kuaishou video and user ids](kuaishou-video-user-id.md)
- [How to find Kuaishou creators: by followers, verified or live now, by gender](kuaishou-find-creators.md)
- [Is a Kuaishou post a video or a photo set? Telling them apart by API](kuaishou-photo-set-vs-video.md)
- [How to read the IP location of accounts and comments in bulk: 28 endpoints on 8 platforms](ip-location-by-platform.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/kuaishou-data-apis/
