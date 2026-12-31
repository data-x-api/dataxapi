# 视频转文字：这条视频说了什么？

视频转文字能在 13 个平台上跑：示例这一轮调 1 次，最多花 $0.002。

逐个链接取视频的逐字稿，排成一张表：链接、语言、全文。每条视频是一次计费的调用；没有逐字稿的视频不扣费，表里没有它。摘要由你自己的 AI 来写。

**一条 B 站视频转成的文字**

| 时间 | 原话 |
| --- | --- |
| 00:00 | 联合国重磅警告，AI或对人类构成生存威胁！ |
| 00:03 | 人工智能深度洞察真实场景。 |
| 00:05 | AGI 模型到底进步了多少？ |

真实返回，2026-11-21 录制，节选；账号、店铺和广告主的名字已隐去。 [B站视频转文字（文案提取、逐字稿）](../apis/bilibili/videos/transcript/get.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill video-transcripts：https://dataxapi.com/skills/video-transcripts.zip

[下载技能包](https://dataxapi.com/skills/video-transcripts.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.002 (最多这么多。失败的调用不收费)
- 调用次数：1 (用示例输入时)
- 硬上限：10 次调用, 任何一轮都不会开得比 $0.05 高

## 可以这样问

- 这条 TikTok 视频说了什么？把完整逐字稿给我。
- 把这五个 YouTube 链接转成文字，每条用两行总结。
- 取这几条视频的逐字稿，把提到的产品都列出来。

## 把一批视频变成笔记

[bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)

下载并解压这个开源工具，在目录里新建 .env，写入 DATAXAPI_API_KEY=你的密钥。再建一个 links.txt，每行贴一条完整链接，B站的 BV 视频链接和抖音链接可以混放。先看报价，确认后再跑第二行。

```bash
python3 transcripts.py --plan --file links.txt --out notes
python3 transcripts.py --file links.txt --out notes
```

打开 notes/all.md 就能读合并好的 Markdown 笔记。每条视频也有单独的 .md，段首的时间码方便回看。总表 index.csv 里能查到文件名和稿子来源。B站和抖音识别语音，YouTube 取平台字幕。识别到没人说话时，表里标“没有”，原因栏写“没人说话（只有音乐或环境声）”。

两条真实视频的输出。只需要同一平台的全文表格，可以用下方的 dataxapi run。

| 平台 | 时长 | 字数 | 首段时间码 | 稿子来源 |
| --- | --- | --- | --- | --- |
| B站 | 2:23 | 620 | [0:01] | 识别语音 |
| 抖音 | 0:18 | 36 | [0:00] | 识别语音 |

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run transcripts platform=tiktok links=https://www.tiktok.com/@nasa/video/7665840565958872333 --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) `GET /v1/tiktok/videos/transcript/get` | 1 × $0.002 | $0.002 |

1 次调用 · 最多 $0.002. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run transcripts platform=tiktok links=https://www.tiktok.com/@nasa/video/7665840565958872333 --yes --max-spend 0.002 --out transcripts.csv
```

3. 把结果排成一张表：3 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 链接 | 语言 | 逐字稿 |
| --- | --- | --- |
| https://www.douyin.com/video/… | zh | 我们现在在两千四百米，这里的水九十二度就开了，所以磨豆要再细一点… |
| https://www.bilibili.com/video/… | zh | 三件不到一百块的东西，让我在野外也能喝到好咖啡。第一件… |

全部 3 列：`link` (链接)、`lang` (语言)、`text` (逐字稿)

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platform` | 一个平台 | 这些视频所在的平台 | `tiktok` |
| `links` | 列表，最多 10 项 | 视频的链接，最多 10 条 | `https://www.tiktok.com/@nasa/video/7665840565958872333` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：YouTube
- 调用：1
- 扣费：$0.0015
- 行数：1
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [热点和选题](https://dataxapi.com/zh/solutions/trends/?ref=gh-answers)

这件事的其他 Skills：[热点与选题](trends.md)、[爆款拆解](viral.md)、[博主视频转文字](creator-transcripts.md)

它用到的 13 个接口：[B站视频转文字（文案提取、逐字稿）](../apis/bilibili/videos/transcript/get.md) ($0.004 / 次，识别另按分钟)、[抖音视频转文字（文案提取、逐字稿）](../apis/douyin/videos/transcript/get.md) ($0.002 / 次，识别另按分钟)、[Instagram 视频字幕](../apis/instagram/posts/transcript/get.md) ($0.002)、[快手视频转文字（文案提取、逐字稿）](../apis/kuaishou/videos/transcript/get.md) ($0.002 / 次，识别另按分钟)、[LinkedIn 视频字幕](../apis/linkedin/posts/transcript/get.md) ($0.002)、[Meta 广告视频字幕](../apis/meta/ads/transcript/get.md) ($0.002)、[Reddit 视频字幕](../apis/reddit/posts/transcript/get.md) ($0.002)、[TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) ($0.002)、[视频号视频转文字（逐字稿）](../apis/wechat_channels/videos/transcript/get.md) ($0.02 / 次，识别另按分钟)、[微博视频转文字（文案提取、逐字稿）](../apis/weibo/posts/transcript/get.md) ($0.002 / 次，识别另按分钟)、[X 视频字幕](../apis/x/posts/transcript/get.md) ($0.002)、[小红书视频转文字（文案提取、逐字稿）](../apis/xiaohongshu/videos/transcript/get.md) ($0.02 / 次，识别另按分钟)、[YouTube 视频字幕](../apis/youtube/videos/transcript/get.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[Instagram API](../apis/instagram.md)、[快手 API](../apis/kuaishou.md)、[LinkedIn API](../apis/linkedin.md)、[Meta 广告库 API](../apis/meta.md)、[Reddit API](../apis/reddit.md)、[TikTok API](../apis/tiktok.md)、[微信视频号 API](../apis/wechat_channels.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)

---

按目录修订号 d47997e3f68b38b0、价目版本 197生成。 [网页版](https://dataxapi.com/zh/skills/transcripts/?ref=gh-answers)
