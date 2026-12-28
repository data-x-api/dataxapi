# SocialCrawl 替代：抖音、小红书、公众号数据

自己写抖音、小红书爬虫要维护登录、反爬和解析，数据接口带一把 Key 就能调。SocialCrawl 抖音、小红书每返回一行收 5 积分，没有微信；要公众号、视频号、搜一搜和更深的抖音小红书数据，选 DataXAPI。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-10-29，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## SocialCrawl 和 DataXAPI 对照

SocialCrawl 按积分计费，积分包用英镑买：Starter £15 买 2,500 积分，折合每积分 £0.006；Pro £299 买 150,000 积分，每积分约 £0.002。下表的英镑数是按这两档算的。

| 项目 | SocialCrawl | DataXAPI |
| --- | --- | --- |
| 抖音搜索 20 条 | 每返回 1 行 5 积分，20 行 100 积分：Starter 合 £0.60，Pro 约 £0.20；每次不超过 25 行 | $0.02 一页 |
| 抖音播放数 | 返回 null，文档说抖音不在站外公开播放数 | douyin.videos.metrics 按视频取播放和点赞，$0.002 一次 |
| 小红书搜索 20 条 | 每返回 1 行 5 积分，20 行 100 积分 | $0.02 一页 |
| 微信 | 公众号、视频号、搜一搜对方页面没有列出（2026-10-29） | 公众号文章列表、正文、阅读数、评论；视频号作品和评论；搜一搜 |
| 其他中文平台 | B 站、微博、知乎对方页面没有列出（2026-10-29）；清单里只有 `kwai` | 快手、B 站、微博、知乎 |
| 数据时效 | 有缓存：资料约 15 分钟、帖子约 10 分钟、评论约 5 分钟、搜索约 2 分钟 | 调用时现取，每个返回带 `meta.fetched_at` |
| 付款 | 只见英镑 | 美元余额，$10 起充；支付宝按人民币付，或用银行卡；注册送 $0.1；余额不过期 |
| MCP | 只能本地 `npx socialcrawl-mcp`，Key 放环境变量 `SOCIALCRAWL_API_KEY`；没有远程地址；OAuth 对方页面没有列出（2026-10-29） | 远程地址 `https://api.dataxapi.com/mcp`，`Authorization: Bearer <key>` 或 OAuth |

## DataXAPI 有什么不同

**微信全系**：公众号的文章列表、正文、阅读数和精选评论，视频号的作品、合集和评论，搜一搜的文章和视频。**抖音小红书更深**：除了搜索、资料和评论，还有抖音播放数、抖音星图和巨量算数、小红书评论回复、小红书蒲公英。

调用时现取，每个返回带 `meta.fetched_at`。远程 MCP 地址，ChatGPT 和 Claude 的连接器用 OAuth 登录，不用装本地包。中文和英文页面，支付宝按人民币付或银行卡付，美元余额。

## 什么时候用 DataXAPI

做中国市场、要公众号视频号搜一搜、要 B 站微博知乎、要抖音播放数和小红书评论回复、要在 ChatGPT 或 Claude 里直接连、用支付宝付：DataXAPI。

## 怎么换过来

**抖音**：搜索换成 douyin.videos.search（`query`，可加 `sort`、`published_within`）；资料换成 douyin.users.get，作品列表换成 douyin.users.videos.list，两者都收 `id`（`MS4w` 开头的 sec_uid）或 `url`；单个视频换成 douyin.videos.get；评论换成 douyin.videos.comments.list，评论回复换成 douyin.comments.replies.list（`id` 是评论编号，`post_id` 是视频编号）；搜用户换成 douyin.users.search；热搜换成 douyin.trends.list。

**小红书**：搜索换成 xiaohongshu.notes.search，资料换成 xiaohongshu.users.get，作品列表换成 xiaohongshu.users.notes.list，笔记详情换成 xiaohongshu.notes.get，评论换成 xiaohongshu.notes.comments.list。

**通用**：Key 放在 `Authorization: Bearer <key>`；列表在 `data.items`；翻页把 `page.next_cursor` 作为 `cursor` 传回去，一小时内有效。

## 常见问题

**SocialCrawl 能取公众号文章吗？** 它的平台清单里没有微信、公众号、视频号和搜一搜（2026-10-29）。DataXAPI 用 wechat_mp.accounts.articles.list 按原始编号取文章列表，一页 $0.02。

**为什么 SocialCrawl 的抖音播放数是 null？** 它的文档说抖音不在站外公开播放数。DataXAPI 的 douyin.videos.metrics 按视频编号返回播放和点赞。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频播放量，$0.002 / 次
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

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

- SocialCrawl 价格页
- SocialCrawl 的 llms.txt
- SocialCrawl 的 llms-full.txt
- SocialCrawl 抖音平台页
- SocialCrawl 抖音接口文件
- SocialCrawl 小红书接口文件
- SocialCrawl MCP 页
- SocialCrawl 站点地图（韩文页）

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

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/socialcrawl-alternative/
