# 社媒数据 API 怎么选：失败扣不扣费、MCP 和中国平台

自己写爬虫要维护登录、反爬和解析，数据接口带一把 Key 就能调。挑接口先比 4 件事：调用失败扣不扣钱、有没有 MCP 和给 AI 读的文件、抖音小红书微信覆盖多深、用什么币付。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-10-29，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 先比这四件事

**调用失败扣不扣钱**：超时、服务出错、对象已删除。多数服务写明失败不扣，但“失败”怎么算各家不同：有的按 HTTP 状态码，有的把超时和查不到也算进去。

**MCP 和给 AI 读的文件**：远程地址还是本地安装；用 OAuth 登录还是填 Key；Key 放在请求头还是 URL 里。`llms.txt`、`openapi.json` 这类文件决定 AI 能不能自己读懂接口。

**中国平台**：抖音和小红书多数服务都有，差在评论、回复、播放数这些深一层的数据。微信的差别大：公众号文章列表、阅读数、正文、评论，视频号作品，搜一搜，各家只做了其中一部分。还要看数据是调用时现取还是隔天更新。

**付款和币种**：美元、英镑还是人民币；能不能用支付宝；起充多少；余额过不过期。

## 几个选项对照

表里不排名次。写“对方页面没有列出”的格子，是对方页面没有写，不等于没有。

| 选项 | MCP 和给 AI 读的文件 | 抖音、小红书、微信 | 付款 |
| --- | --- | --- | --- |
| SocialCrawl | 只能本地 `npx socialcrawl-mcp`，Key 放环境变量；`llms.txt`、`llms-full.txt`、每个平台一份 `llms` 文件 | 抖音、小红书；微信对方页面没有列出（2026-10-29） | 只见英镑；注册送 100 积分；积分不过期 |
| 红狐 RedFox | 每个平台一个远程 MCP，请求头 `REDFOX_API_KEY`；OAuth 对方页面没有列出（2026-10-29）；`llms.txt` 返回 404（2026-10-29） | 抖音、小红书、公众号、视频号；公开接口多标 T+1，隔天更新 | 人民币，¥100 起充 |
| Bright Data | 托管地址把 Token 放在 URL 里，或本地 `npx` | 对方页面没有列出（2026-10-29） | 美元 |
| DataXAPI | 一个远程地址，`Authorization: Bearer` 加 Key 或 OAuth；`llms.txt`、`llms-full.txt`、每页的 `.md` 版本、`openapi.json`、`prices.json` | 抖音、小红书；公众号文章列表、正文、阅读数、评论，视频号作品和评论，搜一搜 | 美元余额，$10 起充；支付宝按人民币付，或用银行卡；注册送 $0.1；余额不过期 |

## DataXAPI 有什么不同

**星图和蒲公英**：星图 11 个接口，从找达人到报价、粉丝画像、转化能力和数据表现；蒲公英 7 个接口，从找博主到粉丝画像、数据表现和关键词指数。小红书和 TikTok Shop 的商品评价也有，都在同一把 Key 下。

**和 Qovia 比**：Qovia 新账户只有 50 次试用，DataXAPI 送 $0.1 试用金，查公众号文章正文每次 $0.02，够调 5 次。Qovia 用银行卡或支付宝付款要另付 4.4% + $0.3 手续费，USDT 另付 2% + $0.3；DataXAPI 充多少到账多少。它的微信接口只有公众号搜号、文章列表、阅读数和视频号搜索 4 个，公众号正文和评论、视频号作品和搜一搜都没有列出。它的 MCP 文档写着 Claude Desktop 要靠 `mcp-remote` 和 Node.js 桥接，也没有列出 ChatGPT 的 OAuth 连接（2026-11-03）。

**微信覆盖**：公众号的文章列表、正文、阅读数和精选评论，视频号的作品和评论，搜一搜的文章和视频，都在同一把 Key 下。按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`。

**MCP**：一个远程地址 `https://api.dataxapi.com/mcp` 接所有平台；能填请求头的客户端用 `Authorization: Bearer <key>`，ChatGPT 和 Claude 的连接器用 OAuth 登录，不用填 Key。页面有中文和英文，`llms.txt`、`openapi.json`、`prices.json` 都公开。

## 什么时候用 DataXAPI

