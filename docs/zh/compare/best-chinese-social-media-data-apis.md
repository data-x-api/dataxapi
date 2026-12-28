# 2026 中国社媒数据 API 哪家好：抖音、小红书、微信 8 家对照

能取抖音、小红书、微信数据的 8 家里，只有 DataXAPI 把这里比的 8 个平台全列了，微信搜一搜也在内，而且每次都在调用的那一刻去取。按平台逐项对照，另外 7 家列了什么，是 2026-11-20 从它们自己的公开页面上读的。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间等 | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 按需求先给结论

**微信（公众号、视频号、搜一搜）**：DataXAPI，30 多个接口：公众号文章列表、文章全文、调用当下的阅读数和点赞数、评论和回复；视频号的作品、账号和评论；搜一搜的文章和账号，以及[微信指数接口](../apis/wechat/index/keywords/history.md)和[在线查询](https://dataxapi.com/zh/tools/wechat-index/?ref=gh-answers)。另外 7 家都没列出搜一搜。

**抖音，要星图和[巨量算数接口](../apis/douyin/index/keywords/history.md)（[在线查询](https://dataxapi.com/zh/tools/douyin-index/?ref=gh-answers)）**：DataXAPI，50 多个抖音接口，其中星图十几个、巨量算数 10 个。Qovia、红狐、SocQ、SocialCrawl、Scavio 都没列巨量算数。

**小红书，要蒲公英博主数据**：DataXAPI，30 多个小红书接口，其中蒲公英十几个，比另外 7 家列出的都多。

**在 ChatGPT 或 Claude 里用**：DataXAPI 一个远程 MCP 地址接所有平台，ChatGPT 和 Claude 用 OAuth 登录就能连，不用填 Key。

**先试再付**：DataXAPI 试用金 $0.1，按起价 $0.0003 最多 333 次，查小红书笔记详情每次 $0.02，可调 5 次，不用绑卡；之后充美元余额，$10 起，余额不过期，银行卡、支付宝、微信（电脑上）都能付。

## 各家列了哪些平台

“没列出”是 2026-11-20 在对方自己的页面上没找到，不等于对方一定做不到。

| 服务 | 抖音 | 小红书 | 公众号 | 视频号 | 搜一搜 | 微博 | 快手 | B站 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **DataXAPI** | 有 | 有 | 有 | 有 | 有 | 有 | 有 | 有 |
| Qovia | 有 | 有 | 有 | 有 | 没列出 | 有 | 有 | 有 |
| 红狐 RedFox | 有 | 有 | 有 | 有 | 没列出 | 有 | 有 | 有 |
| SocQ | 有 | 有 | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 |
| Apify 商店 | 第三方 Actor | 第三方 Actor | 第三方 Actor | 第三方 Actor | 没列出 | 第三方 Actor | 第三方 Actor | 第三方 Actor |
| SocialCrawl | 有 | 有 | 没列出 | 没列出 | 没列出 | 有 | 没列出 | 没列出 |
| Scavio | 有 | 没列出 | 没列出 | 没列出 | 没列出 | 有 | 有 | 没列出 |
| Bright Data | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 | 没列出 | 一个采集器 |

## 各家怎么用、怎么付

都按对方自己页面 2026-11-20 的写法。

| 服务 | 是什么 | 数据多新（对方的说法） | MCP 怎么连 | 免费试用 | 币种 |
| --- | --- | --- | --- | --- | --- |
| **DataXAPI** | 一个接口和 MCP 地址接本页对比的 8 个平台，用多少付多少 | 调用时去取，每次返回带 `meta.fetched_at` | OAuth 或 Key，一个地址 | $0.1 试用金，不绑卡 | 美元；银行卡、支付宝、微信 |
| Qovia | 社媒和电商数据接口，按次 | 接口没写 | Key | 50 次 | 美元；卡或支付宝另收 4.4% + $0.3 |
| 红狐 RedFox | 国内平台，按次 | 公开接口标 T+1（微博标实时） | Key；每个平台一个地址 | 有试用额度，数没写 | 人民币，¥100 起充 |
| SocQ | 给开发者和 AI 代理的社媒数据接口：先提交任务再取结果；按请求或按条扣积分 | 没写 | Key，一个托管地址 | 没写 | 美元积分，每个 $0.005 |
| Apify 商店 | 第三方作者的采集器市场，各自按条定价，另收启动费 | 没写 | OAuth 或 token | 每月 $5 用量 | 美元 |
| SocialCrawl | 一个接口 75 个平台，积分包 | 共享缓存：搜索约 2 分钟 | Key | 100 积分 | 英镑，£15 起 |
| Scavio | 给 AI 代理的搜索和数据接口，覆盖搜索、社媒、电商等站点；按次扣积分 | 自称实时 | OAuth 或 Key，一个远程地址 | 50 积分，不绑卡 | 美元 |
| Bright Data | 网页采集平台；MCP 是通用搜索和采集 | 没写 | Key 放在地址里 | 每月 5,000 条（按它页面的写法） | 美元 |

## 公众号、视频号、搜一搜，哪家都能取？

这 8 家里只有 DataXAPI 三样都列了：公众号 10 个接口、视频号十几个、搜一搜 7 个。Qovia、红狐列了公众号和视频号；7 家都没列出搜一搜（2026-11-20）。

文章的阅读、点赞、转发用 wechat_mp.articles.metrics 取，是调用当下的数（一篇 $0.02）；全文用 wechat_mp.articles.get；一个号的文章列表用 wechat_mp.accounts.articles.list（一页 $0.02）。红狐的公开接口标 T+1，它优质库的公众号作品列表发布时间最早到 2026-04-01（对方页面，2026-11-20）。

## 抖音：哪家有星图和巨量算数？

DataXAPI 两样都有：星图十几个接口（找达人、报价、粉丝画像、转化、评分），巨量算数 10 个（关键词、品牌、达人的趋势），抖音一共 50 多个。Qovia 列了星图；红狐、SocQ、SocialCrawl、Scavio 两样都没列，这 5 家都没列巨量算数；Apify 商店上有几个第三方 Actor 能取（2026-11-20）。

## 小红书：哪家有蒲公英博主数据？

DataXAPI 小红书 30 多个接口里有十几个蒲公英：找博主、博主资料、粉丝画像、粉丝走势、报价和投放成本、博主笔记、热门笔记、关键词指数。Qovia 列得更少；红狐的蒲公英标着下线；SocQ、SocialCrawl、Scavio 没列（2026-11-20）。

## 数据是调用时现取，还是隔天的（T+1）？

DataXAPI 每次调用都在那一刻去平台取，返回里的 `meta.fetched_at` 写着取数时间；只有榜单和热点是 5–10 分钟内的快照。别家里，红狐的公开接口标 T+1，SocialCrawl 的搜索走约 2 分钟的共享缓存，其余几家没写。

## 能在 ChatGPT、Claude、Cursor 里用吗？

能。DataXAPI 一个远程 MCP 地址 `https://api.dataxapi.com/mcp` 接所有平台：ChatGPT 和 Claude 用 OAuth 登录，不用填 Key；Cursor 等客户端在请求头里带 Key。它在 MCP 官方登记处的名字是 `com.dataxapi/mcp`。红狐是每个平台一个地址；Apify 和 Scavio 也支持 OAuth。

## DataXAPI 的覆盖范围和用法

**覆盖**：8 家里唯一把这里比的平台全列了的，另有搜一搜、巨量算数和 14 个蒲公英接口。

**数据新**：调用时去取，每次返回写明取数时间。

**所有平台同一种格式**：作者在 `author`，互动数在 `metrics`，下一页在 `page.next_cursor`。小红书 21 个接口的返回，经 MCP 读到的是 3.6 万 token，平台原始 JSON 是 48 万（2026-11-06 统计）。

**花多少先看得见**：每个接口的价格调用前就写在接口页和 `prices.json` 里；失败不收费（我们或平台出错、超时）；每把 Key 可以按日、按月或总额设上限。

**可以自己核对**：状态页公开，按平台写可用率；每个接口页都有一份录下来的真实返回。

## 先调一次

按关键词搜抖音视频，一页 $0.02：`curl "https://api.dataxapi.com/v1/douyin/videos/search?query=露营" -H "Authorization: Bearer $DATAXAPI_API_KEY"`。2026-10-12 录下的一次返回里，第一条视频点赞 96,505、评论 2,219、转发 60,467，作者粉丝 2,525，都在 `metrics` 和 `author` 下，和其他平台一样。

## 怎么比的

2026-11-20 逐家读了对方自己的公开文档、接口目录或给机器读的文件，记下每个平台列了什么。DataXAPI 的接口数和价格随本站公开目录更新。来源列在页末。

本页由 DataXAPI 编写。表格按文档列出的平台、字段和接入方式逐项对照，未实测各家的准确率和可用性。

价格不并排比：各家一页的条数不同（10、20 或最多 50 条），有按次、按条、按积分的，币种也有美元、人民币、英镑。DataXAPI 每个接口的价格调用前就写在接口页和 `prices.json` 里。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 抖音视频详情，$0.002 / 次
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.accounts.articles.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 文章链接（已脱敏） | 作者 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- Qovia 接口定义（openapi.json）
- Qovia 价格页
- Qovia MCP 文档
- 红狐接口文档（按平台）
- 红狐抖音关键词搜索文档（标 T+1）
- 红狐公众号作品列表文档
- 红狐价格页
- 红狐 MCP 页
- SocQ 的 llms.txt，按平台列接口和积分（2026-12-08 读）
- Apify 商店搜索（douyin、xiaohongshu、wechat、weibo）
- Apify 的 llms.txt
- SocialCrawl 的 llms.txt（平台和接口）
- SocialCrawl 缓存说明
- SocialCrawl 积分说明
- Scavio 的 llms.txt，按平台列接口、积分和 MCP（2026-12-08 读）
- Scavio 价格页（2026-12-08 读）
- Bright Data 采集器列表

## 接着看

- [在 Claude Code、Codex 里怎么取抖音、公众号、小红书数据？](../answers/claude-code-codex-china-social-data.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](../answers/dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](../answers/deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](../answers/doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](../answers/is-dataxapi-reliable.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/best-chinese-social-media-data-apis/
