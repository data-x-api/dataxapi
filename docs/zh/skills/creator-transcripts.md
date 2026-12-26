# 博主视频转文字：这个博主最近的视频都说了什么？

博主视频转文字能在 12 个平台上跑：示例这一轮调 13 次，最多花 $0.216。

把一个博主的视频都转成文字：取账号最近发布的作品（最多 3 页），再逐条取逐字稿，排成一张表：链接、标题、发布时间、时长、点赞数、逐字稿。每页作品、每条转写分别计费，没有文字的作品不扣费，也不列入表中。本轮示例按每条最多 5 分钟估算。需要语音识别时，每条按实际时长向上取整到分钟，超过 5 分钟的部分也计费。

**一位咖啡师的 10 条抖音视频转成文字**

| 视频 | 时间 | 原话 |
| --- | --- | --- |
| 咖啡豆用量 | 00:15 | 放入18克的咖啡豆。 |
| 圣诞树拉花 | 01:00 | 我要给你拉个最好看的圣诞树。 |
| 顺德咖啡节 | 00:03 | 没错，我就摊牌了，下一站就是顺德大良。 |

真实返回，2026-12-21 录制，节选；账号、店铺和广告主的名字已隐去。 [抖音视频转文字（文案提取、逐字稿）](../apis/douyin/videos/transcript/get.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill creator-video-transcripts：https://dataxapi.com/skills/creator-video-transcripts.zip

[下载技能包](https://dataxapi.com/skills/creator-video-transcripts.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.216 (最多这么多。失败的调用不收费)
- 调用次数：13 (用示例输入时)
- 硬上限：33 次调用, 任何一轮都不会开得比 $1.23 高

## 可以这样问

- 把这个抖音博主最近十条视频转成文字。
- 这个小红书账号这个月的视频都讲了什么？
- 把对标账号最近的视频文案都拉下来，列出它反复用的开头。

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run creator-transcripts platform=douyin account=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8 count=10 --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [抖音用户视频](../apis/douyin/users/videos/list.md) `GET /v1/douyin/users/videos/list` | 3 × $0.002 | $0.006 |
| [抖音视频转文字（文案提取、逐字稿）](../apis/douyin/videos/transcript/get.md) `GET /v1/douyin/videos/transcript/get` | 10 × $0.021 | $0.21 |

13 次调用 · 最多 $0.216. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

超过 5 分钟、最长 2 小时的视频，请保存转文字接口返回的凭证（job），稍后凭它取回逐字稿。提交时不收费，首次取到文字时另计费。例如，一条 15 分钟的抖音视频需要语音识别，转写费为 $0.002 + 15 × $0.0038 = $0.059。

```bash
dataxapi run creator-transcripts platform=douyin account=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8 count=10 --yes --max-spend 0.216 --out creator-transcripts.csv
```

3. 把结果排成一张表：6 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 链接 | 标题 | 发布时间 | 时长（秒） | 点赞数 | 逐字稿 |
| --- | --- | --- | --- | --- | --- |
| https://www.douyin.com/video/… | 三个动作练出镜头感 | 2026-11-18T12:00:00Z | 96 | 1820 | 很多人一对着镜头就紧张，其实只要先做好这三个动作… |
| https://www.douyin.com/video/… | 口播别背稿 | 2026-11-15T12:00:00Z | 74 | 960 | 我做口播五年，最大的体会就是别背稿，你要做的是… |

全部 6 列：`url` (链接)、`title` (标题)、`published_at` (发布时间)、`duration` (时长（秒）)、`likes` (点赞数)、`transcript` (逐字稿)

## 10 条抖音视频的逐字稿

2026-12-21，从咖啡师 Eason 的一页作品中选出 10 条视频，共约 11 分 16 秒。按账单判断，10 条都用了语音识别。下表保留识别原文，费用按整条视频列出。

| 原视频 | 片中时间 | 逐字稿节选 | 单条实付 |
| --- | --- | --- | --- |
| [咖啡豆用量](https://www.douyin.com/video/7708740314084756772) | 00:15.870–00:17.830 | 放入18克的咖啡豆。 | $0.0096 |
| [圣诞树拉花](https://www.douyin.com/video/7717681927779552538) | 01:00.910–01:02.750 | 我要给你拉个最好看的圣诞树。 | $0.0134 |
| [顺德咖啡节](https://www.douyin.com/video/7718045505829293338) | 00:03.200–00:05.840 | 没错，我就摊牌了，下一站就是顺德大良。 | $0.0058 |
| [回珠海](https://www.douyin.com/video/7716227182259117988) | 00:05.480–00:09.080 | 没错，下一站我们哪也不去，我要回家了，我要回珠海了。 | $0.0058 |

### 这 10 条含查找共付 $0.0848

每条识别时长按分钟向上取整，共 16 分钟。10 条转写实付 10 × $0.002 + 16 × $0.0038 = $0.0808。

另付 $0.004 查找账号和取一页作品。页首的 $0.216 是另一组示例输入的费用上限。

[下载全部 10 条带时间码的节选（CSV）](https://dataxapi.com/samples/douyin-transcripts.csv)

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platform` | 一个平台 | 博主所在的平台 | `douyin` |
| `account` | 文本 | 博主的账号名或账号编号，看这个平台的“账号作品列表”接口收哪一种 | `MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8` |
| `count` | 整数 | 转最近的几条，每条是一次计费的调用。1 到 30。默认：10 | `10` |

## 最近一次实跑

- 日期：2026-11-21
- 平台：抖音
- 调用：6
- 扣费：$0.0424
- 行数：3
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [热点和选题](https://dataxapi.com/zh/solutions/trends/?ref=gh-answers)

这件事的其他 Skills：[热点与选题](trends.md)、[爆款拆解](viral.md)、[视频转文字](transcripts.md)

它用到的 24 个接口：[B站用户投稿](../apis/bilibili/users/videos/list.md) ($0.002)、[B站视频转文字（文案提取、逐字稿）](../apis/bilibili/videos/transcript/get.md) ($0.004 / 次，识别另按分钟)、[抖音用户视频](../apis/douyin/users/videos/list.md) ($0.002)、[抖音视频转文字（文案提取、逐字稿）](../apis/douyin/videos/transcript/get.md) ($0.002 / 次，识别另按分钟)、[Instagram 视频字幕](../apis/instagram/posts/transcript/get.md) ($0.002)、[Instagram 用户帖子](../apis/instagram/users/posts/list.md) ($0.002)、[快手用户作品](../apis/kuaishou/users/videos/list.md) ($0.02)、[快手视频转文字（文案提取、逐字稿）](../apis/kuaishou/videos/transcript/get.md) ($0.002 / 次，识别另按分钟)、[LinkedIn 公司帖子](../apis/linkedin/companies/posts/list.md) ($0.002)、[LinkedIn 视频字幕](../apis/linkedin/posts/transcript/get.md) ($0.002)、[Reddit 视频字幕](../apis/reddit/posts/transcript/get.md) ($0.002)、[Reddit 用户帖子](../apis/reddit/users/posts/list.md) ($0.002)、[TikTok 用户作品](../apis/tiktok/users/videos/list.md) ($0.002)、[TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) ($0.002)、[微信视频号用户作品](../apis/wechat_channels/users/videos/list.md) ($0.02)、[视频号视频转文字（逐字稿）](../apis/wechat_channels/videos/transcript/get.md) ($0.02 / 次，识别另按分钟)、[微博视频转文字（文案提取、逐字稿）](../apis/weibo/posts/transcript/get.md) ($0.002 / 次，识别另按分钟)、[微博用户微博](../apis/weibo/users/posts/list.md) ($0.002)、[X 视频字幕](../apis/x/posts/transcript/get.md) ($0.002)、[X 用户帖子列表](../apis/x/users/posts/list.md) ($0.002)、[小红书用户笔记](../apis/xiaohongshu/users/notes/list.md) ($0.02)、[小红书视频转文字（文案提取、逐字稿）](../apis/xiaohongshu/videos/transcript/get.md) ($0.02 / 次，识别另按分钟)、[YouTube 频道视频](../apis/youtube/channels/videos/list.md) ($0.002)、[YouTube 视频字幕](../apis/youtube/videos/transcript/get.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[Instagram API](../apis/instagram.md)、[快手 API](../apis/kuaishou.md)、[LinkedIn API](../apis/linkedin.md)、[Reddit API](../apis/reddit.md)、[TikTok API](../apis/tiktok.md)、[微信视频号 API](../apis/wechat_channels.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)

---

按目录修订号 bcc5f20474afd972、价目版本 169生成。 [网页版](https://dataxapi.com/zh/skills/creator-transcripts/?ref=gh-answers)
