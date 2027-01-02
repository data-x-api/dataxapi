# 公众号数据 API 有哪些？历史文章、全文、阅读数、评论都能取吗

都能。微信官方接口只管自己运营或获授权的公众号，读别人公众号的公开文章可以用第三方接口。用 DataXAPI 取历史目录每页 $0.02，取全文每篇 $0.02，查阅读数每次 $0.02，精选评论和回复分开取。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按评论编号和文章链接取公众号文章一条评论下面的回复：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条 | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 / 次 |
| 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁 | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 / 次 |
| 按名字或关键词找公众号，最像的排前面：原始编号、微信号、名称、头像、主体名称，和第三方数据库的预估活跃粉丝等 | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 / 条，一次最低 $0.06 |
| 按公众号原始编号取它的主体（背后的公司、机构或个人）：名称、类型、登记证照号码、国家或地区、认证状态、种类和日期等 | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.1 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 公众号阅读数接口多少钱？查 100 篇和 1,000 篇各要多少？

DataXAPI [公众号文章互动数据](../apis/wechat_mp/articles/metrics.md)按文章长链接查，一篇一次 $0.02，返回阅读、点赞、分享、收藏和评论数。手里已有有效长链接，每篇查一次，100 篇共 $2，1,000 篇共 $20。不用登录微信，符合条件的新户有 $0.1 试用金，充值 $10 起。

手里只有公众号名称，预算再加查号 $0.02 和目录每页 $0.02。例如查一次号、翻 4 页目录，去重后有 100 篇，各查一次阅读数，共 $2.1。每篇再取一次全文，合计 $4.1。技术故障和超时不扣费，翻页单独计费，以回执为准。

每天收一篇怎么算？2027-01-01 实测按名称查一次账号、列一页目录、取一篇全文、查一次阅读数，各 $0.02，实扣合计 $0.08。保存原始编号后，接下来 29 天如果每天都列一页目录、存一篇新文章、查一次阅读数，首月共 $0.08 + 29 × $0.06 = $1.82。

## 公众号数据 API 有哪些？六种方案怎么选？

拿一篇文章做对比，先分清三个数字。公开链接能查到此刻的阅读次数，公众号后台按天统计阅读人数，广告报表记录投放曝光。三者的统计范围不同。腾讯广告资料核对于 2027-01-01。

| 方案 | 能拿到什么 | 要准备什么 | 怎么收费 | 适合谁 |
| --- | --- | --- | --- | --- |
| **DataXAPI** | [历史目录](../apis/wechat_mp/accounts/articles/list.md)、[全文](../apis/wechat_mp/articles/get.md)、[阅读和点赞](../apis/wechat_mp/articles/metrics.md)、[精选评论](../apis/wechat_mp/articles/comments/list.md)和回复 | 一把 API Key。目录用原始编号，全文用文章链接，阅读数用长链接 | 查号、搜文章、目录和精选评论各 $0.02 一页，全文、阅读数和回复各 $0.02 一次 | 跨账号建文章库、追踪阅读变化的开发者和研究员 |
| 官方开放平台 | 本号已发布的消息，每次 1 至 20 条。图文统计可查阅读人数和分享人数 | 本号有发布或统计权限，代运营另需授权 | 官方文档未列按次价格 | 公众号运营者、获授权的代运营团队 |
| 广告主和品牌方的官方接口 | 腾讯广告按账户、计划或广告出日报，最早可查近 365 天 | 注册开发者并取得账户权限。私有应用和第三方应用各最多申请 20 个 | 广告投放费另计，文档未列报表调用价 | 有投放权限的广告主和代理商 |
| 其他第三方接口 | 按产品提供历史目录、单篇正文或互动数据。核对是否包含精选评论和回复 | 确认支持的文章链接格式、翻页参数和调用凭证 | 看一页目录、一篇文章和一次互动查询是否分别计费 | 已接入外部接口、在核对字段的技术团队 |
| 开源工具 | 把可访问的文章链接整理成正文和本地文件 | 文章链接、运行环境和维护人员 | 按项目许可使用，另算维护和存储开支 | 有本地运行环境的开发者 |
| 会员制数据平台 | 账号分析、行业排行和关键词监测报表 | 会员账号，核对允许查看和导出的范围 | 按会员版本和使用期限收费，导出额度看权益 | 按行业跟踪账号的运营和研究团队 |

## 哪几家能查公众号历史文章、全文、阅读数和评论？

