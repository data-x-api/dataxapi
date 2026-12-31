# 视频号的 …@finder 账号编号和 export 编号是什么？

视频号账号有一个 v2_ 开头、@finder 结尾的编号，DataXAPI 的账号接口要的就是它，不是 App 里显示的 sph 开头的视频号 ID。export 编号（export/…）是微信搜一搜给视频的加密编号，过期前可用作作品详情的 export_id。DataXAPI 有十几个微信视频号接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频号账号编号取资料：名称、简介、头像、IP 属地、作品数 | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 / 次 |
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间等 | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 微信官方写明的编号

微信小程序接口 `wx.openChannelsActivity` 的参数 `finderUserName` 说明是“视频号 id，以'sph'开头的id，可在视频号助手获取”，`feedId` 是视频的 feedId；官方指南说 feedId 要登录视频号助手，在“动态管理”里复制。它们是给小程序打开视频用的。

## DataXAPI 用的编号

`v2_…@finder` 这种账号编号，微信没有公开说明。一个公开的开源项目里，账号用户名的示例就是这种写法；DataXAPI 实录的每个账号也都是：`v2_`，一串十六进制字符，`@finder`。

据公开的开源项目说明，微信搜一搜的结果卡片用一个叫 `exportId` 的字段标识视频号视频，它是加密过的。DataXAPI 在搜索结果里把它作为视频的 `id` 原样给出；它不是作品接口要的数字编号，同一条视频以后再搜，也不保证还是这个编号。

| 编号 | 样子（虚构） | 在 DataXAPI 里 |
| --- | --- | --- |
| App 显示的视频号 ID | `sph` 加字母 | 不收 |
| 账号编号 | `v2_0123456789abcdef0123456789abcdef@finder` | `wechat_channels.users.get`、`wechat_channels.users.videos.list` 的 `id`；作品的 `author.id` |
| 作品编号 | 数字，至多 20 位，按文本处理 | `wechat_channels.videos.get`、`wechat_channels.videos.comments.list` 的 `id`；账号作品列表里的 `id` |
| export 编号 | `export/` 加字母 | `wechat_channels.videos.search` 结果里的 `id`，填到 `wechat_channels.videos.get` 的 `export_id` |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号账号资料，$0.02 / 次
npx dataxapi call wechat_channels.users.get 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号用户作品，$0.02 / 次
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号作品详情，$0.02 / 次
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [微信开发文档：wx.openChannelsActivity](https://developers.weixin.qq.com/miniprogram/dev/api/open-api/channels/wx.openChannelsActivity.html)
- [微信开发文档：打开视频号视频](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/channels-activity.html)
- wx_channel（开源项目）：评论抓取说明
- wx_channels_download（开源项目）：搜索卡片字段

## 接着看

- [视频号数据怎么获取？](how-to-get-wechat-channels-data.md)
- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](how-to-collect-wechat-channels-data.md)
- [视频号账号全部作品怎么导出](export-wechat-channels-account-videos.md)
- [微信视频号评论可以导出吗](export-wechat-channels-comments.md)
- [公众号关联的视频号怎么查？同一家的公众号和视频号一起盯](wechat-official-account-linked-channels.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-channels-finder-id/
