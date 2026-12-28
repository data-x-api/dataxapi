# 抖音接口怎么选：搜索、账号、评论各用哪个

3 个接口够日常用：手里是关键词，用 douyin.videos.search（$0.02）；是账号链接，用 douyin.users.videos.list（$0.002）；是视频，用 douyin.videos.comments.list（$0.002）。要你的用户登录授权你的应用，才选抖音开放平台。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页抖音账号：账号编号、显示名、头像、粉丝数、作品数、获赞总数 | [`douyin.users.search`](../apis/douyin/users/search.md) | $0.002 / 次 |
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |
| 按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间 | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 / 次 |
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 按手里有什么来选

查播放量用 [douyin.videos.metrics](../apis/douyin/videos/metrics.md)。`douyin.videos.get` 返回详情和互动数，不含播放量。链接原样贴就行：网页链接、手机分享链接、v.douyin.com 短链接、整段分享口令，收 `url` 的接口都认。

| 手里有 | 想要 | 接口 | 每次 |
| --- | --- | --- | --- |
| 关键词 | 视频，每页约 8 条；可按最新、点赞排，可按发布时间筛 | `douyin.videos.search` | $0.02 |
| 关键词 | 账号，每页约 30 个 | `douyin.users.search` | $0.002 |
| 账号链接 | 账号资料：粉丝、作品数；加 `view=full` 有获赞总数 | `douyin.users.get` | $0.002 |
| 账号链接 | 它的视频，从新到旧，每页约 20 条 | `douyin.users.videos.list` | $0.002 |
| 视频链接 | 文案、作者、点赞、评论、分享、收藏 | `douyin.videos.get` | $0.002 |
| 视频链接 | 播放数和点赞数 | `douyin.videos.metrics` | $0.002 |
| 视频链接 | 评论，每页约 20 条 | `douyin.videos.comments.list` | $0.002 |
| 评论编号和视频编号 | 回复，每页约 20 条 | `douyin.comments.replies.list` | $0.002 |
| 还没有目标 | 热榜，约 50 条，带名次和热度 | `douyin.trends.list` | $0.002 |

## 和抖音开放平台的区别

开放平台的入驻页写的主要是企业、个体工商户、党政机关、事业单位、社会组织，要提供相应证照。它的 OpenAPI 列表从 `access_token` 开始，写的是用户授权第三方调用接口的凭证。它的搜索能力页写着，这项能力是实验能力，现不对外开放。

它面向让用户用抖音登录、操作他们自己账号的应用。DataXAPI 用一把 Key 读公开的视频、账号和评论，不用注册应用，也不用你的账号。

## 一次调研多少钱

10 个词每页 $0.02，约 80 条视频，$0.2。挑 20 条各取 5 页评论，100 次，每次 $0.002，$0.2，约 2,000 条评论。共 $0.4。再看 20 个同行账号各最新一页，20 × $0.002，$0.04。

搜索结果、账号的视频列表和视频详情都没有播放数，只对要紧的视频用 `douyin.videos.metrics` 取。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [抖音开放平台：入驻开发者平台](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform)
- [抖音开放平台：OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list)
- [抖音开放平台：抖音搜索能力](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/search-management/item-search)

## 接着看

- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/which-douyin-api-to-use/
