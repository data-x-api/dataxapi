# 小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选

要读别人的公开笔记和评论，得用第三方接口或者自己爬，小红书官方接口只给店铺订单、自己的投放数据和授权用户的基础资料。用 DataXAPI 搜笔记、取一级评论各 $0.02 一页，回复另按页取，一把 Key 就能调，不用小红书账号或 Cookie。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 小红书有哪几套官方接口？和自己爬怎么比？

2027-01-02 核对。先分清授权范围。登录、店铺、投放是三套权限，拿到其中一套，都不能按关键词搜全站公开笔记和评论。

| 方案 | 能拿到什么 | 要准备什么 | 怎么算钱 |
| --- | --- | --- | --- |
| **DataXAPI** | [笔记搜索](../apis/xiaohongshu/notes/search.md)、[一级评论](../apis/xiaohongshu/notes/comments/list.md)、[楼中楼回复](../apis/xiaohongshu/comments/replies/list.md) | 搜索用关键词，取评论用笔记编号，展开回复再给评论编号 | 各 $0.02 一页，翻页单独计费，$10 起充 |
| 账号登录授权 | 授权用户的昵称、头像等，读取用户笔记仍在内测 | 应用审核通常 1 至 3 个工作日，用户同意授权，内测另批 | 文档没写按次价 |
| 电商开放平台 | 店铺商品、订单、库存、物流，目录没列笔记搜索和评论 | 商家自研只限自有、正常经营的非个人、非个体工商户店铺 | 文档没写按次价 |
| 聚光和蒲公英 | 聚光看广告消耗和投放报表，蒲公英看合作报价和投后数据 | 聚光须通过投放资质审核并首充，无日消耗门槛。创建蒲公英应用要求品牌账号近一年在蒲公英累计消耗达 500 万元 | 投放与合作另计，500 万元是历史消耗要求 |
| 其他第三方接口 | 各家支持的搜索、评论和博主数据见下表 | 核对调用凭证、翻页方式和返回样例 | 分清按页、按条还是包月 |
| 自己爬 / 开源爬虫 | 能访问的笔记和评论 | 自己准备账号或 Cookie，处理签名、代理和维护。触发限制，受影响的是自己的账号 | 算机器、存储和维护工时 |
| 会员制数据平台 | 榜单、达人筛选、投放分析 | 核对导出权限。[千瓜](https://dataxapi.com/zh/answers/chanmama-qiangua-newrank-api/?ref=gh-answers)首页未见公开 API 入口 | 看期限和导出额度 |

## 哪几家能取评论和蒲公英博主数据？

DataXAPI 是我们做的。下表只对照 2027-01-02 查到的公开目录。“没写”指该页未说明，不能据此认定不支持。

| 服务 | 笔记搜索 | 评论 | 蒲公英博主 | 时效说明 |
| --- | --- | --- | --- | --- |
| **DataXAPI** | 关键词搜索 | 一级评论和回复分别翻页 | 博主搜索、详情、粉丝画像和 [CPM 趋势](../apis/xiaohongshu/pgy/creators/costs/history.md) | 返回取数时间 `meta.fetched_at` |
| SocQ | 有 | 一级评论和回复 | 没写 | 没写 |
| 红狐 RedFox | 优质库 | 一级评论先交任务，再查结果 | 没写 | 搜索标 T+1，评论结果 24 小时后可见 |
| SocialCrawl | 有 | 笔记评论，回复没写 | 没写 | 没写 |
| 极媒数据（Xmedi） | 有 | 一级和二级评论 | 博主搜索、详情、粉丝画像等 | 没写 |
| Apify 商店 | 有搜索工具 | 有评论工具 | 没写 | 看具体工具 |

## 接第三方接口前核对哪几件事？

**稳定性和时效**　先看[公开状态页](https://dataxapi.com/zh/status/?ref=gh-answers)，再用同一批笔记分时段复测，按每次返回的 `meta.fetched_at` 核对取数时间。

**商用**　按[用途条款](https://dataxapi.com/zh/acceptable-use/?ref=gh-answers)，有相应权利、用途合法时可做品牌分析或开发应用，取到内容不代表取得再分发权。

**扣费**　失败不扣费，可用 [X-Max-Price](https://dataxapi.com/zh/docs/billing/?ref=gh-answers) 给单次调用封顶，超过上限会在执行前被拒。

**账号**　接[小红书接口](../apis/xiaohongshu.md)只传 DataXAPI Key 和查询参数，无需提供小红书账号或 Cookie。

**并发和限速**　[按账户限制每秒请求数](https://dataxapi.com/zh/docs/rate-limits/?ref=gh-answers)，试用每秒 1 次，首次充值后每秒 5 次，还可以申请提高。

**发票和对公**　充值后可申请 PDF 收据或发票，对公付款和开票范围见[采购说明](https://dataxapi.com/zh/trust/?ref=gh-answers)。

## 搜一个词能拿到什么？每 1,000 条多少钱？

2027-01-01 搜“瑞幸咖啡”，限定最近一周、按最新发布排序，第一页 20 篇不同笔记，含编号、原链、标题、正文、作者、发布时间和互动数。另取一篇笔记，第一页有 15 条一级评论，含评论编号、所属笔记编号、内容、时间、点赞数和回复数。

按[每页 $0.02](https://dataxapi.com/zh/pricing/?ref=gh-answers) 估算，搜 1,000 条笔记按每页 20 条算，50 页约 $1.00。取 1,000 条一级评论按每页 15 条算，向上取整到 67 页约 $1.34。没算去重和楼中楼，实际按页结算。

[2026-11-27 至 12-23 的实跑记录](https://dataxapi.com/zh/answers/mediacrawler-alternative/?ref=gh-answers)里，搜了 1,100 多个不同的词，2,199 次搜索返回 37,551 条笔记，每页中位数 19 条。另取单篇笔记 650 次、评论 267 页。

每天搜一页，选 5 篇各取一页评论，30 天共 180 页，花 $3.6。只搜一页再取一页评论，30 天是 $1.2。

## 按你要办的事怎么选？

**接小红书登录**　申请账号开放平台的基础资料权限，让用户授权。

**管店铺订单**　接电商开放平台，用店铺授权查订单、库存和物流。

**看自己的投放**　广告计划看聚光报表，达人合作看蒲公英投后数据。

**把公开笔记和评论接进程序或 AI**　用 DataXAPI 笔记搜索返回的 `id` 取一级评论，按 `page.next_cursor` 翻页，用 `post_id` 对回笔记。

同一把 Key 搜[抖音视频](../apis/douyin/videos/search.md)能拿文案和互动数，搜[公众号文章](../apis/wechat/posts/search.md)加 `type=article` 能拿标题和原链。和小红书笔记各搜一页，各 $0.02，共 $0.06。

用 [Claude Code 接 MCP](https://dataxapi.com/zh/mcp/?ref=gh-answers) 时，先在 Node.js 20 或更高版本运行 `npm install -g dataxapi`，设置 `DATAXAPI_API_KEY`，再运行 `dataxapi setup --client claude-code` 并重启客户端。

**只做一次性学习**　用搜索页的返回样例练解析和去重，MediaCrawler 已在 2026 年 12 月停更，仓库已归档，作者已删除代码。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2027-01-02。

- [小红书开放平台 · 授权范围](https://openaccount.xiaohongshu.com/docs/scope)
- [小红书开放平台 · 审核时间与调用频率](https://openaccount.xiaohongshu.com/docs/faq)
- [小红书商业开放平台 · 聚光接入及蒲公英应用创建条件](https://ad-market.xiaohongshu.com/docs-center?bizType=943&articleId=4437)
- [小红书商业开放平台 · 报表与投后数据](https://ad-market.xiaohongshu.com/)
- [小红书电商开放平台 · 接口目录](https://open.xiaohongshu.com/document/api)
- [小红书电商开放平台 · 开发者角色](https://open.xiaohongshu.com/document/developer/file/103)
- MediaCrawler 原作者停更及删码公告
- SocQ · Rednote 接口清单
- 红狐 · 小红书接口目录
- SocialCrawl · 小红书接口清单
- 极媒数据 · 小红书目录
- Apify 商店 · 小红书工具
- 千瓜数据 · 公开首页

## 接着看

- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- [小红书数据怎么导出？](export-xiaohongshu-data.md)
- [小红书数据怎么采集？官方后台、插件、爬虫、数据接口怎么选](how-to-collect-xiaohongshu-data.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/best-xiaohongshu-data-api/
