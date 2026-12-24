# A creator's videos to text: What has this creator said in their latest videos?

A creator's videos to text runs on 12 platforms: the example run makes 13 calls and costs at most $0.216.

Turns a creator's videos into text: gets the account's latest posts (up to 3 pages), then the transcript of each, as one table: link, title, time posted, length, likes, transcript. Each page and each transcript is billed separately. A post with no words is skipped at no charge. The example budgets up to 5 minutes per video. Speech recognition is billed for the full duration of each video, rounded up to whole minutes.

**Ten Douyin videos of one barista as text**

| Video | Time | Said |
| --- | --- | --- |
| Coffee dose | 00:15 | 放入18克的咖啡豆。 |
| Latte art | 01:00 | 我要给你拉个最好看的圣诞树。 |
| Coffee festival | 00:03 | 没错，我就摊牌了，下一站就是顺德大良。 |

A real response recorded on 2026-12-21, shortened; names of accounts, shops and advertisers are left out. [Douyin video transcript (video to text)](../apis/douyin/videos/transcript/get.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill creator-video-transcripts from https://dataxapi.com/skills/creator-video-transcripts.zip.

[Download the package](https://dataxapi.com/skills/creator-video-transcripts.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.216 (at most. A failed call is never charged)
- Calls: 13 (with the example inputs)
- Hard ceiling: 33 calls, no run is opened above $1.23

## Ask it like this

- Turn this Douyin creator's last ten videos into text.
- What has this Xiaohongshu account been saying in its videos this month?
- Pull the scripts of a benchmark account's recent videos and list the openings it repeats.

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run creator-transcripts platform=douyin account=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8 count=10 --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [Douyin user videos](../apis/douyin/users/videos/list.md) `GET /v1/douyin/users/videos/list` | 3 × $0.002 | $0.006 |
| [Douyin video transcript (video to text)](../apis/douyin/videos/transcript/get.md) `GET /v1/douyin/videos/transcript/get` | 10 × $0.021 | $0.21 |

13 calls · at most $0.216. A call that fails is not charged. The run stops rather than spend more than its cap.

For videos over 5 minutes and up to 2 hours, save the job ID returned by the transcription API and use it to retrieve the transcript later. Submission is free. You pay separately the first time you retrieve the transcript. For a 15-minute Douyin video that needs speech recognition, transcription costs $0.002 + 15 × $0.0038 = $0.059.

```bash
dataxapi run creator-transcripts platform=douyin account=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8 count=10 --yes --max-spend 0.216 --out creator-transcripts.csv
```

3. Line everything up in one table: 6 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Link | Title | Published at | Length (seconds) | Likes | Transcript |
| --- | --- | --- | --- | --- | --- |
| https://www.tiktok.com/@…/video/… | Three moves that settle you on camera | 2026-11-18T12:00:00Z | 96 | 1820 | Most people tense up the moment the camera is on. Do these three things first… |
| https://www.tiktok.com/@…/video/… | Stop memorising your script | 2026-11-15T12:00:00Z | 74 | 960 | Five years of talking to a camera taught me one thing: do not learn it by heart… |

All 6 columns: `url` (Link), `title` (Title), `published_at` (Published at), `duration` (Length (seconds)), `likes` (Likes), `transcript` (Transcript)

## Transcribing 10 Douyin videos

On December 21, 2026, we selected 10 videos from one page of posts by barista Eason. The videos totaled about 11 min 16 sec. The charges indicate speech recognition for all 10. Each price covers the full video. Excerpts are in the original Chinese.

| Video | Time in video | Transcript excerpt | Paid |
| --- | --- | --- | --- |
| [Coffee dose](https://www.douyin.com/video/7708740314084756772) | 00:15.870–00:17.830 | 放入18克的咖啡豆。 | $0.0096 |
| [Latte art](https://www.douyin.com/video/7717681927779552538) | 01:00.910–01:02.750 | 我要给你拉个最好看的圣诞树。 | $0.0134 |
| [Coffee festival](https://www.douyin.com/video/7718045505829293338) | 00:03.200–00:05.840 | 没错，我就摊牌了，下一站就是顺德大良。 | $0.0058 |
| [Back to Zhuhai](https://www.douyin.com/video/7716227182259117988) | 00:05.480–00:09.080 | 没错，下一站我们哪也不去，我要回家了，我要回珠海了。 | $0.0058 |

### Paid for these 10 videos including lookup: $0.0848

The 10 transcripts cost $0.0808. Rounding each recording up to the next whole minute gave 16 billable minutes in total (10 × $0.002 + 16 × $0.0038).

Finding the account and reading one page cost another $0.004. The $0.216 cap above applies to a separate example.

[Download all 10 timed excerpts (CSV)](https://dataxapi.com/samples/douyin-transcripts.csv)

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The platform the creator is on | `douyin` |
| `account` | text | The creator's handle or account ID, whichever the platform's account posts capability takes | `MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8` |
| `count` | integer | How many of the latest posts to transcribe; each is a call charged on its own. 1 to 30. Default: 10 | `10` |

## Last real run

- Date: 2026-11-21
- Platforms: Douyin
- Calls: 6
- Charged: $0.0424
- Rows: 3
- Data: live from the platforms

## Related

A ready-made Skill of [Trends and topics](https://dataxapi.com/solutions/trends/?ref=gh-answers)

Other Skills of this job: [Trends and topics](trends.md), [Breaking down a hit](viral.md), [Videos to text](transcripts.md)

The 24 endpoints it uses: [Bilibili user videos](../apis/bilibili/users/videos/list.md) ($0.002), [Bilibili video transcript (video to text)](../apis/bilibili/videos/transcript/get.md) ($0.004 / call, plus each minute recognised), [Douyin user videos](../apis/douyin/users/videos/list.md) ($0.002), [Douyin video transcript (video to text)](../apis/douyin/videos/transcript/get.md) ($0.002 / call, plus each minute recognised), [Instagram video transcript](../apis/instagram/posts/transcript/get.md) ($0.002), [Instagram user posts](../apis/instagram/users/posts/list.md) ($0.002), [Kuaishou user videos](../apis/kuaishou/users/videos/list.md) ($0.02), [Kuaishou video transcript (video to text)](../apis/kuaishou/videos/transcript/get.md) ($0.002 / call, plus each minute recognised), [LinkedIn company posts](../apis/linkedin/companies/posts/list.md) ($0.002), [LinkedIn video transcript](../apis/linkedin/posts/transcript/get.md) ($0.002), [Reddit video transcript](../apis/reddit/posts/transcript/get.md) ($0.002), [Reddit user posts](../apis/reddit/users/posts/list.md) ($0.002), [TikTok user videos](../apis/tiktok/users/videos/list.md) ($0.002), [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) ($0.002), [WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md) ($0.02), [WeChat Channels video transcript](../apis/wechat_channels/videos/transcript/get.md) ($0.02 / call, plus each minute recognised), [Weibo video transcript (video to text)](../apis/weibo/posts/transcript/get.md) ($0.002 / call, plus each minute recognised), [Weibo user posts](../apis/weibo/users/posts/list.md) ($0.002), [X video transcript](../apis/x/posts/transcript/get.md) ($0.002), [X user posts](../apis/x/users/posts/list.md) ($0.002), [Xiaohongshu user notes](../apis/xiaohongshu/users/notes/list.md) ($0.02), [Xiaohongshu video transcript (video to text)](../apis/xiaohongshu/videos/transcript/get.md) ($0.02 / call, plus each minute recognised), [YouTube channel videos](../apis/youtube/channels/videos/list.md) ($0.002), [YouTube video transcript](../apis/youtube/videos/transcript/get.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [LinkedIn API](../apis/linkedin.md), [Reddit API](../apis/reddit.md), [TikTok API](../apis/tiktok.md), [WeChat Channels API](../apis/wechat_channels.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/creator-transcripts/?ref=gh-answers)
