# 视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选

4 种办法：自己账号的数据在视频号助手看；别人的作品在微信里手动看、在搜一搜里搜；自己做抓取要模拟微信客户端，门槛很高；要批量、定期取，就用数据接口。用 DataXAPI，一个账号的作品一页约 15 条 $0.02，一条作品的点赞、评论、转发、收藏 $0.015，不用你的微信。DataXAPI 有十几个微信视频号接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按作品编号取视频号作品最近的数字：点赞、评论、转发、收藏，带作品文案和发布账号 | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 / 次 |
| 按名称找视频号账号：名称要一字不差，同名的都返回 | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 / 次 |
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间等 | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 / 次 |
| 按评论编号和作品编号取一页视频号评论下面的回复（二级评论）：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条 | [`wechat_channels.comments.replies.list`](../apis/wechat_channels/comments/replies/list.md) | $0.015 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 4 种办法各能拿到什么？

视频号前台不显示播放量，别人作品的播放量哪种办法都取不到；作者只能在视频号助手里看自己的。

| 办法 | 能拿到什么 | 要准备什么 | 适合 |
| --- | --- | --- | --- |
| 视频号助手 | 自己账号作品的播放、互动和粉丝数据 | 用自己的微信扫码登录 | 复盘自己的号 |
| 微信里手动看、搜一搜 | 页面上看得到的文案、点赞、评论 | 一条条看、一条条记 | 几十条以内 |
| 自己做抓取 | 看你能维护到什么程度 | 模拟微信客户端，账号容易被限制 | 有专门的开发 |
| 数据接口（DataXAPI） | 账号资料和作品、作品详情和视频地址、评论、搜一搜的视频 | 一把 Key，按次付费 | 量大、定期取、接给 AI |

## 怎么选？

只复盘自己的号：视频号助手，播放量也在里面。偶尔看几十条别人的作品：在微信里手动看、在搜一搜里搜。要批量、定期取别人的作品、评论和账号，或者接进表格、BI 和 AI：用数据接口，不用养微信号，也不用维护模拟客户端的程序。

## 哪个数更准？先看这个数是从哪来的

核对的办法很简单：挑一条自己的作品，同一时间在视频号助手、手机和你用的工具里各看一次点赞数。差几个是时间差；差很多，就问清它的数是什么时候取的。

跨工具比较时，别拿一家的估算去比另一家的实际数。几种数各从哪来：

| 数字 | 从哪来 | 怎么用 |
| --- | --- | --- |
| 视频号助手里的播放、互动、粉丝 | 官方后台，只有你自己的号 | 复盘自己的号，以它为准 |
| 微信里看到的点赞、评论 | 你打开的那一刻 | 抽几条作品，核对别的工具 |
| 友望数据这类视频号数据平台 | 平台整理的直播、商品、品牌榜单和分析 | 看榜单和趋势；各家统计范围不同，用同一家的数前后比 |
| DataXAPI 取的点赞、评论、转发、收藏 | 调用那一刻的公开数字，返回里的 `meta.fetched_at` 是取数时间 | 每天同一时间存一次，看增长；几个号放进一张表里比 |

## 视频号有官方接口吗？

有，但只管授权给你的视频号，而且只有直播和带货。微信的视频号助手 API 分 6 组：直播记录和直播预约、橱窗商品、留资组件、留资服务的直播数据、直播大屏（只返回电商直播间）、罗盘达人版（电商概览、商品、带货人群）。要在视频号助手里开通开放能力、配 AppSecret 和 IP 白名单，或者把视频号助手授权给第三方平台代调。

