# 快手数据怎么采集？创作者服务平台、开放平台、爬虫、数据接口怎么选

5 种办法：自己账号的数据在快手创作者服务平台看；快手开放平台要先做资质认证，读的是授权用户自己的视频；别人的作品可以在快手里手动看；量大或要定期取别人的视频、评论和账号，就自己写爬虫或用数据接口。用 DataXAPI，一条作品的详情和播放数 $0.002，搜一页视频 $0.02，不用你的快手账号。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页快手账号，可只看认证账号或正在直播的账号、按性别筛选、按粉丝数排序：用户编号、显示名、快手号、简介、粉丝数等 | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 / 次 |
| 按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在的作品编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间、IP 属地 | [`kuaishou.comments.replies.list`](../apis/kuaishou/comments/replies/list.md) | $0.002 / 次 |
| 按用户编号取快手用户资料：显示名、快手号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 / 次 |
| 按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间 | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 / 次；sort=popular 时 $0.002 / 次 |
| 取快手热榜：50 个热点词连同平台置顶的条目，带名次和热度 | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 5 种办法各能拿到什么？

按能拿到什么、要不要账号、花费、维护和风险比。价格按 DataXAPI 现行价目，失败不收费。

| 办法 | 能拿到什么 | 账号和登录 | 花费 | 维护 | 风险 |
| --- | --- | --- | --- | --- | --- |
| 快手创作者服务平台 | 自己作品的播放、互动和粉丝数据 | 用自己的账号登录 | 免费 | 不用维护 | 只能看自己的号 |
| 快手开放平台 | 授权用户自己的视频列表和详情，一页最多 200 条；文档里没有评论和搜索接口 | 资质认证（企业、法人、管理员信息），审核通过后建应用，用户授权 | 见平台文档 | 跟着平台的接口调整 | 读不到别人的内容 |
| 在快手里手动看 | 页面上看得到的作品、点赞、评论 | 快手 App 或网页 | 免费，花的是人工 | 不用维护 | 量一大就记不过来 |
| 自己写爬虫 | 网页能返回的 | 设备标识（`did`、`kww` 这类参数）和登录态 | 开发的人力，加账号和代理 | 参数一变就要修 | 频率一高就要验证 |
| 数据接口（DataXAPI） | 视频搜索、作品详情和播放数、评论和回复、账号和作品、热榜，同一种格式 | 一把 Key，不用你的平台账号 | 按次付费，一次 $0.002 起 | 不用你维护 | 不用你的账号，你的号不受影响 |

## 怎么选？

只复盘自己的号：创作者服务平台。做给快手用户登录使用的应用：开放平台。偶尔看几十条作品：在快手里手动看。要批量、定期取别人的作品、评论和账号，或者接进表格、BI 和 AI：用数据接口，不用养账号、管设备参数。

## 用数据接口采什么、多少钱？

搜 1 页视频，再取其中 20 条作品各 1 页评论，合计 $0.06。50 条作品各取一次详情和播放数，$0.1。

| 想采什么 | 接口 | 价格 |
| --- | --- | --- |
| 按关键词找视频 | `kuaishou.videos.search` | 一页 $0.02 |
| 按关键词找账号 | `kuaishou.users.search` | 一页 $0.02 |
| 一条作品的播放数和互动数 | `kuaishou.videos.get` | 每条 $0.002 |
| 作品的评论和回复 | `kuaishou.videos.comments.list`、`kuaishou.comments.replies.list` | 一页 $0.002 |
| 账号资料和全部作品，可按最新或最热排 | `kuaishou.users.get`、`kuaishou.users.videos.list` | 作品一页 $0.02 |
| 快手热榜 | `kuaishou.trends.list` | $0.002 一次 |

## 按要做的事：一个月花多少、怎么少花

按 30 天算，价格按现行价目，失败不收费。把数字换成你自己的就行。

| 要做的事 | 怎么调 | 一个月 | 怎么少花 |
| --- | --- | --- | --- |
| 盯 20 个同行账号的新作品 | 每天各取作品第 1 页（`kuaishou.users.videos.list`，按最新排），600 次 | $12.00 | 碰到已经存过的作品就不再翻页；改成每周查一次，约 $1.6 |
| 跟一个关键词的新作品和评论 | 每天按最新发布搜 1 页，再给互动最多的 5 条各取 1 页评论：30 次搜索、150 次评论 | $0.9 | 搜索结果已经带播放数和互动数，不用再逐条取详情；只给互动多的作品拉评论 |
| 找能合作的账号 | 按关键词搜 5 页账号（可按粉丝数排、只看认证），再取其中 20 个的作品各 1 页 | 一次 $0.5 | 先按粉丝数和认证筛，只给留下的取作品 |

## 一次真实调用长什么样？

`kuaishou.videos.get` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。播放数在 `metrics.views`，点赞、评论、转发、收藏也在 `metrics`，作者在 `author`。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读，换成你自己的 Key 就能跑。

## 快手有官方 API 吗？

有。快手开放平台要先填企业、法人和管理员信息做资质认证，审核通过才能建应用；它的视频接口读的是授权用户自己的视频，一页最多 200 条，文档里没有评论和搜索接口。要读别人的公开作品和评论，用数据接口。

## 作品编号和用户编号在哪？

作品编号是作品链接里 3x 开头的那一段，用户编号是一串数字（不是快手号）。手里只有链接或分享文字时，原样粘贴进 `url`。

## 数据是实时的吗？

按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`，写着这份数据是什么时候取的。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的快手账号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手作品详情，$0.002 / 次
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 快手用户搜索，$0.02 / 次
npx dataxapi call kuaishou.users.search 'query=人民日报'

# 快手视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/kuaishou/videos/get" \
  --data-urlencode "id=3x5pf8ia4zc76tc" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`kuaishou.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 作者 | 人… |
| 赞 | 214,274 |
| 评论 | 2,420 |
| 分享 | 1,615 |
| 播放 | 4,677,862 |
| 发布时间 (UTC) | 2026-10-07 02:29 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- [快手创作者服务平台](https://cp.kuaishou.com/)
- [快手开放平台：接入指南](https://open.kuaishou.com/platformDocs/newGuide/entry)
- [快手开放平台：查询用户视频](https://open.kuaishou.com/platformDocs/openAbility/contentManagement/searchForVideos)

## 接着看

- [快手数据接口有哪些？视频、用户、评论怎么取](../answers/kuaishou-data-apis.md)
- [快手 MCP：在 Claude、Cursor 里查快手数据](../answers/kuaishou-mcp.md)
- [快手作品是视频还是图集，接口怎么区分？](../answers/kuaishou-photo-set-vs-video.md)
- [怎么批量查账号和评论的 IP 属地？8 个平台 28 个接口逐项对照](../answers/ip-location-by-platform.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](../answers/social-listening-api-china.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/how-to-collect-kuaishou-data/
