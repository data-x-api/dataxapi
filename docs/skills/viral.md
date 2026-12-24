# Breaking down a hit: Why did this post take off?

Breaking down a hit runs on 18 platforms: the example run makes 2 calls and costs at most $0.004.

Gets one post's title, text and engagement figures and, where the platform has transcripts, its transcript, as one row. The comments under it are what the comments task gets; why it took off is for your own agent to say.

**One TikTok video that took off**

| Video | Views | Likes |
| --- | --- | --- |
| A LOT of Artemis II data just dr… | 449,259 | 67,877 |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [TikTok video detail](../apis/tiktok/videos/get.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill viral-post-breakdown from https://dataxapi.com/skills/viral-post-breakdown.zip.

[Download the package](https://dataxapi.com/skills/viral-post-breakdown.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.004 (at most. A failed call is never charged)
- Calls: 2 (with the example inputs)
- Hard ceiling: 2 calls, no run is opened above $0.04

## Ask it like this

- Why did this TikTok video take off? Get its numbers and its transcript.
- Break down this post: the hook, the structure, and the engagement it got.
- Here is a link to a hit in our category. What can we learn from its first three seconds?

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run viral platform=tiktok id=7665840565958872333 --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [TikTok video detail](../apis/tiktok/videos/get.md) `GET /v1/tiktok/videos/get` | 1 × $0.002 | $0.002 |
| [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) `GET /v1/tiktok/videos/transcript/get` | 1 × $0.002 | $0.002 |

2 calls · at most $0.004. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run viral platform=tiktok id=7665840565958872333 --yes --max-spend 0.004 --out viral.csv
```

3. Line everything up in one table: 13 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Text | Author | Published at | Likes | Views | Transcript |
| --- | --- | --- | --- | --- | --- |
| POV: pour-over at 2,400 m | trailbrew | 2026-10-08T15:02:11Z | 61204 | 482310 | Okay, so we are at twenty-four hundred metres, and water boils at ninety-two degrees up here… |

All 13 columns: `post_id` (Post ID), `url` (Link), `type` (Format), `title` (Title), `text` (Text), `author` (Author), `published_at` (Published at), `likes` (Likes), `comments` (Comments), `shares` (Shares), `favorites` (Favorites), `views` (Views), `transcript` (Transcript)

## What a real run returned

Run on 2026-10-13: one TikTok video, its detail and its transcript.

- Two calls, one for the detail and one for the transcript, made one row of 13 columns.
- 12 of the 13 were filled: views, likes, comments, shares, saves and the whole transcript. A TikTok video has no separate title; its caption is in the text column.
- The transcript column is the whole text, ready for an AI to sum up what the video says and how it opens.

## Want it on a schedule? Call the endpoint from cron

No need to ask an AI each time: hand this endpoint to a scheduler, every 6 hours, and keep each answer in a dated file.

[TikTok video detail](../apis/tiktok/videos/get.md) `GET /v1/tiktok/videos/get` · $0.002

A hit is a curve: record the video's views, likes and comments every 6 hours, and the points show roughly when it took off.

```bash
# after crontab -e, put your key on the first line (on your own machine only)
DATAXAPI_API_KEY=<your key>
# every 6 hours, one file per run
0 */6 * * * curl -sG "https://api.dataxapi.com/v1/tiktok/videos/get" --data-urlencode "id=7665840565958872333" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/tiktok-video-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

$0.002 a call at the current price; a failed call is not charged. Every 6 hours is at most 120 calls in 30 days: about $0.24 at the current price.

The endpoint's page has every parameter, a real answer (names and text swapped for examples) and how its pages work.

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The platform the post is on | `tiktok` |
| `id` | text | The post's ID; its link on the platforms that take only a link (Facebook, WeChat Official Accounts) | `7665840565958872333` |

## Last real run

- Date: 2026-10-13
- Platforms: TikTok
- Calls: 2
- Charged: $0.003
- Rows: 1
- Data: live from the platforms

## Related

A ready-made Skill of [Trends and topics](https://dataxapi.com/solutions/trends/?ref=gh-answers)

Other Skills of this job: [Trends and topics](trends.md), [Videos to text](transcripts.md), [A creator's videos to text](creator-transcripts.md)

The 30 endpoints it uses: [Bilibili video detail](../apis/bilibili/videos/get.md) ($0.002), [Bilibili video transcript (video to text)](../apis/bilibili/videos/transcript/get.md) ($0.004 / call, plus each minute recognised), [Douyin video detail](../apis/douyin/videos/get.md) ($0.002), [Douyin video transcript (video to text)](../apis/douyin/videos/transcript/get.md) ($0.002 / call, plus each minute recognised), [Facebook post detail](../apis/facebook/posts/get.md) ($0.002), [Instagram post detail](../apis/instagram/posts/get.md) ($0.002), [Instagram video transcript](../apis/instagram/posts/transcript/get.md) ($0.002), [Kuaishou video detail](../apis/kuaishou/videos/get.md) ($0.002), [Kuaishou video transcript (video to text)](../apis/kuaishou/videos/transcript/get.md) ($0.002 / call, plus each minute recognised), [LinkedIn post detail](../apis/linkedin/posts/get.md) ($0.002), [LinkedIn video transcript](../apis/linkedin/posts/transcript/get.md) ($0.002), [Pinterest pin detail](../apis/pinterest/pins/get.md) ($0.002), [Reddit post detail](../apis/reddit/posts/get.md) ($0.002), [Reddit video transcript](../apis/reddit/posts/transcript/get.md) ($0.002), [Telegram message detail](../apis/telegram/messages/get.md) ($0.002), [Threads post detail](../apis/threads/posts/get.md) ($0.002), [TikTok video detail](../apis/tiktok/videos/get.md) ($0.002), [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) ($0.002), [WeChat Channels video detail](../apis/wechat_channels/videos/get.md) ($0.02), [WeChat Channels video transcript](../apis/wechat_channels/videos/transcript/get.md) ($0.02 / call, plus each minute recognised), [WeChat Official Account article detail](../apis/wechat_mp/articles/get.md) ($0.02), [Weibo post detail](../apis/weibo/posts/get.md) ($0.002), [Weibo video transcript (video to text)](../apis/weibo/posts/transcript/get.md) ($0.002 / call, plus each minute recognised), [X post detail](../apis/x/posts/get.md) ($0.0003), [X video transcript](../apis/x/posts/transcript/get.md) ($0.002), [Xiaohongshu note detail](../apis/xiaohongshu/notes/get.md) ($0.02), [Xiaohongshu video transcript (video to text)](../apis/xiaohongshu/videos/transcript/get.md) ($0.02 / call, plus each minute recognised), [YouTube video detail](../apis/youtube/videos/get.md) ($0.001), [YouTube video transcript](../apis/youtube/videos/transcript/get.md) ($0.002), [Zhihu answer detail](../apis/zhihu/answers/get.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Facebook API](../apis/facebook.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [LinkedIn API](../apis/linkedin.md), [Pinterest API](../apis/pinterest.md), [Reddit API](../apis/reddit.md), [Telegram API](../apis/telegram.md), [Threads API](../apis/threads.md), [TikTok API](../apis/tiktok.md), [WeChat Channels API](../apis/wechat_channels.md), [WeChat Official Accounts API](../apis/wechat_mp.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/viral/?ref=gh-answers)
