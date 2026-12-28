# 2026 抖音数据 API 哪家好：星图、巨量算数、评论 8 家对照

要抖音数据，还要星图达人和巨量算数，这里比的几家中 DataXAPI 列的抖音接口最多：50 多个，星图十几个、巨量算数 10 个，每次都在调用的那一刻去取。按任务核对接口清单，另外几家是 2026-11-20 从它们自己的公开页面上读的。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 按需求先给结论

**视频、账号和评论**：DataXAPI 视频搜索一页 $0.02；评论一页、某条评论的回复一页 $0.002；一条视频此刻的播放数和点赞数 $0.002。

**找达人投放（星图）**：DataXAPI，十几个接口，从找达人到报价、粉丝画像、转化和评分。

**搜索趋势（[巨量算数接口](../apis/douyin/index/keywords/history.md) · [在线查询](https://dataxapi.com/zh/tools/douyin-index/?ref=gh-answers)）**：DataXAPI，10 个接口，关键词、品牌、达人的趋势；这里比的其他接口服务都没列。

**接进 AI 代理**：DataXAPI 一个 MCP 地址，ChatGPT 和 Claude 里用 OAuth 登录。

## 各家的抖音接口列了什么

“没列出”是 2026-11-20 在对方自己的页面上没找到，不等于对方一定做不到。

| 服务 | 视频搜索 | 评论和回复 | 单条播放数 | 热榜 | 星图 | 巨量算数 | 数据多新（对方的说法） |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **DataXAPI** | 有 | 有 | 有 | 有 | 有 | 有 | 调用时去取；`meta.fetched_at` |
| Qovia | 有 | 有 | 在作品详情里 | 有 | 有 | 没列出 | 没写 |
| 红狐 RedFox | 有 | 没列出 | 没列出 | 有 | 没列出 | 没列出 | 标 T+1 |
| SocQ | 只有第一页 | 只有评论 | 在作品详情里，有显示才有 | 没列出 | 没列出 | 没列出 | 没写 |
| SocialCrawl | 有 | 有 | 没列出 | 有 | 没列出 | 没列出 | 共享缓存：搜索约 2 分钟 |
| Scavio | 有 | 有 | 有 | 有 | 没列出 | 没列出 | 自称实时 |
| Apify 商店 | 第三方 Actor | 看各个 Actor | 第三方 Actor | 看各个 Actor | 第三方 Actor | 第三方 Actor | 看各个 Actor |
| Bright Data | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 | — |

## 哪家的抖音接口有巨量算数？

这里比的接口服务中只有 DataXAPI 列了：10 个接口，关键词逐日指数和人群、关联词、品牌和达人趋势、上升热点。一个关键词的历史一次 $0.006。Qovia、红狐、SocQ、SocialCrawl、Scavio 都没列；Apify 商店上有几个第三方 Actor 能取（2026-11-20）。

## 哪家的抖音接口有星图达人数据？

DataXAPI 列了十几个星图接口：按名字、粉丝数、预期 CPM、性别找达人，再取每个达人的报价、粉丝画像、转化能力、内容构成、评分和近期作品；找达人一页 $0.004。Qovia 也列了星图；红狐、SocQ、SocialCrawl、Scavio 没列（2026-11-20）。

## 抖音数据是调用时现取，还是 T+1？

DataXAPI 每次调用都在那一刻去抖音取，`meta.fetched_at` 写着取数时间；只有热榜是 5–10 分钟内的快照。红狐的抖音接口标 T+1（“今日定点更新昨日数据”）；SocialCrawl 的搜索走约 2 分钟的共享缓存；其余几家没写（2026-11-20）。

## DataXAPI 的覆盖范围和用法

**深度**：50 多个抖音接口，这里比的接口服务中唯一有巨量算数的，星图也在；同一把 Key 还能取小红书、微信等其他平台。

**数据新、能核对**：调用时去取，每次写明取数时间；每个接口页都有录下来的真实返回；状态页公开。

**花多少先看得见**：调用前接口页就写着价格，失败不收费，每把 Key 能设上限，试用金 $0.1，查抖音视频详情每次 $0.002，可调 50 次。

## 先调一次

搜抖音视频，一页 $0.02：`curl "https://api.dataxapi.com/v1/douyin/videos/search?query=露营" -H "Authorization: Bearer $DATAXAPI_API_KEY"`。2026-10-12 录下的一次返回里，第一条视频点赞 96,505、评论 2,219、转发 60,467，作者粉丝 2,525。

## 怎么比的

2026-11-20 逐家读了对方自己的公开文档、接口目录或给机器读的文件，记下每个平台列了什么。DataXAPI 的接口数和价格随本站公开目录更新。来源列在页末。

本页由 DataXAPI 编写。表格按文档列出的平台、字段和接入方式逐项对照，未实测各家的准确率和可用性。

价格不并排比：各家一页的条数不同（10、20 或最多 50 条），有按次、按条、按积分的，币种也有美元、人民币、英镑。DataXAPI 每个接口的价格调用前就写在接口页和 `prices.json` 里。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音视频播放量，$0.002 / 次
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- Qovia 接口定义（openapi.json）
- 红狐接口文档（按平台）
- 红狐抖音关键词搜索文档（标 T+1）
- SocQ 的 llms.txt，按平台列接口和积分（2026-12-08 读）
- SocialCrawl 的 llms.txt（平台和接口）
- SocialCrawl 缓存说明
- Scavio 的 llms.txt，按平台列接口、积分和 MCP（2026-12-08 读）
- Apify 商店搜索（douyin、xiaohongshu、wechat、weibo）
- Bright Data 采集器列表

## 接着看

- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](../answers/douyin-mcp.md)
- [抖音数据怎么导出？](../answers/export-douyin-data.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](../answers/douyin-third-party-data-apis.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](../answers/douyin-competitor-monitor-daily.md)
- [抖音评论怎么批量导出，挖用户需求](../answers/export-douyin-comments-user-needs.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/best-douyin-data-apis/