DataXAPI 是我们做的。2027-01-02 按各家公开目录和返回字段核对。“没写”只表示所查文档没有说明。评论数和能读到的留言正文分开看。

| 服务 | 查号和搜文章 | 历史目录和正文 | 阅读数 | 留言内容 |
| --- | --- | --- | --- | --- |
| **DataXAPI** | 搜一搜分两路查 | 按原始编号列目录，按链接取正文 | 长链接逐篇查 | [精选评论](../apis/wechat_mp/articles/comments/list.md)和[回复](../apis/wechat_mp/comments/replies/list.md)分开取 |
| 极媒数据（Xmedi） | 分别搜索或综合搜索 | 历史发文、正文 HTML | 有带阅读数的列表，也可按篇查 | 精选留言和回复 |
| 红狐 RedFox | 关键词查账号和作品 | 按账号列作品，按链接取正文 | 广域库作品列表列出阅读数 | 列表有评论数，留言正文没写 |
| Apify 商店的 Zen Studio 公众号工具 | 按关键词查账号和文章 | 按账号取历史，另取文章详情 | 用文章链接另查 | 评论和回复 |

## 微信搜一搜里的公众号和文章，能用 API 批量拿吗？

能，分两路取。[查号](../apis/wechat/accounts/search.md)按名称找公众号，保存原始编号 `id`。[搜文章](../apis/wechat/posts/search.md)加 `type=article`，按关键词取标题、发布时间、来源账号和文章链接，结果可能来自多个公众号。要一个号的发文记录，拿原始编号查目录。

2027-01-02 实测搜“上海博物馆”，两路第一页分别有 10 个候选账号、38 篇不同文章，都有下一页，共 $0.04。把 Key 放进环境变量 `DATAXAPI_API_KEY`，在终端依次运行下面两条命令。

分别查公众号和文章：

```bash
curl -fsSG "https://api.dataxapi.com/v1/wechat/accounts/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "X-Max-Price: 0.02" \
  --data-urlencode "query=上海博物馆"

curl -fsSG "https://api.dataxapi.com/v1/wechat/posts/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "X-Max-Price: 0.02" \
  --data-urlencode "query=上海博物馆" \
  --data-urlencode "type=article"
```

批量取时，两路分别把返回的 `page.next_cursor` 作为 `cursor` 传给原接口，保留搜索词和筛选条件。`page.has_more` 为 false 就停。账号按原始编号去重，文章按文章编号去重。

## 如何快速获取一个公众号每篇文章的阅读量？

**只看最近 10 篇**，用[公众号文章导出](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)输入号名，免费导出标题、链接、时间和阅读数。批量查历史文章按下面三步做。

**第一步，认准公众号。** 在查号结果里核对名称和原始编号，同名时加 `view=full` 看主体名称 `ext.owner_name`。把确认过的原始编号存为 `ACCOUNT_ID`，以后查同一个号可以复用。

**第二步，列目录。** 用原始编号翻[历史文章列表](../apis/wechat_mp/accounts/articles/list.md)，保存 `id`、`url` 和发布时间，按文章编号去重。目录按推送分页，一次推送可以有多篇，条数不固定。目录里的摘要不能当全文，目录也不带逐篇阅读数。

**第三步，逐篇查数。** 逐条把目录里的长链接存为 `ARTICLE_URL`，保留 `__biz`、`mid`、`idx`、`sn` 四个参数。调用互动接口，把 `data.item.metrics.views` 和 `meta.fetched_at` 写回该文章所在行。要全文再用同一链接取[正文](../apis/wechat_mp/articles/get.md)。

第一条列一页目录，第二条查一篇阅读数：

```bash
curl -fsSG "https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "X-Max-Price: 0.02" \
  --data-urlencode "id=$ACCOUNT_ID"

curl -fsSG "https://api.dataxapi.com/v1/wechat_mp/articles/metrics" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "X-Max-Price: 0.02" \
  --data-urlencode "url=$ARTICLE_URL"
```

2027-01-02 实测同一个号，第一页 67 篇文章都有长链接。若把这一页逐篇查一遍，加上查号和目录，共 69 次，预计 $1.38。本次目录抽查一篇互动，两次请求实扣 $0.04。

## 微信官方接口能查哪些数据？

官方接口面向自己运营或获授权的号，不能凭另一个公众号的名称调出它的后台报表。2027-01-02 核对微信开发文档，图文统计和留言接口要求企业主体已认证并有相应权限，代运营另需公众号授权。自 2025 年 7 月起，微信收回了个人主体、企业主体未认证及不支持认证账号的发布接口权限。

