# Videos to text: What does this video say?

Videos to text runs on 13 platforms: the example run makes 1 call and costs at most $0.002.

Gets the transcript of each video by its link, as one table: link, language, full text. Every video is one call charged on its own; a video without a transcript is not charged and is left out. A summary is for your own agent to write.

**One TikTok video as text**

| Time | Said |
| --- | --- |
| 00:01 | Dude, no way! |
| 00:03 | Dude, come on! |
| 00:04 | This is the most ridiculous thing I've ever seen in my entire life. |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [TikTok video transcript](../apis/tiktok/videos/transcript/get.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill video-transcripts from https://dataxapi.com/skills/video-transcripts.zip.

[Download the package](https://dataxapi.com/skills/video-transcripts.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.002 (at most. A failed call is never charged)
- Calls: 1 (with the example inputs)
- Hard ceiling: 10 calls, no run is opened above $0.05

## Ask it like this

- What does this TikTok video say? Give me the full transcript.
- Turn these five YouTube links into text and summarise each one in two lines.
- Get the transcripts of these videos and list every product they mention.

## Turn a batch of videos into notes

[bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)

Unzip the tool and set DATAXAPI_API_KEY in a .env file in that folder. Create links.txt there, one URL per line. Mix Bilibili links (bilibili.com/video/BV…) with Douyin links (douyin.com/video/…). Check the estimate before running the second command.

```bash
python3 transcripts.py --en --plan --file links.txt --out notes
python3 transcripts.py --en --file links.txt --out notes
```

Open notes/all.md for the combined Markdown notebook. Each video also gets a .md file with timestamps at the start of paragraphs. Look up filenames and sources in index.csv. Bilibili and Douyin use speech recognition. YouTube uses platform captions. When no speech is detected the table shows “no” and explains “nobody speaks (music or background sound only)”.

Results for two real videos. For a CSV of full transcripts from one platform, use dataxapi run below.

| Platform | Length | Word count | First timestamp | Source |
| --- | --- | --- | --- | --- |
| Bilibili | 2:23 | 620 | [0:01] | Speech recognition |
| Douyin | 0:18 | 36 | [0:00] | Speech recognition |

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run transcripts platform=tiktok links=https://www.tiktok.com/@nasa/video/7665840565958872333 --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) `GET /v1/tiktok/videos/transcript/get` | 1 × $0.002 | $0.002 |

1 call · at most $0.002. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run transcripts platform=tiktok links=https://www.tiktok.com/@nasa/video/7665840565958872333 --yes --max-spend 0.002 --out transcripts.csv
```

3. Line everything up in one table: 3 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Link | Language | Transcript |
| --- | --- | --- |
| https://www.tiktok.com/@trailbrew/video/… | en | Okay, so we are at twenty-four hundred metres, and water boils at ninety-two degrees up here… |
| https://www.tiktok.com/@summitcup/video/… | en | Three things under fifteen dollars that changed my camp coffee. Number one… |

All 3 columns: `link` (Link), `lang` (Language), `text` (Transcript)

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The platform the videos are on | `tiktok` |
| `links` | list, up to 10 | Links to the videos, at most 10 | `https://www.tiktok.com/@nasa/video/7665840565958872333` |

## Last real run

- Date: 2026-10-13
- Platforms: YouTube
- Calls: 1
- Charged: $0.0015
- Rows: 1
- Data: live from the platforms

## Related

A ready-made Skill of [Trends and topics](https://dataxapi.com/solutions/trends/?ref=gh-answers)

Other Skills of this job: [Trends and topics](trends.md), [Breaking down a hit](viral.md), [A creator's videos to text](creator-transcripts.md)

The 13 endpoints it uses: [Bilibili video transcript (video to text)](../apis/bilibili/videos/transcript/get.md) ($0.004 / call, plus each minute recognised), [Douyin video transcript (video to text)](../apis/douyin/videos/transcript/get.md) ($0.002 / call, plus each minute recognised), [Instagram video transcript](../apis/instagram/posts/transcript/get.md) ($0.002), [Kuaishou video transcript (video to text)](../apis/kuaishou/videos/transcript/get.md) ($0.002 / call, plus each minute recognised), [LinkedIn video transcript](../apis/linkedin/posts/transcript/get.md) ($0.002), [Meta ad video transcript](../apis/meta/ads/transcript/get.md) ($0.002), [Reddit video transcript](../apis/reddit/posts/transcript/get.md) ($0.002), [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) ($0.002), [WeChat Channels video transcript](../apis/wechat_channels/videos/transcript/get.md) ($0.02 / call, plus each minute recognised), [Weibo video transcript (video to text)](../apis/weibo/posts/transcript/get.md) ($0.002 / call, plus each minute recognised), [X video transcript](../apis/x/posts/transcript/get.md) ($0.002), [Xiaohongshu video transcript (video to text)](../apis/xiaohongshu/videos/transcript/get.md) ($0.02 / call, plus each minute recognised), [YouTube video transcript](../apis/youtube/videos/transcript/get.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [LinkedIn API](../apis/linkedin.md), [Meta Ad Library API](../apis/meta.md), [Reddit API](../apis/reddit.md), [TikTok API](../apis/tiktok.md), [WeChat Channels API](../apis/wechat_channels.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md)

---

Generated from catalog revision 25282316053e765a, price book 196. [Page](https://dataxapi.com/skills/transcripts/?ref=gh-answers)
