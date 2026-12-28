# 抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么

抖音开放平台只给授权你应用的那个用户自己的数据，按关键词搜别人的视频目前不开放；要读公开的视频、账号、评论、热榜和星图达人，用第三方数据接口。DataXAPI 有 50 多个抖音接口，一把 Key 都能调：视频搜索一页 $0.02，评论一页 $0.002。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 抖音有官方 API 吗？

有，叫抖音开放平台，面向企业、个体户、政府和事业单位等组织；个人只能做小程序和小游戏。它读的是授权你应用的抖音用户自己的资料、粉丝和作品，粉丝列表最多 5,000 个。关键词搜视频（`aweme.dy.video_search`）在文档里标为实验能力，目前不开放。

## 三条路怎么选

按你要的数据选：自己的账号走开放平台，别人的公开内容走另外两条。

| 路 | 能拿到什么 | 要什么 |
| --- | --- | --- |
| 抖音开放平台 | 授权用户自己的资料、粉丝、作品 | 组织资质，每项能力单独申请，审核 5 到 7 个工作日 |
| 开源爬虫或自己写 | 网页上看得到的 | 自己处理 `a_bogus`、`msToken` 这类签名，自备账号和代理，改版要跟着改 |
| 第三方数据接口（DataXAPI） | 公开的视频、账号、评论、热榜、巨量算数、星图达人 | 一把 Key，按次付费，失败不收费 |

## DataXAPI 的抖音接口能取什么？

常用的几组如下，全部接口和录制的真实返回在抖音 API 页。

| 想取 | 接口 | 说明 |
| --- | --- | --- |
| 按关键词找视频 | `douyin.videos.search` | 可按最新或最多点赞排，可按发布时间筛；$0.02 一页 |
| 一条视频 | `douyin.videos.get` | 传视频编号，或原样粘贴链接、分享口令 |
| 评论和回复 | `douyin.videos.comments.list`、`douyin.comments.replies.list` | 一页约 20 条，带下一页游标 |
| 账号和作品 | `douyin.users.get`、`douyin.users.videos.list` | 传 `sec_uid` 或主页链接 |
| 热榜和爆款 | `douyin.trends.list`、`douyin.videos.trending` | 热搜榜、上升热点，低粉爆款等视频榜 |
| 关键词热度（巨量算数） | `douyin.index.keywords.history` | 一次最多 5 个词的逐日指数 |
| 星图达人和报价 | `douyin.xingtu.creators.search`、`douyin.xingtu.creators.rates.get` | 达人资料、粉丝画像、各合作形式的报价 |

## 要不要抖音账号或 Cookie？

不要。你只带 DataXAPI 的 Key，不登录抖音，不用 Cookie，也不用自己处理签名。只读公开可见的数据，不能发视频、点赞或评论。

接进 Claude、Cursor 或 ChatGPT 之后，直接说“搜抖音上最近一周的露营视频，取点赞最多的 10 条的评论”，AI 会自己调这些接口。

## 第三方抖音接口各家有什么不同？

差别主要在三处：有没有星图和巨量算数，数据是调用时取还是隔天（T+1），能不能在 ChatGPT、Claude 里直接连。DataXAPI 有 50 多个抖音接口，其中星图十几个、巨量算数 10 个，调用时去取。

8 家逐项对照见[抖音数据 API 哪家好](../compare/best-douyin-data-apis.md)（2026-11-20 核对，DataXAPI 是我们做的）。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频详情，$0.002 / 次
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [抖音开放平台：成为开发者](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform)
- [抖音开放平台：粉丝列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-management/user-data/get-fans-list)
- [抖音开放平台：视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)

## 接着看

- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](douyin-mcp.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音数据怎么导出？](export-douyin-data.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-third-party-data-apis/