微信已停止维护旧的 `getarticlesummary`。下面两个统计接口一次查一天，数据从 2025-11-01 起提供。建议次日上午 8 点后查前一天的数据，留意 `is_delay`。

| 官方接口 | 能查什么 | 调用时看什么 |
| --- | --- | --- |
| `freepublish/batchget` | 本号已发布的消息列表，含标题、摘要和正文 HTML | 一次 1 至 20 条消息，按 `news_item` 拆出单篇图文 |
| `freepublish/getarticle` | 指定已发布图文的内容 | 用发布记录的 `article_id` |
| `getarticleread` | 某天被阅读的已发表内容及各来源阅读人数 | 看 `read_user`，同一人多次打开不能按多个人算 |
| `getarticletotaldetail` | 指定发表日每篇内容的阅读、分享等明细 | 从发表日起最多统计 30 天 |
| `comment/list` | 本号指定文章的普通留言或精选留言 | 传群发返回的 `msg_data_id`，多图文用从 0 开始的 `index` 选篇 |

## 接第三方接口前，拿一篇文章核对什么？

**读数口径。** 平台显示“10万+”时，若 `approximate` 对阅读数标了 `lower_bound`，写入表格时也要保留下限标记。

**能否追踪变化。** 搜“上海博物馆”后取到一篇元旦延时开放通知，打开文件核到正文 989 个字符。两次查询同一篇文章，按文章编号核对，东八区 2027-01-01 20:32 读到 12,370 次，01-02 01:30 读到 13,051 次。两次相差 681 次，不能解读成新增 681 位读者。

**内容和权限。** 同一链接分别检查正文、精选留言和回复，评论数不能代替留言文本。公开可读不代表取得转载权，使用前核对[用途条款](https://dataxapi.com/zh/acceptable-use/?ref=gh-answers)。

**批量预算。** 先用一个号跑一页，核实去重后有多少篇，再给单次请求设 [X-Max-Price](https://dataxapi.com/zh/docs/billing/?ref=gh-answers)。按[账户限速](https://dataxapi.com/zh/docs/rate-limits/?ref=gh-answers)控制请求，试用每秒 1 次，首次充值后每秒 5 次。

## 按要办的事怎么选？

**运营自己的号**，用微信发布接口取文章，用图文统计看阅读人数和渠道。

**跟踪多个公开号**，用 DataXAPI 存原始编号，每天翻到上次保存的文章就停。只给新增文章补全文，在发布后 24 小时和 72 小时分别查阅读数。

**做一次性归档**，可用[整号导出脚本](export-wechat-history-articles.md)。2026-12-23 实跑 3 页目录、31 篇全文共 $0.68，每篇再查一次阅读数，预计合计 $1.3。

**在 Claude Code 里读公众号、小红书和抖音**，按 [MCP 接入说明](https://dataxapi.com/zh/mcp/?ref=gh-answers)装好命令行工具、设好 Key，运行 `dataxapi setup --client claude-code` 并重启。同一把 Key 各搜一页文章、笔记和视频，合计 $0.06。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2027-01-02。

- [微信公众平台 · 已发布消息列表](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget)
- [微信公众平台 · 发布能力及权限](https://developers.weixin.qq.com/doc/subscription/guide/product/publish.html)
- [微信公众平台 · 获取已发布图文信息](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle)
- [微信公众平台 · 发表内容每日阅读数据](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread)
- [微信公众平台 · 发表内容发表详细数据](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotaldetail)
- [微信公众平台 · 图文群发每日数据的维护公告](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticlesummary)
- [微信公众平台 · 指定文章的评论数据](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment)
- [腾讯广告 · 应用类型和账户授权（2027-01-01 核对）](https://developers.e.qq.com/docs/start)
- [腾讯广告 · 获取日报表（2027-01-01 核对）](https://developers.e.qq.com/docs/api/insights/ad_insights/daily_reports_get)
- 极媒数据 · 微信公众号接口目录
- 红狐 · 公众号接口目录
- 红狐 · 广域库公众号作品列表
- 红狐 · 按作品链接取正文
- Apify · Zen Studio 公众号工具说明

## 接着看

- [公众号文章页和主页上的每个数据，API 都能取到吗？逐项对照](wechat-official-account-page-fields.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-data-apis/
