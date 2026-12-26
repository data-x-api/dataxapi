# 关键词搜索与提及：这个品牌或关键词，各平台上在说什么？

关键词搜索与提及能在 15 个平台上跑：示例这一轮调 3 次，最多花 $0.024。

在选定的几个平台上各搜一页内容，排成一张带平台列的表：标题、正文、作者、发布时间和互动数据。每个平台是一次计费的调用。

**在小红书搜「咖啡」**

| 笔记 | 点赞 | 评论 |
| --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 48 | 21 |
| 茉莉花香… | 234 | 6 |
| 生椰拿铁🥥… | 18 | 1 |

真实返回，2026-10-12 录制，节选；账号、店铺和广告主的名字已隐去。 [小红书笔记搜索](../apis/xiaohongshu/notes/search.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill brand-mentions：https://dataxapi.com/skills/brand-mentions.zip

[下载技能包](https://dataxapi.com/skills/brand-mentions.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.024 (最多这么多。失败的调用不收费)
- 调用次数：3 (用示例输入时)
- 硬上限：5 次调用, 任何一轮都不会开得比 $0.1 高

## 可以这样问

- 现在抖音、微博、B站上都在怎么说我们这个品牌？
- 在 Reddit、YouTube 和 X 上搜“camping stove”，把互动最高的内容给我。
- 这个产品名在哪些地方被提到了，口气怎么样？

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run mentions platforms=douyin,weibo,bilibili 'query=露营' --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [抖音视频搜索](../apis/douyin/videos/search.md) `GET /v1/douyin/videos/search` | 1 × $0.02 | $0.02 |
| [微博实时搜索](../apis/weibo/posts/search.md) `GET /v1/weibo/posts/search` | 1 × $0.002 | $0.002 |
| [B站视频搜索](../apis/bilibili/videos/search.md) `GET /v1/bilibili/videos/search` | 1 × $0.002 | $0.002 |

3 次调用 · 最多 $0.024. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run mentions platforms=douyin,weibo,bilibili 'query=露营' --yes --max-spend 0.024 --out mentions.csv
```

3. 把结果排成一张表：13 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 平台 | 正文 | 作者 | 发布时间 | 点赞数 | 评论数 |
| --- | --- | --- | --- | --- | --- |
| douyin | 周末露营装备清单，一车装完 | 阿北的后备箱 | 2026-10-10T11:20:05Z | 48211 | 1630 |
| weibo | 国庆露营回来，说说踩过的坑 | 户外小熊 | 2026-10-09T02:41:18Z | 3920 | 412 |
| bilibili | 【露营】300 元以内的入门装备横评 | 野外实验室 | 2026-10-06T10:00:00Z | 15872 | 2204 |

全部 13 列：`platform` (平台)、`post_id` (内容编号)、`url` (链接)、`type` (形态)、`title` (标题)、`text` (正文)、`author` (作者)、`published_at` (发布时间)、`likes` (点赞数)、`comments` (评论数)、`shares` (分享数)、`favorites` (收藏数)、`views` (播放或阅读数)

## 真实跑一轮拿到了什么

2026-10-13 实跑一次：搜“特斯拉”，抖音、B站、YouTube 各一次调用。

- 这一次抖音返回 7 条、B站 18 条、YouTube 20 条，排成 45 行。
- 45 行都有链接、作者和内容编号，41 行有标题。
- B站和 YouTube 的 38 行带播放数，抖音和 B站的 25 行带点赞、评论、收藏和发布时间，分享数在抖音的 7 行里。
- 所以跨平台排热度时，按播放数排会漏掉抖音那 7 行：抖音的另按点赞排。

## 想定期拿：用接口定时跑

不用每次都问 AI：把下面这个接口交给定时任务，每天 9:00 一次，结果按日期存成文件。

[B站视频搜索](../apis/bilibili/videos/search.md) `GET /v1/bilibili/videos/search` · $0.002

每天存一份 B站搜索的第一页，和前一天按内容编号一比，多出来的就是这一天第一页里新出现的视频。

```bash
# crontab -e 打开后先加一行 Key（只放在你自己的机器上）
DATAXAPI_API_KEY=<你的 Key>
# 每天 9:00 一次，按时间存一份
0 9 * * * curl -sG "https://api.dataxapi.com/v1/bilibili/videos/search" --data-urlencode "query=特斯拉" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/bilibili-mentions-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

按现在的价格每次 $0.002，失败不扣费。每天 9:00 一次，30 天最多 30 次，按现价约 $0.06。

接口页上有完整的参数、一份真实返回（人名、正文换成了示例）和分页说明。

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platforms` | 平台，最多 5 个 | 要搜的平台，最多 5 个 | `douyin, weibo, bilibili` |
| `query` | 文本 | 品牌名或关键词 | `露营` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：抖音、B站、YouTube
- 调用：3
- 扣费：$0.018
- 行数：45
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [口碑和评论洞察](https://dataxapi.com/zh/solutions/word-of-mouth/?ref=gh-answers)

这件事的其他 Skills：[评论与口碑](comments.md)

它用到的 15 个接口：[B站视频搜索](../apis/bilibili/videos/search.md) ($0.002)、[抖音视频搜索](../apis/douyin/videos/search.md) ($0.02)、[快手视频搜索](../apis/kuaishou/videos/search.md) ($0.02)、[LinkedIn 帖子搜索](../apis/linkedin/posts/search.md) ($0.002)、[Pinterest 图钉搜索](../apis/pinterest/pins/search.md) ($0.002)、[Reddit 帖子搜索](../apis/reddit/posts/search.md) ($0.002)、[Threads 帖子搜索](../apis/threads/posts/search.md) ($0.002)、[TikTok 视频搜索](../apis/tiktok/videos/search.md) ($0.002)、[微信搜一搜综合搜索](../apis/wechat/posts/search.md) ($0.02)、[微信搜一搜视频号视频搜索](../apis/wechat_channels/videos/search.md) ($0.02)、[微博实时搜索](../apis/weibo/posts/search.md) ($0.002)、[X 帖子搜索](../apis/x/posts/search.md) ($0.002)、[小红书笔记搜索](../apis/xiaohongshu/notes/search.md) ($0.02)、[YouTube 视频搜索](../apis/youtube/videos/search.md) ($0.001)、[知乎内容搜索](../apis/zhihu/posts/search.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[快手 API](../apis/kuaishou.md)、[LinkedIn API](../apis/linkedin.md)、[Pinterest API](../apis/pinterest.md)、[Reddit API](../apis/reddit.md)、[Threads API](../apis/threads.md)、[TikTok API](../apis/tiktok.md)、[微信搜一搜 API](../apis/wechat.md)、[微信视频号 API](../apis/wechat_channels.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)、[知乎 API](../apis/zhihu.md)

---

按目录修订号 bcc5f20474afd972、价目版本 169生成。 [网页版](https://dataxapi.com/zh/skills/mentions/?ref=gh-answers)
