# 快手数据接口有哪些？视频、用户、评论怎么取

快手开放平台读的是授权用户自己的视频，文档里没有评论和搜索接口；要按关键词找视频、读任一作品的详情和评论、任一账号的作品，用第三方数据接口。DataXAPI 有十几个快手接口：作品详情和评论一次 $0.002，视频搜索一页 $0.02。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |
| 按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页快手账号，可只看认证账号或正在直播的账号、按性别筛选、按粉丝数排序：用户编号、显示名、快手号、简介、粉丝数等 | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 / 次 |
| 按用户编号取快手用户资料：显示名、快手号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 / 次 |
| 按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间 | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 / 次；sort=popular 时 $0.002 / 次 |
| 取快手热榜：50 个热点词连同平台置顶的条目，带名次和热度 | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 网页软件、采集器和接口，分别给你什么？

网页会员给整理好的榜单，按月或按年收费；采集器把网页上的内容存成表格；接口给原始数据，按次收费，程序和 AI 助手都能定时取。下表的价格和功能，2026 年 12 月 23 日核对自各家页面。

2026 年 12 月 23 日，我们取了一次快手热卖榜：一次调用回来 50 件商品，带标题、价格和店铺编号，扣 $0.002。每天存一份，一个月 $0.06，就能看出哪些商品在榜上留得久。

| 办法 | 给什么 | 公开价格 | 怎么拿走数据 |
| --- | --- | --- | --- |
| 飞瓜数据快手版 | 快手直播、商品、播主、品牌的榜单和分析 | 运营版 ¥399/月，商家版 ¥1,299/月，品牌版 ¥4,399/月，集团版一年 ¥53,750 | 版本页把多维度数据导出写在集团版 |
| 八爪鱼 | 通用网页采集器，配置规则或用模板 | 有免费版 | 导出表格；团队版列有接口 |
| DataXAPI | 快手视频、评论、账号、热榜、热卖商品的原始数据 | 作品详情和评论一次 $0.002，视频搜索一页 $0.02 | 表格、数据库或 AI 助手 |

## 用快手搜到两家户外店，能直接比较它们的表现吗？

2026 年 12 月 25 日，用 DataXAPI 的 `kuaishou.videos.search` 搜“露营装备”，选近一周、最多点赞。一页 $0.02，取到 10 条。按作者编号分组、作品编号去重，下面两家各出现一次。表里是这页能看到的作品，只有一条时，中位数就等于这条的点赞数。

要看两家近 30 天的表现，把各自的 `author.id` 交给 `kuaishou.users.videos.list`，按最新各取一页共 $0.04。按发布日期筛同一段时间，没到起始日就用游标继续取，每页 $0.02。遇到置顶旧作别提前停。缺页就注明只算了几页，别拿一条作品给店铺排名。

多条作品怎么算？12 月 24 日实测“央视新闻”最新一页，20 条都在近 30 天内。把点赞数从小到大排，中间两条分别是 40,180 和 40,465 赞，取平均得 40,322.5 赞。[这一页最高的一条](https://www.kuaishou.com/short-video/3xm5spw5heaskck)有 396,566 赞，单看它会高估平时的表现。

| 户外店 | 页内作品数 | 点赞中位数 | 最高赞作品 |
| --- | --- | --- | --- |
| 山鹰户外用品工厂店 | 1 | 2 | [烧烤点火](https://www.kuaishou.com/short-video/3xayvncm6dhtgka) |
| 北山狼户外旗舰店 | 1 | 1 | [露营猛火炉](https://www.kuaishou.com/short-video/3x3vbzcsp42zu8c) |

## 快手有官方 API 吗？

有。快手开放平台要先做资质认证，填公司、法人和管理员信息，审核通过才能建应用。视频接口（`/openapi/photo/list`、`/openapi/photo/info`）读的是授权用户自己的视频，一页最多 200 条；我们在它的文档里没有找到评论或搜索接口。

## DataXAPI 的快手接口能取什么？

作品编号是作品链接里 3x 开头的那一段，用户编号是一串数字（不是快手号）。手里只有链接或分享文字时，原样粘贴进 `url`。

| 想取 | 接口 | 价格 |
| --- | --- | --- |
| 按关键词找视频 | `kuaishou.videos.search` | $0.02 一页 |
| 按关键词找账号 | `kuaishou.users.search` | $0.02 一页 |
| 一条作品：播放数、互动数 | `kuaishou.videos.get` | $0.002 |
| 作品评论和回复 | `kuaishou.videos.comments.list`、`kuaishou.comments.replies.list` | $0.002 一页 |
| 账号资料和作品 | `kuaishou.users.get`、`kuaishou.users.videos.list` | $0.02 一页，可按最新或最热排 |
| 快手热榜 | `kuaishou.trends.list` | $0.002，50 个热点词 |

## 自己爬快手难在哪？

网页端要设备标识（`did`、`kww` 这类参数）和登录态，频率一高就要验证。用数据接口，你只带 Key，不用账号、Cookie 和设备。

举例：搜 1 页视频，再取其中 20 条作品各 1 页评论，是 1 × $0.02 + 20 × $0.002，共 $0.06。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 快手作品详情，$0.002 / 次
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# 快手作品评论，$0.002 / 次
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

# 快手视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`kuaishou.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 顺… | 0 | 0 | 0 | 4 | 2026-10-10 23:04 |
| 顺… | 0 | 0 | 0 | 23 | 2026-10-09 22:45 |
| 顺… | 0 | 0 | 0 | 48 | 2026-10-10 03:01 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [快手开放平台：接入指南](https://open.kuaishou.com/platformDocs/newGuide/entry)
- [快手开放平台：查询用户视频](https://open.kuaishou.com/platformDocs/openAbility/contentManagement/searchForVideos)
- 飞瓜数据快手版：版本与价格（2026-12-23 读）
- 八爪鱼：版本与价格（2026-12-23 读）

## 接着看

- [快手 MCP：在 Claude、Cursor 里查快手数据](kuaishou-mcp.md)
- [快手作品是视频还是图集，接口怎么区分？](kuaishou-photo-set-vs-video.md)
- [怎么批量查账号和评论的 IP 属地？8 个平台 28 个接口逐项对照](ip-location-by-platform.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](one-key-china-social-data-api.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kuaishou-data-apis/
