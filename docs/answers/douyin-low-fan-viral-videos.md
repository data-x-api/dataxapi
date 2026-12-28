# How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?

At $0.002 a page, DataXAPI's Douyin video board with board=low_fan gives them in bulk: videos with few followers behind them and many plays or likes, useful for finding topics you can repeat. It covers the last day, with plays, likes and the author's followers. For one field, search a keyword at $0.02 a page and filter by the author's followers. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin video board for the last day: breakouts from small accounts, highest like rate, highest completion rate or highest follow rate | [`douyin.videos.trending`](../apis/douyin/videos/trending.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Two ways to pull them

The board is the cheap, ready-made list; the search is the one you can aim.

| Compare | The board | Keyword search |
| --- | --- | --- |
| Endpoint | `douyin.videos.trending`, `board=low_fan` | `douyin.videos.search`, `sort=popular`, with `published_within` if you like |
| Who decides what counts as low | The board; no parameter changes it | You: filter on `author.followers` |
| By field or topic | No: it takes no keyword | Yes |
| Plays | In the answer | Not in the answer: `douyin.videos.metrics` at $0.002 a video |

## What it comes to

One page of the board a day is 30 × $0.002, $0.06 a month. All four boards (`low_fan`, `high_like`, `high_completion`, `high_follow`) come to $0.24. 10 keywords searched once a day are 300 calls at $0.02, $6. Plays for 50 videos you kept add $0.10.

## Good to know

The board only gives the last day and has no date to choose, so to look back, keep a copy each day. A page usually holds 9; go on with `cursor` while `page.has_more` is true, each page one call. For scale, one recorded result was by an author with about 56,000 followers and had about 108 million plays.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trending videos, $0.002 a call
npx dataxapi call douyin.videos.trending

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video play count, $0.002 a call
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# Douyin trending videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.trending --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.trending` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Views | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 对抗路选手… | 小… | 3,791,034 | 107,542,051 | 2026-10-10 12:20 |
| 谁的小时候还没有个八音盒的生日礼物了 八音盒pro plus m… | 大… | 1,133,508 | 27,009,178 | 2026-10-05 10:09 |
| 日常“挂壁” 不是在八卦 就是在八卦的… | 牛… | 1,962,890 | 36,065,853 | 2026-10-08 13:39 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Where are a Douyin video's commenters? Exporting and counting comment IP locations](douyin-comment-ip-location-stats.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-low-fan-viral-videos/
