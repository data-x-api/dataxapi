# Is a Kuaishou post a video or a photo set? Telling them apart by API

1 field tells: type is video for a video and image for a photo set, in kuaishou.videos.get ($0.002 a call), the search and a user's posts. A video also has its length, ext.duration in seconds; a photo set has none. DataXAPI reads Kuaishou with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Kuaishou video by ID or link: caption, author, play and engagement counts, time posted | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 a call |
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Get a page of the videos a Kuaishou account has posted, newest or most popular first: caption, play and engagement counts, time posted | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 a call; $0.002 with sort=popular |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why tell them apart?

Kuaishou gives a photo set the same type code as a video, so the raw data does not tell them apart; we tell by whether the post carries a photo set's pictures, and ten photo sets of one recorded search were all marked right. Leave photo sets out before counting plays or lengths.

## Can a search keep one length?

Yes. `kuaishou.videos.search` takes `duration` `under_1_min`, `1_to_5_min` or `over_5_min`, `published_within` `day`, `week` or `month`, and `sort` `latest` or `popular`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou video detail, $0.002 a call
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# Kuaishou video search, $0.02 a call
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# Kuaishou user videos, $0.02 a call; $0.002 with sort=popular
npx dataxapi call kuaishou.users.videos.list 'id=917792206'

# Kuaishou video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out result.json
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

For example:

> search Kuaishou for ‘露营装备’ posts of the last week and count videos and photo sets apart, with the average likes of each

## Read next

- [Kuaishou MCP server for Claude and Cursor](kuaishou-mcp.md)
- [Kuaishou data API: videos, users and comments](kuaishou-data-apis.md)
- [How to find Kuaishou creators: by followers, verified or live now, by gender](kuaishou-find-creators.md)
- [How to find Kuaishou video and user ids](kuaishou-video-user-id.md)
- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](social-listening-api-china.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/kuaishou-photo-set-vs-video/
