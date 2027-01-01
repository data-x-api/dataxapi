# 读数据的社媒 MCP 怎么选

自己写爬虫要维护登录、反爬和解析，读数据的 MCP 让 AI 客户端直接调现成的接口。先分清读数据和发帖，再看要不要登录你的平台账号、怎么鉴权、有哪些中文平台、能接哪些客户端。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-10-29，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 读数据和发帖是两类

社媒 MCP 大致分两类。发帖类替你在自己的账号上发内容、排期，要你账号的写权限。读数据类去取公开的帖子、账号、评论。

只要读数据，就不必给出写权限。

读数据的 MCP 又分两种：用你自己的平台账号登录去读，开源项目多是这样，风险落在你的账号上；或者由服务方去取，你只拿它的一把 Key。

## 几个选项对照

表里不排名次，顺序是先开源、再通用服务、再中文平台的服务。没写的格子是对方页面没有列出，不等于没有。

| 选项 | 登录你的平台账号 | 鉴权 | 中文平台 | 页面点名的客户端 |
| --- | --- | --- | --- | --- |
| xiaohongshu-mcp（开源） | 要，小红书账号登录后保存 cookies | 本地登录态 | 小红书 | Claude Code、Cursor、Cline、VSCode、Gemini CLI、OpenClaw、Cherry Studio 等 |
| yzfly/douyin-mcp-server（开源，已归档） | 不要 | 提取文案要硅基流动或阿里云百炼的 Key | 抖音 | 本页没有核对 |
| Bright Data MCP | 不要 | 托管地址把 Token 放在 URL 里，或本地 `npx`；OAuth 对方页面没有列出（2026-10-29） | 对方页面没有列出（2026-10-29） | Claude Desktop、Claude Code、Cursor 等 |
| SocialCrawl MCP | 不要 | 只能本地 `npx socialcrawl-mcp`，Key 放环境变量；OAuth 对方页面没有列出（2026-10-29） | 抖音、小红书 | Claude Code、Claude Desktop、Cursor、Windsurf、Codex、OpenClaw |
| 红狐 RedFox MCP | 不要 | 每个平台一个远程地址，请求头 `REDFOX_API_KEY`；也有 npm 本地包；OAuth 对方页面没有列出（2026-10-29） | 抖音、小红书、公众号、视频号、快手、B 站、今日头条 | Codex、Workbuddy、Claude |
| DataXAPI | 不要 | 一个远程地址，`Authorization: Bearer` 加 Key，或 OAuth | 抖音、小红书、公众号、视频号、搜一搜、快手、B 站、微博、知乎 | Claude Code、Cursor、Codex、ChatGPT、Claude、Cherry Studio、n8n |

## DataXAPI 有什么不同

**星图和蒲公英**：星图 11 个接口，从找达人到报价、粉丝画像、转化能力和数据表现；蒲公英 7 个接口，从找博主到粉丝画像、数据表现和关键词指数。小红书和 TikTok Shop 的商品评价也有，都在同一把 Key 下。

**和 Qovia 比**：Qovia 新账户只有 50 次试用，DataXAPI 送 $0.1 试用金，查公众号文章正文每次 $0.02，够调 5 次。Qovia 用银行卡或支付宝付款要另付 4.4% + $0.3 手续费，USDT 另付 2% + $0.3；DataXAPI 充多少到账多少。它的微信接口只有公众号搜号、文章列表、阅读数和视频号搜索 4 个，公众号正文和评论、视频号作品和搜一搜都没有列出。它的 MCP 文档写着 Claude Desktop 要靠 `mcp-remote` 和 Node.js 桥接，也没有列出 ChatGPT 的 OAuth 连接（2026-11-03）。

只读数据，不发帖，不用你的平台账号或 Cookie。一个远程地址 `https://api.dataxapi.com/mcp` 接所有平台；能填请求头的客户端用 `Authorization: Bearer <key>`，ChatGPT 和 Claude 的连接器用 OAuth 登录，不用填 Key。

按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`。通过 MCP 调用和直接调 API 一样，按接口标价从余额扣。调用失败、超时不扣费。

## 什么时候用 DataXAPI

不想动自己的账号、要调用当下的数据、中文平台里要公众号、视频号、搜一搜，又要在一个地址里接 ChatGPT、Claude 和编程工具：DataXAPI。

## 怎么接上 DataXAPI

Claude Code、Cursor、Codex 用 `dataxapi setup` 写好配置；Cherry Studio、n8n 在客户端里填地址和 `Authorization` 请求头；ChatGPT 和 Claude 添加连接器时只填地址，按提示用 OAuth 登录。

从 xiaohongshu-mcp 换过来，读的那部分对应这些接口：搜索笔记用 xiaohongshu.notes.search（`query`、`sort`），笔记详情用 xiaohongshu.notes.get（`id` 或 `url`），评论用 xiaohongshu.notes.comments.list，博主资料用 xiaohongshu.users.get。

## 常见问题

**用自己小红书账号登录的 MCP 会被封号吗？** 没有公开的统计。xiaohongshu-mcp 的说明写着同一个账号不能在多个网页端登录，否则会被踢出登录。用不用自己的账号，决定了风险落在谁身上。

**哪些能在 ChatGPT 里用？** DataXAPI 可以：ChatGPT 和 Claude 的连接器用 OAuth 登录，不用填 Key。其余多数几家的页面没有列出 OAuth（2026-10-29）。

**MCP 能取抖音评论吗？** 要看服务有没有这个接口。DataXAPI 用 douyin.videos.comments.list 一页 $0.002；已归档的 douyin-mcp-server 只解析链接和提取文案，对方页面没有列出评论工具（2026-10-29）。

## 小红书 MCP 登录老是失效，四类方案怎么选？

先分清哪一层要登录。客户端连不上 DataXAPI，先核对 MCP 地址和授权。能列工具，再用同一连接的 `account` 核授权，不显示余额。若原工具要求扫码登录小红书，换一把 API Key 无法续上原会话。只查公开笔记可看 [WorkBuddy 接入步骤](../integrations/workbuddy.md)。

| 方案 | 适用场景 | 先查清的限制 |
| --- | --- | --- |
| 官方开放平台 | 运营自己的账号 | 先核应用获批的权限和有效期 |
| 自建爬虫或登录型 MCP | 已有获授权的本地流程，有人维护 | 无人值守时能否及时重新登录？ |
| 年费看板软件 | 直接看选题排行 | 网页账号能看不代表有 MCP 调用权 |
| DataXAPI 按量接口（无需登录目标平台） | 让助手按词查公开笔记和评论 | 仍需 DataXAPI 授权，读不到私人草稿 |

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- eden.so 博客：社媒 MCP 分类
- mysocial.io 博客：社媒 MCP 分类
- Sociona MCP 说明（权限划分）
- xiaohongshu-mcp（GitHub）
- yzfly/douyin-mcp-server（GitHub）
- Bright Data MCP（GitHub）
- Apify MCP（GitHub）
- Apify 价格页
- SocialCrawl MCP 页
- SocialCrawl 价格页
- SocialCrawl 的 llms.txt
- AIsa 的 llms.txt
- AIsa 价格
- AIsa 社媒数据页
- 红狐 MCP 页
- 红狐价格页
- 红狐接口平台列表
- Qovia MCP 文档

## 接着看

- [小红书爬虫总被封，自己维护和按次调用各要花多少](../answers/xiaohongshu-scraper-blocked-cost.md)
- [BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据](../answers/bettafish-data-source.md)
- [扣子怎么接小红书数据](../answers/xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](../answers/xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](../answers/xiaohongshu-mcp-300011.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/social-media-data-mcp-servers/
