# 评论与口碑：用户在这条内容下面夸什么、骂什么？

评论与口碑能在 13 个平台上跑：示例这一轮调 3 次，最多花 $0.006。

一页一页取一条内容下面的评论，排成一张表：正文、评论者、点赞数、回复数、发布时间。每页是一次计费的调用。夸什么、骂什么由你自己的 AI 从表里读。

**一条抖音视频下的评论**

| 评论 | 点赞 | 回复 |
| --- | --- | --- |
| …终于有人能懂我设计的意义 | 11,209 | 1 |
| 好聪明呀，瞬间赋予了灵魂… | 2,656 | 1 |
| 此时的设计师：你看，终于有人能懂… | 2,937 | 1 |

真实返回，2026-10-16 录制，节选；账号、店铺和广告主的名字已隐去。 [抖音视频评论](../apis/douyin/videos/comments/list.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill comment-analysis：https://dataxapi.com/skills/comment-analysis.zip

[下载技能包](https://dataxapi.com/skills/comment-analysis.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.006 (最多这么多。失败的调用不收费)
- 调用次数：3 (用示例输入时)
- 硬上限：10 次调用, 任何一轮都不会开得比 $0.05 高

## 可以这样问

- 这条抖音视频下面，大家在夸什么、骂什么？取三页评论看看。
- 把这条内容的评论取下来分分类：买过的人喜欢什么、嫌弃什么？
- 这条视频下面点赞最高的评论是哪几条，说了什么？

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run comments platform=douyin id=7694940173372575014 pages=3 --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [抖音视频评论](../apis/douyin/videos/comments/list.md) `GET /v1/douyin/videos/comments/list` | 3 × $0.002 | $0.006 |

3 次调用 · 最多 $0.006. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run comments platform=douyin id=7694940173372575014 pages=3 --yes --max-spend 0.006 --out comments.csv
```

3. 把结果排成一张表：6 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 正文 | 评论者 | 点赞数 | 回复数 | 发布时间 |
| --- | --- | --- | --- | --- |
| 这个价位能做到这样，可以了 | 露营的老周 | 2481 | 36 | 2026-10-11T12:14:09Z |
| 续航没有宣传的那么久，两天就没电 | 山野咖啡 | 1032 | 58 | 2026-10-11T13:02:41Z |
| 求链接，想给爸妈也买一个 | 小鹿不迷路 | 764 | 12 | 2026-10-12T00:47:20Z |

全部 6 列：`comment_id` (评论编号)、`text` (正文)、`author` (评论者)、`likes` (点赞数)、`replies` (回复数)、`published_at` (发布时间)

## 真实跑一轮拿到了什么

2026-10-13 实跑一次：一条抖音视频，取两页评论；点赞范围取自 2026-10-16 录下的同一条视频的第一页。

- 两次调用，每页 20 条，一共 40 条评论。
- 6 列 40 行全有值：评论编号、正文、评论者、点赞数、回复数、发布时间。
- 10-16 那一页的 20 条评论，点赞从 5 到 11,209：差得很开，按点赞排，先读点赞最多的几条。

## 想定期拿：用接口定时跑

不用每次都问 AI：把下面这个接口交给定时任务，每天 9:00 一次，结果按日期存成文件。

[抖音视频评论](../apis/douyin/videos/comments/list.md) `GET /v1/douyin/videos/comments/list` · $0.002

每天存一份第一页，按评论编号和前一天比：新编号是这一天第一页里新出现的评论，同一条的点赞、回复数一比，就知道讨论往哪边走。

```bash
# crontab -e 打开后先加一行 Key（只放在你自己的机器上）
DATAXAPI_API_KEY=<你的 Key>
# 每天 9:00 一次，按时间存一份
0 9 * * * curl -sG "https://api.dataxapi.com/v1/douyin/videos/comments/list" --data-urlencode "id=7694940173372575014" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/douyin-comments-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

按现在的价格每次 $0.002，失败不扣费。每天 9:00 一次，30 天最多 30 次，按现价约 $0.06。

接口页上有完整的参数、一份真实返回（人名、正文换成了示例）和分页说明。

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platform` | 一个平台 | 内容所在的平台 | `douyin` |
| `id` | 文本 | 内容的编号（视频、笔记或帖子） | `7694940173372575014` |
| `pages` | 整数 | 最多取几页评论，每页是一次计费的调用。1 到 10。默认：3 | `3` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：抖音
- 调用：2
- 扣费：$0.003
- 行数：40
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [口碑和评论洞察](https://dataxapi.com/zh/solutions/word-of-mouth/?ref=gh-answers)

这件事的其他 Skills：[关键词搜索与提及](mentions.md)

它用到的 13 个接口：[B站视频评论](../apis/bilibili/videos/comments/list.md) ($0.002)、[抖音视频评论](../apis/douyin/videos/comments/list.md) ($0.002)、[Facebook 帖子评论](../apis/facebook/posts/comments/list.md) ($0.002)、[Instagram 帖子评论](../apis/instagram/posts/comments/list.md) ($0.002)、[快手作品评论](../apis/kuaishou/videos/comments/list.md) ($0.002)、[Reddit 帖子评论](../apis/reddit/posts/comments/list.md) ($0.002)、[TikTok 视频评论](../apis/tiktok/videos/comments/list.md) ($0.002)、[微信视频号作品评论](../apis/wechat_channels/videos/comments/list.md) ($0.02)、[微博评论](../apis/weibo/posts/comments/list.md) ($0.002)、[X 帖子回复列表](../apis/x/posts/replies/list.md) ($0.002)、[小红书笔记评论](../apis/xiaohongshu/notes/comments/list.md) ($0.02)、[YouTube 视频评论](../apis/youtube/videos/comments/list.md) ($0.002)、[知乎回答评论](../apis/zhihu/answers/comments/list.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[Facebook API](../apis/facebook.md)、[Instagram API](../apis/instagram.md)、[快手 API](../apis/kuaishou.md)、[Reddit API](../apis/reddit.md)、[TikTok API](../apis/tiktok.md)、[微信视频号 API](../apis/wechat_channels.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)、[知乎 API](../apis/zhihu.md)

---

按目录修订号 2ab257e9aaf88344、价目版本 161生成。 [网页版](https://dataxapi.com/zh/skills/comments/?ref=gh-answers)
