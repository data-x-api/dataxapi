# Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu

Four steps, on one key for all 3 platforms: search Weibo, Douyin and Xiaohongshu for your brand terms on a schedule; pick out the posts with the most engagement; read their comments for what people say; raise an alert when something moves. With DataXAPI, 10 brand terms checked daily on all three come to $12.60 a month. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |
| Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool | [`douyin.index.brands.history`](../apis/douyin/index/brands/history.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which endpoint does each step?

All three return the same kind of post object, so one table compares them.

To decide what to open first, try the [Douyin and RedNote shortlist](../apis/douyin/videos/search.md). One page each cost $0.04 before any comment lookups.

For this [one-time sample of 20 labeled comments](https://dataxapi.com/solutions/word-of-mouth/?ref=gh-answers#comment-sample), searching for two brands on Douyin and Xiaohongshu and reading one page of comments on each of four posts cost $0.124 in total.

| Step | Weibo | Douyin | Xiaohongshu |
| --- | --- | --- | --- |
| Search brand terms | `weibo.posts.search` (newest first) | `douyin.videos.search` (newest available) | `xiaohongshu.notes.search` (newest available) |
| Read comments | `weibo.posts.comments.list` | `douyin.videos.comments.list` | `xiaohongshu.notes.comments.list` |
| Watch heat | `weibo.trends.list` hot searches | `douyin.index.brands.history` brand index | `xiaohongshu.pgy.keywords.history` search index |

## What does a month cost?

10 brand terms, one page a day on each platform: Weibo 300 × $0.002 = $0.60, Douyin 300 × $0.02 = $6, Xiaohongshu 300 × $0.02 = $6: $12.60. With Xiaohongshu every 3 days instead, about $8.60. A failed call is not charged.

## Can I do it without code?

Yes. The ready-made Skill, Keyword search and mentions, searches several platforms at once. Or connect DataXAPI to Claude or ChatGPT and say: “Every day, check Weibo, Douyin and Xiaohongshu for new posts about my brand, take the 10 with the most engagement and sum up the negative comments.” The AI calls these endpoints itself.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Weibo realtime search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `weibo.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- [BettaFish has no data: how do I feed it public Xiaohongshu and Douyin data?](bettafish-data-source.md)
- [Product reviews and comments from Chinese social media in bulk](product-reviews-chinese-social-media.md)
- [How do I add a Xiaohongshu or Douyin Skill to my AI?](xiaohongshu-douyin-skill.md)
- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/chinese-social-media-brand-monitoring/
