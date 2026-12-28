# 视频号数据怎么导出

同行账号 300 条作品约 $0.46：用 wechat_channels.users.search 找到账号编号，一页页调 wechat_channels.users.videos.list，写成表格。自己的号先用视频号助手的数据中心，它的页面写着能获取和下载作品的详细数据。DataXAPI 有十几个微信视频号接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按名称找视频号账号：名称要一字不差，同名的都返回 | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 / 次 |
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按作品编号取视频号作品最近的数字：点赞、评论、转发、收藏，带作品文案和发布账号 | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 / 次 |
| 按视频号账号编号取资料：名称、简介、头像、IP 属地、作品数 | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 / 次 |
| 按视频号账号编号取这个账号公开的全部合集：名称、简介、封面、视频数、最近更新时间 | [`wechat_channels.users.collections.list`](../apis/wechat_channels/users/collections/list.md) | $0.02 / 次 |
| 按视频号账号编号取它的直播回放，从新到旧，只给第一页（实测一页最多 59 条）：标题、开播时间、时长、封面等 | [`wechat_channels.users.live_replays.list`](../apis/wechat_channels/users/live_replays/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 自己的号，还是别人的号

两者回答的问题不一样。视频号助手是你登录自己的号用的；DataXAPI 用一把 Key 读任何账号公开显示的内容。

| 对比 | 视频号助手 | DataXAPI |
| --- | --- | --- |
| 谁的数据 | 你登录的那个号 | 知道编号或准确名称的任何账号 |
| 能拿到什么 | 它的页面写的是：视频、直播和粉丝数据，获取和下载作品的详细数据 | 每条作品的文案、发布时间、点赞、评论、转发、收藏 |
| 要注意 | 只能看你登录的那个号 | 任何账号，一把 Key |

## 交表前，用同一条作品核一次数字

把视频号账号编号交给 DataXAPI，用 `wechat_channels.users.videos.list` 取一页，再把第一条的作品编号传给 `wechat_channels.videos.metrics`。一页加一条共 $0.035。

2026 年 12 月 6 日这页有 15 条。第一条在两次返回里都是 109 赞、22 评论、932 转发、422 收藏。把两次取数时间也放进表里，数有变化就分两列保留。公开列表没给播放数，该格留空。自有号可另从视频号助手按作品补上并标明出处。

## 导出一个账号

1. 拿账号编号，`v2_` 开头、`@finder` 结尾。`wechat_channels.users.search` 按一字不差的名称找，$0.06。App 里显示的 `sph` 开头的 ID 这里不能用。

2. 导出。`dataxapi call wechat_channels.users.videos.list id=账号编号 --pages 20 --max-spend 0.4 --out videos.json`：每页约 15 条，从新到旧，每页 $0.02。或者跟你的 AI 说：“取这个视频号的作品，做成表格，每条一行。”20 页加一次查找共 $0.46。

3. 看同行就按账号重复：10 个号各取最新一页，10 × $0.02，$0.2。

## 真导出一个号：5 次调用

2026 年 12 月 6 日，我们拿着账号编号，用 5 次调用取了一个科技媒体号，前后 19.3 秒，合计 $0.095：

| 取什么 | 接口 | 拿到什么 |
| --- | --- | --- |
| 账号资料 | `wechat_channels.users.get` | 名称、简介、作品数 4,619 |
| 作品 | `wechat_channels.users.videos.list` | 第一页 15 条，每条带点赞、评论、转发、收藏 |
| 单条互动数 | `wechat_channels.videos.metrics` | 点赞 109、评论 22、转发 932、收藏 422，和列表里的四个数一样 |
| 合集 | `wechat_channels.users.collections.list` | 5 个合集，共 131 条视频 |
| 直播回放 | `wechat_channels.users.live_replays.list` | 59 场，2025-07-08 到 2026-11-17 |

## 导出前先看两处

是不是要找的那个号。名称会重：我们按一个知名媒体的名字搜，搜到的是没有认证、只有 2 条作品的号。先看搜索结果里的 `verified`，再看账号资料里的作品数 `metrics.posts`，对上了再往后翻。

别一见到旧日期就停。第一页最前面可能是以前的作品，要导“近三个月”，看整页的日期，别看单独一条。

## 看数字怎么变

取到的是读取那一刻的数，隔一段时间再取一次比较。整个号就把列表重翻一遍，每条的数都有：20 页 $0.4。只盯几条，用 `wechat_channels.videos.metrics` 传列表里的 `id`，每条 $0.015：10 条 $0.15。

微信显示成“10万+”的数返回 100002，并在 `approximate` 里标成下限。DataXAPI 只读公开数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号账号搜索，$0.06 / 次
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# 微信视频号用户作品，$0.02 / 次
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号作品互动数据，$0.015 / 次
npx dataxapi call wechat_channels.videos.metrics 'id=14940144898316503592'

# 微信视频号用户作品连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_channels.users.videos.list` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 《时空回响：云上的印加帝国》第8集·卡哈马卡的陷阱 仅仅一百六十… | 上… | 4 | 0 | 8 | 2026-10-17 04:01 |
| 《时空回响：云上的印加帝国》第7集·兄弟相残 瓦斯卡尔与阿塔瓦尔… | 上… | 17 | 0 | 20 | 2026-10-16 03:57 |
| 《时空回响：云上的印加帝国》第6集·神的惩罚 预言中长胡须的白人… | 上… | 20 | 0 | 22 | 2026-10-15 03:54 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [视频号助手](https://channels.weixin.qq.com/)

## 接着看

- [视频号账号全部作品怎么导出](export-wechat-channels-account-videos.md)
- [公众号关联的视频号怎么查？同一家的公众号和视频号一起盯](wechat-official-account-linked-channels.md)
- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](how-to-collect-wechat-channels-data.md)
- [视频号数据怎么获取？](how-to-get-wechat-channels-data.md)
- [微信视频号评论可以导出吗](export-wechat-channels-comments.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-wechat-channels-data/