它的接口列表里没有短视频作品的列表、点赞、评论和播放量，也没有搜索，读不了别人的号。要别人的作品、评论和账号，用下面的数据接口。依据：微信开发者文档的[视频号助手 API 接口列表](https://developers.weixin.qq.com/doc/channels/api/channels)和[视频号助手开放能力](https://developers.weixin.qq.com/doc/oplatform/developers/product/channel/channel_management.html)，2026-12-02 核对。

## 花费、维护和风险怎么比？

价格按 DataXAPI 现行价目；失败不收费。

| 办法 | 花费 | 维护 | 风险 |
| --- | --- | --- | --- |
| 视频号助手 | 免费 | 不用维护 | 只能看自己的号 |
| 微信里手动看、搜一搜 | 免费，花的是人工 | 不用维护 | 量一大就记不过来 |
| 自己做抓取 | 开发的人力，加微信号 | 微信客户端更新后要跟着改 | 账号容易被限制 |
| 数据接口（DataXAPI） | 按次付费：作品列表一页 $0.02，一条作品的互动数 $0.015 | 不用维护 | 不用你的微信，你的号不受影响 |

## 用数据接口采什么、多少钱？

一个号 300 条作品：20 页 × $0.02，$0.4。失败不收费。账号编号是 `v2_` 开头、`@finder` 结尾的一串，按名字找号要一字不差。

| 想采什么 | 接口 | 价格 |
| --- | --- | --- |
| 按名字找账号 | `wechat_channels.users.search` | $0.06 一次 |
| 一个账号的全部作品 | `wechat_channels.users.videos.list` | 一页约 15 条 $0.02 |
| 作品详情和视频文件地址 | `wechat_channels.videos.get` | 每条 $0.02 |
| 作品最近的点赞、评论、转发、收藏 | `wechat_channels.videos.metrics` | 每条 $0.015 |
| 作品的评论，带 IP 属地 | `wechat_channels.videos.comments.list` | 一页约 24 条 $0.02 |
| 按关键词搜视频（走搜一搜） | `wechat_channels.videos.search` | 一页约 10 条 $0.02 |

## 一次真实调用长什么样？

`wechat_channels.users.videos.list` 取一个账号作品列表的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。每条作品的编号在 `id`，点赞、评论、转发、收藏在 `metrics`；下一页把 `page.next_cursor` 作为 `cursor` 传回去。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读。

## 定期取，会不会断？

视频号的网页和请求一变，自己写的脚本就得跟着修。用数据接口，这件事由我们跟：你的请求和读的字段不变，稳定的字段只增不改，要你动手的改动会先写进更新日志。调用出错时，同一次调用里会先重试，有备用线路的接口会自动换过去；还是取不到，就返回写明原因的报错，不扣费，并告诉你多久后再试。

视频号各接口现在能不能用，[状态页](https://dataxapi.com/zh/status/?ref=gh-answers)上公开可查。

## 不写代码怎么采？

接上 DataXAPI 后直接说：“找视频号‘某某’，取它最近 50 条作品，做成表格：文案、发布时间、点赞、评论、转发、收藏”。

## 能取到别人作品的播放量吗？

不能。视频号前台不显示播放量，哪种办法都取不到；作者只能在视频号助手里看自己的。别人的作品能取点赞、评论、转发、收藏，用 `wechat_channels.videos.metrics`，一条 $0.015。

## 视频号的评论能批量导出吗？

能。`wechat_channels.videos.comments.list` 按作品取评论，一页约 24 条，带 IP 属地，一页 $0.02；评论下的回复用 `wechat_channels.comments.replies.list`。30 条作品各取 1 页评论，合计 $0.6。

## 账号编号从哪来？

账号编号是 `v2_` 开头、`@finder` 结尾的一串。手里只有名字，用 `wechat_channels.users.search` 按名字找，名字要一字不差；它返回的 `id` 就是其他接口要传的编号。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的微信，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号用户作品，$0.02 / 次
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号作品互动数据，$0.015 / 次
npx dataxapi call wechat_channels.videos.metrics 'id=14940144898316503592'

# 微信视频号账号搜索，$0.06 / 次
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# 微信视频号用户作品连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/wechat_channels/users/videos/list" \
  --data-urlencode "id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-15。

- [视频号助手](https://channels.weixin.qq.com/)
- 友望数据：首页（2026-12-24 读）

## 接着看

- [微信视频号评论可以导出吗](export-wechat-channels-comments.md)
- [视频号账号全部作品怎么导出](export-wechat-channels-account-videos.md)
- [视频号数据怎么获取？](how-to-get-wechat-channels-data.md)
- [视频号数据怎么导出](export-wechat-channels-data.md)
- [微信数据接口有哪些？公众号、视频号、搜一搜能取什么](wechat-data-apis.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/how-to-collect-wechat-channels-data/
