# 视频号数据怎么获取？

用 DataXAPI 的视频号接口，按作品编号或账号编号取：作品的点赞、评论、转发、收藏数，作品下面的评论，账号资料和作品，账号各个合集里的视频，以及通过微信搜一搜按关键词搜视频号视频。DataXAPI 有十几个微信视频号接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |
| 按视频号账号编号取资料：名称、简介、头像、IP 属地、作品数 | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 / 次 |
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按视频号账号编号取这个账号公开的全部合集：名称、简介、封面、视频数、最近更新时间 | [`wechat_channels.users.collections.list`](../apis/wechat_channels/users/collections/list.md) | $0.02 / 次 |
| 按合集编号取一页视频号合集里的视频，按合集自己的顺序（从最早的开始），每页 20 条：文案、作者、发布时间、点赞、评论等 | [`wechat_channels.collections.videos.list`](../apis/wechat_channels/collections/videos/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间等 | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能取到什么

按作品编号（一串数字）：文案、作者、发布时间，点赞、评论、转发、收藏数，以及一级评论（评论者昵称、点赞数、时间、IP 属地）。按账号编号（`v2_` 开头、`@finder` 结尾）：名称、简介、头像、IP 属地、作品数，这个号的作品（从新到旧，每页 15 条），以及这个号公开的全部合集。按合集编号：合集里的视频，每页 20 条。按搜索词（走微信搜一搜）：视频的文案、发布账号名称、点赞和收藏数、时长、封面。

搜到视频后，把 `export/` 开头的 `id` 填到 `wechat_channels.videos.get` 的 `export_id`，在过期前取详情。查评论用详情返回的数字作品编号 `id`。

## 编号从哪来

作品的 `author.id` 就是账号编号。公众号资料里的 `ext.channels_id` 是它关联的视频号，所以有公众号的原始编号，就能找到它的视频号。

有了账号编号，账号的作品列表给出作品编号，作品详情和评论接口用的就是它；合集里的视频列表也给，合集编号来自合集列表。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号作品详情，$0.02 / 次
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# 微信视频号作品评论，$0.02 / 次
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# 微信视频号账号资料，$0.02 / 次
npx dataxapi call wechat_channels.users.get 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号作品评论连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_channels.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 1月1日，星期三。今天是2025年的第一天。曙光初照，晨曦辉映。… |
| 作者 | 人… |
| 赞 | 42,702 |
| 评论 | 140 |
| 分享 | 576,642 |
| 发布时间 (UTC) | 2024-12-31 20:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](how-to-collect-wechat-channels-data.md)
- [微信视频号评论可以导出吗](export-wechat-channels-comments.md)
- [视频号数据怎么导出](export-wechat-channels-data.md)
- [微信数据接口有哪些？公众号、视频号、搜一搜能取什么](wechat-data-apis.md)
- [视频号账号全部作品怎么导出](export-wechat-channels-account-videos.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/how-to-get-wechat-channels-data/
