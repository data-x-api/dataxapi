# 爆款拆解：这条为什么火？

爆款拆解能在 18 个平台上跑：示例这一轮调 2 次，最多花 $0.004。

取一条内容的标题、正文和互动数据；平台有逐字稿的再取逐字稿，合成一行。它下面的评论用“评论与口碑”取；为什么火由你自己的 AI 来判断。

**一条抖音爆款视频**

| 作品 | 点赞 | 评论 |
| --- | --- | --- |
| 女孩平移灯光扫过模型，那些身影也似“活”了过来……网友：不知不觉… | 171,024 | 111 |

真实返回，2026-10-12 录制，节选；账号、店铺和广告主的名字已隐去。 [抖音视频详情](../apis/douyin/videos/get.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill viral-post-breakdown：https://dataxapi.com/skills/viral-post-breakdown.zip

[下载技能包](https://dataxapi.com/skills/viral-post-breakdown.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.004 (最多这么多。失败的调用不收费)
- 调用次数：2 (用示例输入时)
- 硬上限：2 次调用, 任何一轮都不会开得比 $0.04 高

## 可以这样问

- 这条 TikTok 视频为什么火？把数据和逐字稿都取下来。
- 拆一下这条内容：开头怎么写的、结构是什么、拿到了多少互动。
- 这是我们品类里的一条爆款，开头三秒有什么可以学的？

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run viral platform=tiktok id=7665840565958872333 --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [TikTok 视频详情](../apis/tiktok/videos/get.md) `GET /v1/tiktok/videos/get` | 1 × $0.002 | $0.002 |
| [TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) `GET /v1/tiktok/videos/transcript/get` | 1 × $0.002 | $0.002 |

2 次调用 · 最多 $0.004. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run viral platform=tiktok id=7665840565958872333 --yes --max-spend 0.004 --out viral.csv
```

3. 把结果排成一张表：13 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 正文 | 作者 | 发布时间 | 点赞数 | 播放或阅读数 | 逐字稿 |
| --- | --- | --- | --- | --- | --- |
| 海拔 2400 米的一杯手冲 | 野山咖啡 | 2026-10-08T15:02:11Z | 61204 | 482310 | 我们现在在两千四百米，这里的水九十二度就开了，所以磨豆要再细一点… |

全部 13 列：`post_id` (内容编号)、`url` (链接)、`type` (形态)、`title` (标题)、`text` (正文)、`author` (作者)、`published_at` (发布时间)、`likes` (点赞数)、`comments` (评论数)、`shares` (分享数)、`favorites` (收藏数)、`views` (播放或阅读数)、`transcript` (逐字稿)

## 真实跑一轮拿到了什么

2026-10-13 实跑一次：一条 TikTok 视频，取详情和字幕。

- 两次调用：详情一次、字幕一次，合成 1 行 13 列。
- 13 列里 12 列有值，播放、点赞、评论、分享、收藏和整段字幕都在；TikTok 视频没有单独的标题，文案在正文那一列。
- 字幕那一列是整段文字，可以直接交给 AI 归纳这条讲了什么、怎么开场。

## 想定期拿：用接口定时跑

不用每次都问 AI：把下面这个接口交给定时任务，每 6 小时一次，结果按日期存成文件。

[抖音视频详情](../apis/douyin/videos/get.md) `GET /v1/douyin/videos/get` · $0.002

爆款是涨出来的：每 6 小时记一次这条视频的点赞、评论、分享、收藏，连起来就能看出它大约在哪一段起量。

```bash
# crontab -e 打开后先加一行 Key（只放在你自己的机器上）
DATAXAPI_API_KEY=<你的 Key>
# 每 6 小时一次，按时间存一份
0 */6 * * * curl -sG "https://api.dataxapi.com/v1/douyin/videos/get" --data-urlencode "id=7694940173372575014" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/douyin-video-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

按现在的价格每次 $0.002，失败不扣费。每 6 小时一次，30 天最多 120 次，按现价约 $0.24。

接口页上有完整的参数、一份真实返回（人名、正文换成了示例）和分页说明。

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platform` | 一个平台 | 内容所在的平台 | `tiktok` |
| `id` | 文本 | 内容的编号；只收链接的平台（Facebook、微信公众号）填链接 | `7665840565958872333` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：TikTok
- 调用：2
- 扣费：$0.003
- 行数：1
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [热点和选题](https://dataxapi.com/zh/solutions/trends/?ref=gh-answers)

这件事的其他 Skills：[热点与选题](trends.md)、[视频转文字](transcripts.md)、[博主视频转文字](creator-transcripts.md)

它用到的 30 个接口：[B站视频详情](../apis/bilibili/videos/get.md) ($0.002)、[B站视频转文字（文案提取、逐字稿）](../apis/bilibili/videos/transcript/get.md) ($0.004 / 次，识别另按分钟)、[抖音视频详情](../apis/douyin/videos/get.md) ($0.002)、[抖音视频转文字（文案提取、逐字稿）](../apis/douyin/videos/transcript/get.md) ($0.002 / 次，识别另按分钟)、[Facebook 帖子详情](../apis/facebook/posts/get.md) ($0.002)、[Instagram 帖子详情](../apis/instagram/posts/get.md) ($0.002)、[Instagram 视频字幕](../apis/instagram/posts/transcript/get.md) ($0.002)、[快手作品详情](../apis/kuaishou/videos/get.md) ($0.002)、[快手视频转文字（文案提取、逐字稿）](../apis/kuaishou/videos/transcript/get.md) ($0.002 / 次，识别另按分钟)、[LinkedIn 帖子详情](../apis/linkedin/posts/get.md) ($0.002)、[LinkedIn 视频字幕](../apis/linkedin/posts/transcript/get.md) ($0.002)、[Pinterest 图钉详情](../apis/pinterest/pins/get.md) ($0.002)、[Reddit 帖子详情](../apis/reddit/posts/get.md) ($0.002)、[Reddit 视频字幕](../apis/reddit/posts/transcript/get.md) ($0.002)、[Telegram 单条消息](../apis/telegram/messages/get.md) ($0.002)、[Threads 帖子详情](../apis/threads/posts/get.md) ($0.002)、[TikTok 视频详情](../apis/tiktok/videos/get.md) ($0.002)、[TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) ($0.002)、[微信视频号作品详情](../apis/wechat_channels/videos/get.md) ($0.02)、[视频号视频转文字（逐字稿）](../apis/wechat_channels/videos/transcript/get.md) ($0.02 / 次，识别另按分钟)、[微信公众号文章详情](../apis/wechat_mp/articles/get.md) ($0.02)、[微博详情](../apis/weibo/posts/get.md) ($0.002)、[微博视频转文字（文案提取、逐字稿）](../apis/weibo/posts/transcript/get.md) ($0.002 / 次，识别另按分钟)、[X 帖子详情](../apis/x/posts/get.md) ($0.0003)、[X 视频字幕](../apis/x/posts/transcript/get.md) ($0.002)、[小红书笔记详情](../apis/xiaohongshu/notes/get.md) ($0.02)、[小红书视频转文字（文案提取、逐字稿）](../apis/xiaohongshu/videos/transcript/get.md) ($0.02 / 次，识别另按分钟)、[YouTube 视频详情](../apis/youtube/videos/get.md) ($0.001)、[YouTube 视频字幕](../apis/youtube/videos/transcript/get.md) ($0.002)、[知乎回答详情](../apis/zhihu/answers/get.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[Facebook API](../apis/facebook.md)、[Instagram API](../apis/instagram.md)、[快手 API](../apis/kuaishou.md)、[LinkedIn API](../apis/linkedin.md)、[Pinterest API](../apis/pinterest.md)、[Reddit API](../apis/reddit.md)、[Telegram API](../apis/telegram.md)、[Threads API](../apis/threads.md)、[TikTok API](../apis/tiktok.md)、[微信视频号 API](../apis/wechat_channels.md)、[微信公众号 API](../apis/wechat_mp.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)、[知乎 API](../apis/zhihu.md)

---

按目录修订号 2ab257e9aaf88344、价目版本 161生成。 [网页版](https://dataxapi.com/zh/skills/viral/?ref=gh-answers)
