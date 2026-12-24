# Comments and word of mouth: What are people praising and complaining about under this post?

Comments and word of mouth runs on 13 platforms: the example run makes 3 calls and costs at most $0.006.

Gets the comments under one post page after page, as one table: text, commenter, likes, replies, time. Every page is one call charged on its own. What people praise and complain about is for your own agent to read off the table.

**Comments under one TikTok video**

| Comment | Likes | Replies |
| --- | --- | --- |
| Let's go to Andromeda lol.😅… | 1,430 | 37 |
| but sure lets say that space is… | 297 | 13 |
| Can’t believe this stuff is maki… | 875 | 4 |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [TikTok video comments](../apis/tiktok/videos/comments/list.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill comment-analysis from https://dataxapi.com/skills/comment-analysis.zip.

[Download the package](https://dataxapi.com/skills/comment-analysis.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.006 (at most. A failed call is never charged)
- Calls: 3 (with the example inputs)
- Hard ceiling: 10 calls, no run is opened above $0.05

## Ask it like this

- What are people praising and complaining about under this Douyin video? Read three pages of comments.
- Pull the comments on this post and group them: what do buyers like, and what puts them off?
- Which comments under this video got the most likes, and what do they say?

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run comments platform=douyin id=7694940173372575014 pages=3 --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [Douyin video comments](../apis/douyin/videos/comments/list.md) `GET /v1/douyin/videos/comments/list` | 3 × $0.002 | $0.006 |

3 calls · at most $0.006. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run comments platform=douyin id=7694940173372575014 pages=3 --yes --max-spend 0.006 --out comments.csv
```

3. Line everything up in one table: 6 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Text | Commenter | Likes | Replies | Posted at |
| --- | --- | --- | --- | --- |
| Better than I expected at this price | campwithjo | 2481 | 36 | 2026-10-11T12:14:09Z |
| The battery is nowhere near what they claim, flat in two days | ridge.coffee | 1032 | 58 | 2026-10-11T13:02:41Z |
| Link please, I want one for my parents | northtrail | 764 | 12 | 2026-10-12T00:47:20Z |

All 6 columns: `comment_id` (Comment ID), `text` (Text), `author` (Commenter), `likes` (Likes), `replies` (Replies), `published_at` (Posted at)

## What a real run returned

Run on 2026-10-13: one Douyin video, two pages of comments. The range of likes is from the same video's first page, recorded on 2026-10-16.

- Two calls, 20 comments a page: 40 comments.
- All 6 columns are filled on all 40 rows: the comment's ID, its text, who wrote it, likes, replies and when.
- On the page of 2026-10-16 the 20 comments had from 5 to 11,209 likes, a wide spread: sort by likes and read the top few first.

## Want it on a schedule? Call the endpoint from cron

No need to ask an AI each time: hand this endpoint to a scheduler, every day at 9:00, and keep each answer in a dated file.

[TikTok video comments](../apis/tiktok/videos/comments/list.md) `GET /v1/tiktok/videos/comments/list` · $0.002

Keep the first page each day and compare it with the day before by comment ID: new IDs are comments new on the first page that day, and the same comment's likes and replies show where the talk is going.

```bash
# after crontab -e, put your key on the first line (on your own machine only)
DATAXAPI_API_KEY=<your key>
# every day at 9:00, one file per run
0 9 * * * curl -sG "https://api.dataxapi.com/v1/tiktok/videos/comments/list" --data-urlencode "id=7665840565958872333" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/tiktok-comments-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

$0.002 a call at the current price; a failed call is not charged. Every day at 9:00 is at most 30 calls in 30 days: about $0.06 at the current price.

The endpoint's page has every parameter, a real answer (names and text swapped for examples) and how its pages work.

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The platform the post is on | `douyin` |
| `id` | text | ID of the post (a video, a note or a post) | `7694940173372575014` |
| `pages` | integer | How many pages of comments at most; each page is a call charged on its own. 1 to 10. Default: 3 | `3` |

## Last real run

- Date: 2026-10-13
- Platforms: Douyin
- Calls: 2
- Charged: $0.003
- Rows: 40
- Data: live from the platforms

## Related

A ready-made Skill of [Word of mouth and comment insight](https://dataxapi.com/solutions/word-of-mouth/?ref=gh-answers)

Other Skills of this job: [Keyword search and mentions](mentions.md)

The 13 endpoints it uses: [Bilibili video comments](../apis/bilibili/videos/comments/list.md) ($0.002), [Douyin video comments](../apis/douyin/videos/comments/list.md) ($0.002), [Facebook post comments](../apis/facebook/posts/comments/list.md) ($0.002), [Instagram post comments](../apis/instagram/posts/comments/list.md) ($0.002), [Kuaishou video comments](../apis/kuaishou/videos/comments/list.md) ($0.002), [Reddit post comments](../apis/reddit/posts/comments/list.md) ($0.002), [TikTok video comments](../apis/tiktok/videos/comments/list.md) ($0.002), [WeChat Channels video comments](../apis/wechat_channels/videos/comments/list.md) ($0.02), [Weibo post comments](../apis/weibo/posts/comments/list.md) ($0.002), [X post replies](../apis/x/posts/replies/list.md) ($0.002), [Xiaohongshu note comments](../apis/xiaohongshu/notes/comments/list.md) ($0.02), [YouTube video comments](../apis/youtube/videos/comments/list.md) ($0.002), [Zhihu answer comments](../apis/zhihu/answers/comments/list.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Facebook API](../apis/facebook.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [Reddit API](../apis/reddit.md), [TikTok API](../apis/tiktok.md), [WeChat Channels API](../apis/wechat_channels.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/comments/?ref=gh-answers)