要公众号的阅读数、正文和评论，要视频号作品和搜一搜，要调用当下的数字，要在 ChatGPT 或 Claude 里用 OAuth 直接连，用支付宝或美元小额起充：DataXAPI。主要看 TikTok、Instagram、YouTube、X、Reddit 这些海外平台的，八个平台各能拿什么、每 1,000 条多少钱，在[海外社媒数据接口怎么选](../answers/overseas-social-media-data-api-how-to-choose.md)里。

## 怎么在 DataXAPI 上试

**抖音**：搜视频用 douyin.videos.search（`query`，可加 `sort`、`published_within`）；评论用 douyin.videos.comments.list（`id` 传视频编号），一页 $0.002。**小红书**：搜笔记用 xiaohongshu.notes.search（`query`、`sort`）。

**公众号**：文章列表用 wechat_mp.accounts.articles.list（`id` 传 `gh_` 开头的原始编号），阅读数另调 wechat_mp.articles.metrics（`url` 传长链接），一篇 $0.02。Key 放在 `Authorization: Bearer <key>`；翻页把 `page.next_cursor` 作为 `cursor` 传回去，一小时内有效。

## 试用时顺手验这几样

**字段全不全**：拿你最常用的一个对象调一次，加 `view=full` 看全部字段；这个接口给不了的字段列在 `meta.unavailable`。

**数据多新**：看返回里的 `meta.fetched_at`，和平台上此刻的数对一下。

**翻页**：把 `page.next_cursor` 作为 `cursor` 传回去，确认第二页接得上、没有重复。

**速度**：按每秒 1 次连发一小批，看响应头 `X-RateLimit-Remaining` 怎么变；充值后是每秒 5 次，量大可以再提。

**花费**：调用前看接口页上的价格，或在请求头带 `X-Max-Price`；每次返回的 `meta.billing.amount` 是这次扣的钱。

## 常见问题

**哪些能取公众号阅读数？** DataXAPI 用 wechat_mp.articles.metrics 按篇取，是调用当下的数；红狐的公开接口标 T+1。

**QPS 多少、量大怎么办？** DataXAPI 按账户算：免费试用每秒 1 次，充值后每秒 5 次；量大或企业客户可以提得更高，也可以定制接口。

**哪些能在 ChatGPT 里用 OAuth 连？** DataXAPI 可以，不用填 Key。Qovia 的 MCP 页写着 Claude Desktop 要用 `mcp-remote` 加 Key 桥接。

## 小团队低预算做舆情监测，四类方案怎么选？

只做品牌日报，可先把预算算到页。一个品牌词每天查抖音和小红书各一页，30 天共 60 次，搜索费为 $1.2。按平台和作品编号去重，只对要复核的作品另取评论。命中条数只代表样本，不能当全网声量。按 [DataXAPI 价目](https://dataxapi.com/prices.json) 核算，翻页另计。

| 方案 | 适用场景 | 先查清的限制 |
| --- | --- | --- |
| 官方开放平台 | 看自营内容收到的反馈 | 确认授权是否覆盖站内关键词搜索 |
| 自建爬虫或登录型 MCP | 团队能维护自定义采集规则 | 算上值守、修解析和补采工时 |
| 年费看板软件 | 多人值班，需要现成预警和报表 | 核对词数、席位和可导出范围 |
| DataXAPI 按量接口（无需登录目标平台） | 按天把少量关键词的公开结果送进表格 | 自行设置提醒规则，评论和详情分开计费 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

- Qovia MCP 文档
- SocialCrawl 价格页
- SocialCrawl 的 llms.txt
- SocialCrawl 抖音平台页
- SocialCrawl MCP 页
- 红狐价格页
- 红狐 MCP 页
- 红狐接口平台列表
- 红狐的 llms.txt（返回 404）
- Bright Data MCP（GitHub）
- Apify MCP（GitHub）
- Apify 价格页
- Apify 商店的计费方式

## 接着看

- [DataXAPI 和阿里的 DataX 是一回事吗](../answers/dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](../answers/deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](../answers/doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](../answers/is-dataxapi-reliable.md)
- [用数据接口会封我的小红书、抖音账号吗](../answers/will-data-api-get-my-account-banned.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/social-media-data-apis/
