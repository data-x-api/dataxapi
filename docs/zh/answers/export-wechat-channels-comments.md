# 微信视频号评论可以导出吗

可以：10 条作品各取 3 页评论约 $0.68，约 720 条，用 wechat_channels.videos.comments.list，每页 $0.02。每条带正文、评论者昵称、点赞、时间和 IP 属地。视频号助手自己的介绍里，我们没有看到导出评论。DataXAPI 有十几个微信视频号接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |
| 按评论编号和作品编号取一页视频号评论下面的回复（二级评论）：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条 | [`wechat_channels.comments.replies.list`](../apis/wechat_channels/comments/replies/list.md) | $0.015 / 次 |
| 按名称找视频号账号：名称要一字不差，同名的都返回 | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 / 次 |
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 微信自己的工具怎么写

视频号助手的页面把评论放在互动管理里：浏览、管理、回复。写到下载的是数据中心，下的是作品的详细数据。视频号助手 API 的列表里是直播记录、橱窗、留资、直播大屏和罗盘达人版，没有作品评论的接口。这是这两个页面写的内容，我们没有登录进去进一步看。

## 怎么导出

1. 找作品。`wechat_channels.users.search` 按一字不差的名称找账号，$0.06；`wechat_channels.users.videos.list` 每页约 15 条，$0.02。`metrics.comments` 能看出哪些作品值得读。

2. 手里只有分享链接，用 `wechat_channels.videos.get` 传链接，$0.02，返回的 `id` 就是作品编号。

3. 导出。`dataxapi call wechat_channels.videos.comments.list id=作品编号 --pages 3 --max-spend 0.06 --out comments.json`，每页约 24 条。结果是 JSON，几行代码或者你的 AI 就能转成 CSV 或 Excel。或者跟你的 AI 说：“取这些作品各 3 页评论，做成表格，去掉评论者昵称。”加 `view=full` 才有 IP 属地。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 找账号，取一页作品 | 1 × $0.06 + 1 × $0.02 | $0.08 |
| 10 条作品各 3 页评论 | 30 × $0.02 | $0.6 |
| 20 条评论下各取一页回复 | 20 × $0.015 | $0.3 |

## 要知道的

这里是一级评论，不带每条的回复数。回复要另调 `wechat_channels.comments.replies.list`，每页约 10 条，传评论的 `id` 和 `post_id`。评论者只有昵称和头像，`author.id` 是匿名编号，对应不到账号。DataXAPI 只读公开数据。分析和分享时去掉昵称。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号作品评论，$0.02 / 次
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# 微信视频号评论回复，$0.015 / 次
npx dataxapi call wechat_channels.comments.replies.list 'id=14462557903411284138' 'post_id=14462543356698040491'

# 微信视频号账号搜索，$0.06 / 次
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# 微信视频号作品评论连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_channels.videos.comments.list` 在 2026-10-13 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| 岁序更替 万象更新 你好 2025… | 薯… | 132 | 2024-12-31 23:22 |
| 刚刚睡醒，谁懂啊… | 芷… | 41 | 2024-12-31 20:36 |
| 岁序更替，万象更新 心怀暖阳，梦想… | 林… | 10 | 2025-01-01 00:21 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [视频号助手](https://channels.weixin.qq.com/)
- [微信开放文档：视频号助手 API](https://developers.weixin.qq.com/doc/channels/api/channels/)

## 接着看

- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](how-to-collect-wechat-channels-data.md)
- [视频号账号全部作品怎么导出](export-wechat-channels-account-videos.md)
- [视频号数据怎么获取？](how-to-get-wechat-channels-data.md)
- [公众号关联的视频号怎么查？同一家的公众号和视频号一起盯](wechat-official-account-linked-channels.md)
- [视频号数据怎么导出](export-wechat-channels-data.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-wechat-channels-comments/
