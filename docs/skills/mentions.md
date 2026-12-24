# Keyword search and mentions: What is being said about this brand or keyword on each platform?

Keyword search and mentions runs on 15 platforms: the example run makes 3 calls and costs at most $0.024.

Searches one page of posts on each platform you pick and lays them out as one table with a platform column: title, text, author, time and engagement figures. Every platform is one call charged on its own.

**A keyword search on X**

| Post | Views | Likes |
| --- | --- | --- |
| Our Earth Atmosphere 🌐🌏 50 websi… | 8,357 | 238 |
| There is a… | 1,041 | 74 |
| Today’s weather forecast … Extre… | 1,645,722 | 24,819 |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [X post search](../apis/x/posts/search.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill brand-mentions from https://dataxapi.com/skills/brand-mentions.zip.

[Download the package](https://dataxapi.com/skills/brand-mentions.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.024 (at most. A failed call is never charged)
- Calls: 3 (with the example inputs)
- Hard ceiling: 5 calls, no run is opened above $0.1

## Ask it like this

- What is being said about our brand on Douyin, Weibo and Bilibili right now?
- Search “camping stove” on Reddit, YouTube and X and show me the posts with the most engagement.
- Where is this product name being mentioned, and in what tone?

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run mentions platforms=douyin,weibo,bilibili 'query=露营' --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [Douyin video search](../apis/douyin/videos/search.md) `GET /v1/douyin/videos/search` | 1 × $0.02 | $0.02 |
| [Weibo realtime search](../apis/weibo/posts/search.md) `GET /v1/weibo/posts/search` | 1 × $0.002 | $0.002 |
| [Bilibili video search](../apis/bilibili/videos/search.md) `GET /v1/bilibili/videos/search` | 1 × $0.002 | $0.002 |

3 calls · at most $0.024. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run mentions platforms=douyin,weibo,bilibili 'query=露营' --yes --max-spend 0.024 --out mentions.csv
```

3. Line everything up in one table: 13 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Platform | Text | Author | Published at | Likes | Comments |
| --- | --- | --- | --- | --- | --- |
| tiktok | Weekend camping list, all in one trunk | ben.packs | 2026-10-10T11:20:05Z | 48211 | 1630 |
| x | Back from the trip. What I would not pack again: | trailnotes | 2026-10-09T02:41:18Z | 3920 | 412 |
| youtube | Starter camping kits under $50, tested | Field Lab | 2026-10-06T10:00:00Z | 15872 | 2204 |

All 13 columns: `platform` (Platform), `post_id` (Post ID), `url` (Link), `type` (Format), `title` (Title), `text` (Text), `author` (Author), `published_at` (Published at), `likes` (Likes), `comments` (Comments), `shares` (Shares), `favorites` (Favorites), `views` (Views)

## What a real run returned

Run on 2026-10-13: the query 特斯拉 (Tesla) on Douyin, Bilibili and YouTube, one call each.

- This time Douyin returned 7 posts, Bilibili 18 and YouTube 20: 45 rows.
- All 45 rows have a link, an author and the post's ID; 41 have a title.
- Bilibili's and YouTube's 38 rows carry views; Douyin's and Bilibili's 25 carry likes, comments, saves and the time posted; shares come with Douyin's 7.
- So ranking by views across platforms leaves out Douyin's 7 rows: rank those by likes instead.

## Want it on a schedule? Call the endpoint from cron

No need to ask an AI each time: hand this endpoint to a scheduler, every day at 9:00, and keep each answer in a dated file.

[YouTube video search](../apis/youtube/videos/search.md) `GET /v1/youtube/videos/search` · $0.001

Keep the first page of YouTube's search each day and compare it with the day before by video ID: the new IDs are videos that are new on the first page that day.

```bash
# after crontab -e, put your key on the first line (on your own machine only)
DATAXAPI_API_KEY=<your key>
# every day at 9:00, one file per run
0 9 * * * curl -sG "https://api.dataxapi.com/v1/youtube/videos/search" --data-urlencode "query=Tesla" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/youtube-mentions-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

$0.001 a call at the current price; a failed call is not charged. Every day at 9:00 is at most 30 calls in 30 days: about $0.03 at the current price.

The endpoint's page has every parameter, a real answer (names and text swapped for examples) and how its pages work.

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platforms` | platforms, up to 5 | The platforms to search, at most 5 | `douyin, weibo, bilibili` |
| `query` | text | A brand name or a keyword | `露营` |

## Last real run

- Date: 2026-10-13
- Platforms: Douyin, Bilibili, YouTube
- Calls: 3
- Charged: $0.018
- Rows: 45
- Data: live from the platforms

## Related

A ready-made Skill of [Word of mouth and comment insight](https://dataxapi.com/solutions/word-of-mouth/?ref=gh-answers)

Other Skills of this job: [Comments and word of mouth](comments.md)

The 15 endpoints it uses: [Bilibili video search](../apis/bilibili/videos/search.md) ($0.002), [Douyin video search](../apis/douyin/videos/search.md) ($0.02), [Kuaishou video search](../apis/kuaishou/videos/search.md) ($0.02), [LinkedIn post search](../apis/linkedin/posts/search.md) ($0.002), [Pinterest pin search](../apis/pinterest/pins/search.md) ($0.002), [Reddit post search](../apis/reddit/posts/search.md) ($0.002), [Threads post search](../apis/threads/posts/search.md) ($0.002), [TikTok video search](../apis/tiktok/videos/search.md) ($0.002), [WeChat Search articles and videos](../apis/wechat/posts/search.md) ($0.02), [WeChat Channels video search](../apis/wechat_channels/videos/search.md) ($0.02), [Weibo realtime search](../apis/weibo/posts/search.md) ($0.002), [X post search](../apis/x/posts/search.md) ($0.002), [Xiaohongshu note search](../apis/xiaohongshu/notes/search.md) ($0.02), [YouTube video search](../apis/youtube/videos/search.md) ($0.001), [Zhihu content search](../apis/zhihu/posts/search.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Kuaishou API](../apis/kuaishou.md), [LinkedIn API](../apis/linkedin.md), [Pinterest API](../apis/pinterest.md), [Reddit API](../apis/reddit.md), [Threads API](../apis/threads.md), [TikTok API](../apis/tiktok.md), [WeChat Search API](../apis/wechat.md), [WeChat Channels API](../apis/wechat_channels.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/mentions/?ref=gh-answers)
