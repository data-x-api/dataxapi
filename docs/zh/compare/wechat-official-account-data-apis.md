# 公众号数据接口怎么选

自己写爬虫要养微信号、对付封号、跟着改版修解析，数据接口带一把 Key 就能调。DataXAPI 调用时现取，今天发的文章和阅读数当下就能读到；红狐的公开接口隔天更新（T+1），微信官方接口只管你自己的号。DataXAPI 这里用到的接口一次 $0.02 起，失败不收费；别家的情况核对于 2026-10-29，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁 | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三件事和四条路

查公众号数据，先问三件事：能不能查别人的号；有没有阅读数；数据多新。下表按这三件事排。

| 路线 | 能查别人的号 | 阅读数 | 数据时效 |
| --- | --- | --- | --- |
| 微信官方接口 | 不能，只能用自己号或授权号的凭证 | 有，图文阅读数据只到昨天 | `end_date` 不能晚于昨日 |
| 自己抓（搜狗微信、抓包） | 能 | 抓包能拿，要登录自己的微信 | 参数约 4 小时过期；项目说明写不能做实时 |
| 红狐 RedFox | 能 | 有 | 标 T+1：“非实时，今日定点更新昨日数据”；历史文章只回到 2026-04-01 |
| DataXAPI | 能 | 有，调用时现取 | 调用时现取，每个返回带 `meta.fetched_at` |

## DataXAPI 有什么不同

按链接、编号、关键词的调用都在调用时现取，每个返回带 `meta.fetched_at`，写明是什么时候取的。阅读数过了 10 万，微信只显示“10万+”，这时返回 100001，并在 `approximate` 里标成下限。

不用你的微信号，也不用 Cookie。Key 放在请求头 `Authorization: Bearer` 里。

公众号、视频号、搜一搜和抖音、小红书等平台用同一把 Key、同一种 JSON 格式。远程 MCP 地址是 `https://api.dataxapi.com/mcp`，ChatGPT 和 Claude 的连接器用 OAuth 登录，不用填 Key。`llms.txt`、`openapi.json`、`prices.json` 和每页的 `.md` 版本都公开。

## 什么时候用 DataXAPI

要读别人的号、要调用当下的数字、公众号之外还要抖音、小红书或海外平台、要在 AI 客户端里用 MCP：DataXAPI。

## 怎么换到 DataXAPI

**按号取文章列表**：wechat_mp.accounts.articles.list，`id` 传 `gh_` 开头的原始编号。只知道号名，先用 wechat.accounts.search 按名字查公众号，取返回的 `id`，大多 `gh_` 开头。翻页把 `page.next_cursor` 作为 `cursor` 传回去，一小时内有效。

**阅读、点赞、在看**：wechat_mp.articles.metrics，`url` 传带 `__biz`、`mid`、`idx`、`sn` 的长链接，文章列表给的就是长链接。`metrics.views` 是阅读，`metrics.likes` 是点赞，加 `view=full` 后 `ext.recommends` 是推荐（原“在看”）。

**正文、评论、搜索**：正文用 wechat_mp.articles.get，长链接和 `/s/` 短链接都收；精选评论用 wechat_mp.articles.comments.list；搜一搜用 wechat.posts.search，`query` 传搜索词，可加 `sort` 和 `published_within`。

## 常见问题

**不是自己运营的号，能拿到阅读数吗？** 官方接口不行，它只认本账号或授权号的凭证。DataXAPI 可以，按文章链接取。

**文章被删了，查一次还扣钱吗？** 技术失败不扣费。文章查无请核对链接和公开状态，是否扣费以回执为准。

**要绑自己的微信号吗？** 只有自己抓包要。官方接口要公众号后台的 AppID 和 AppSecret，DataXAPI 只要一把 Key。

**视频号、搜一搜和别的平台呢？** DataXAPI 视频号十几个接口、搜一搜 7 个，和抖音、小红书同一把 Key；8 家在各平台上的对照见[中国社媒数据 API 哪家好](best-chinese-social-media-data-apis.md)。

## 只跟 10 个公众号的新文章，年费看板能省吗？

先列出你在蝉妈妈、千瓜或新榜里实际用的功能。若只要公众号更新清单，先存好 10 个号的原始编号，每个工作日每号调一次 `wechat_mp.accounts.articles.list`。按 22 个工作日算，10 × 22 = 220 次，每次 $0.02，共 $4.4。这是列表调用费，首次找号、补页、读正文和查阅读数另算。

按文章链接去重。周一第一页还没碰到上次保存的文章，就沿 `page.next_cursor` 补到旧记录或末页，别把第一页当成整个周末。这个算法只替代更新清单，不能复现看板的行业排名或估算。单价见 [DataXAPI 价目](https://dataxapi.com/prices.json)。

| 方案 | 适用场景 | 先查清的限制 |
| --- | --- | --- |
| 官方开放平台 | 自营号核对发文 | 逐号确认管理权限，不能代查别人的后台 |
| 自建爬虫或登录型 MCP | 维护已有的内部导出程序 | 登录过期时谁补采周末的缺口？ |
| 年费看板软件 | 团队共用历史榜单和行业分析 | 套餐能否导出逐篇链接？ |
| DataXAPI 按量接口（无需登录目标平台） | 把公开标题、时间和链接写进自有表格 | 自行设定时任务，列表不含逐篇阅读数 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [微信官方文档：获取 access_token](https://developers.weixin.qq.com/doc/service/api/base/api_getaccesstoken.html)
- [微信官方文档：获取已发布的消息列表](https://developers.weixin.qq.com/doc/service/api/public/api_freepublish_batchget.html)
- [微信官方文档：图文阅读数据](https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticlesummary.html)
- 开源项目 WechatSogou（搜狗微信搜索）
- 开源项目 wechat_articles_spider（抓包）
- 红狐价格页
- 红狐企业版
- 红狐公众号接口列表
- 红狐公众号作品列表接口

## 接着看

- [公众号文章能用 API 读取吗？](../answers/is-there-an-api-for-wechat-official-account-articles.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](../answers/how-to-collect-wechat-official-account-data.md)
- [公众号文章页和主页上的每个数据，API 都能取到吗？逐项对照](../answers/wechat-official-account-page-fields.md)
- [公众号历史文章怎么批量导出](../answers/export-wechat-history-articles.md)
- [公众号、视频号 MCP：在 Claude、Cursor 里查微信数据](../answers/wechat-mcp.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/wechat-official-account-data-apis/
