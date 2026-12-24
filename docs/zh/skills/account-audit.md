# 账号体检：这个号做得怎么样？

账号体检能在 17 个平台上跑：示例这一轮调 2 次，最多花 $0.004。

取一个账号的资料（粉丝数、发布数）和最近发布的一页内容，排成一张表：每条内容一行，带上账号自己的数字。两次计费的调用。

**一个快手账号最近的作品**

| 作品 | 播放 | 点赞 |
| --- | --- | --- |
| 一货车轮胎掉落，引发高速险情，好心司机果断停车搬走，点赞👍🏻（来… | 2,389,947 | 24,002 |
| 一眼没注意，幼童从椅子上跌落，危急时刻店员出手了… | 962,963 | 23,121 |
| 蒙古国草原火情逼近我国边境，消防等2000余人正在布控堵截。火情… | 1,405,722 | 43,761 |

真实返回，2026-10-12 录制，节选；账号、店铺和广告主的名字已隐去。 [快手用户作品](../apis/kuaishou/users/videos/list.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill account-audit：https://dataxapi.com/skills/account-audit.zip

[下载技能包](https://dataxapi.com/skills/account-audit.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.004 (最多这么多。失败的调用不收费)
- 调用次数：2 (用示例输入时)
- 硬上限：2 次调用, 任何一轮都不会开得比 $0.06 高

## 可以这样问

- TikTok 上 @trailbrew 这个号做得怎么样？粉丝多少、多久发一条、最近的内容数据如何。
- 给我们自己的 Instagram 账号做个体检，看看哪些内容拖了后腿。
- 合作之前，先把这位达人的数据和最近一页内容给我看看。

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run account-audit platform=tiktok account=nasa --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [TikTok 用户资料](../apis/tiktok/users/get.md) `GET /v1/tiktok/users/get` | 1 × $0.002 | $0.002 |
| [TikTok 用户作品](../apis/tiktok/users/videos/list.md) `GET /v1/tiktok/users/videos/list` | 1 × $0.002 | $0.002 |

2 次调用 · 最多 $0.004. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run account-audit platform=tiktok account=nasa --yes --max-spend 0.004 --out account-audit.csv
```

3. 把结果排成一张表：14 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 账号名称 | 粉丝数 | 发布总数 | 正文 | 发布时间 | 播放或阅读数 |
| --- | --- | --- | --- | --- | --- |
| 野山咖啡 | 218400 | 342 | 海拔 2400 米的一杯手冲 | 2026-10-08T15:02:11Z | 482310 |
| 野山咖啡 | 218400 | 342 | 新到的旅行磨豆机，开箱 | 2026-10-11T17:40:03Z | 171006 |
| 野山咖啡 | 218400 | 342 | 三种滤纸，同一支豆子 | 2026-10-05T16:21:30Z | 64880 |

全部 14 列：`account_name` (账号名称)、`followers` (粉丝数)、`account_posts` (发布总数)、`post_id` (内容编号)、`url` (链接)、`type` (形态)、`title` (标题)、`text` (正文)、`published_at` (发布时间)、`likes` (点赞数)、`comments` (评论数)、`shares` (分享数)、`favorites` (收藏数)、`views` (播放或阅读数)

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platform` | 一个平台 | 账号所在的平台 | `tiktok` |
| `account` | 文本 | 账号名或账号编号，看这个平台的“账号资料”接口收哪一种 | `nasa` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：TikTok
- 调用：2
- 扣费：$0.003
- 行数：10
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [竞品监测](https://dataxapi.com/zh/solutions/competitor-monitoring/?ref=gh-answers)

这件事的其他 Skills：[竞品账号监测](competitors.md)

它用到的 34 个接口：[B站用户资料](../apis/bilibili/users/get.md) ($0.002)、[B站用户投稿](../apis/bilibili/users/videos/list.md) ($0.002)、[抖音用户资料](../apis/douyin/users/get.md) ($0.002)、[抖音用户视频](../apis/douyin/users/videos/list.md) ($0.002)、[Facebook 主页资料](../apis/facebook/pages/get.md) ($0.002)、[Facebook 主页帖子](../apis/facebook/pages/posts/list.md) ($0.002)、[Instagram 用户资料](../apis/instagram/users/get.md) ($0.0011)、[Instagram 用户帖子](../apis/instagram/users/posts/list.md) ($0.002)、[快手用户资料](../apis/kuaishou/users/get.md) ($0.02)、[快手用户作品](../apis/kuaishou/users/videos/list.md) ($0.02)、[LinkedIn 公司主页](../apis/linkedin/companies/get.md) ($0.002)、[LinkedIn 公司帖子](../apis/linkedin/companies/posts/list.md) ($0.002)、[Reddit 用户资料](../apis/reddit/users/get.md) ($0.002)、[Reddit 用户帖子](../apis/reddit/users/posts/list.md) ($0.002)、[Telegram 频道资料](../apis/telegram/channels/get.md) ($0.002)、[Telegram 频道消息](../apis/telegram/channels/messages/list.md) ($0.002)、[Threads 用户资料](../apis/threads/users/get.md) ($0.002)、[Threads 用户帖子](../apis/threads/users/posts/list.md) ($0.002)、[TikTok 用户资料](../apis/tiktok/users/get.md) ($0.002)、[TikTok 用户作品](../apis/tiktok/users/videos/list.md) ($0.002)、[微信视频号账号资料](../apis/wechat_channels/users/get.md) ($0.02)、[微信视频号用户作品](../apis/wechat_channels/users/videos/list.md) ($0.02)、[微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md) ($0.02)、[微信公众号资料](../apis/wechat_mp/accounts/get.md) ($0.02)、[微博用户资料](../apis/weibo/users/get.md) ($0.002)、[微博用户微博](../apis/weibo/users/posts/list.md) ($0.002)、[X 用户资料](../apis/x/users/get.md) ($0.0004 / 条)、[X 用户帖子列表](../apis/x/users/posts/list.md) ($0.002)、[小红书用户资料](../apis/xiaohongshu/users/get.md) ($0.02)、[小红书用户笔记](../apis/xiaohongshu/users/notes/list.md) ($0.02)、[YouTube 频道资料](../apis/youtube/channels/get.md) ($0.001)、[YouTube 频道视频](../apis/youtube/channels/videos/list.md) ($0.002)、[知乎用户回答](../apis/zhihu/users/answers/list.md) ($0.002)、[知乎用户资料](../apis/zhihu/users/get.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[Facebook API](../apis/facebook.md)、[Instagram API](../apis/instagram.md)、[快手 API](../apis/kuaishou.md)、[LinkedIn API](../apis/linkedin.md)、[Reddit API](../apis/reddit.md)、[Telegram API](../apis/telegram.md)、[Threads API](../apis/threads.md)、[TikTok API](../apis/tiktok.md)、[微信视频号 API](../apis/wechat_channels.md)、[微信公众号 API](../apis/wechat_mp.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)、[知乎 API](../apis/zhihu.md)

---

按目录修订号 2ab257e9aaf88344、价目版本 161生成。 [网页版](https://dataxapi.com/zh/skills/account-audit/?ref=gh-answers)
