# 有没有能让 Claude 查小红书、抖音、公众号的 MCP？

有。DataXAPI 的 MCP 服务用一把 Key 读小红书、抖音、公众号、视频号、B站、快手、微博、知乎的公开数据，共 500 多个接口，在 Claude、Cursor、ChatGPT 里直接用一句话查，不用你的平台账号和 Cookie。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |
| 取知乎热榜：上榜的问题、名次、热度（约数）、回答数、关注数、提问时间、摘要和配图 | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 / 次 |
| 取 B 站当前的热搜词榜，最多 50 个词，带名次、热度和榜单上显示的那句话 | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 给 AI Agent 用的社媒数据 MCP 有哪些？

让 AI 读三个平台，先分清你手里有什么。只有关键词，选能跨平台搜索的托管 MCP，DataXAPI 一个地址就能搜三家，三个平台各一页共 $0.06。有现成链接，先看单篇读取工具能不能给你正文。要用自己的账号发帖，另看需要登录的本地工具，分开授予读写权限。

| MCP 或工具 | 能读什么 | 怎么接、用谁的账号 | 预算和限制 |
| --- | --- | --- | --- |
| DataXAPI 托管 MCP | 搜公开笔记、视频和文章，按链接取评论或全文。只读，不能发帖、点赞或评论 | 一个地址，用 DataXAPI 授权或 Key，免平台账号和 Cookie | 三种搜索各 $0.02 一页，试用金 $0.1，充值 $10 起 |
| 红狐 RedFox MCP | 抖音、小红书、公众号各列了搜索和详情工具 | 选平台和 Key，按平台配置 HTTP 地址 | 接入页按平台列工具，单次价格另查 |
| Apify MCP | 先搜 Actor，再用选中的 Actor 取数 | 可连远程服务，用平台授权 | 输入、输出和费用要逐个 Actor 核对 |
| 自部署 xiaohongshu-mcp | 搜笔记、看详情和评论，也能发布笔记 | 扫码登录自己的小红书，网页端重复登录可能挤掉连接 | 自备运行环境，发布和评论会记在登录的账号上 |
| 单链接工具 douyin-mcp-server | 给一条抖音分享链接，解析视频、提取语音文案 | 本地运行，转写需另配服务 | 仓库已归档，需自行维护。不能把单条解析当关键词搜索 |
| 公众号专用 wechat-mcp-no-login | 查号、目录、全文、阅读数、精选评论和文章搜索 | 本机用 uvx 启动，使用 DataXAPI Key，免微信扫码 | 7 个工具，按接口每次 $0.02，限公众号 |
| Playwright MCP | 让 Agent 打开网页、点搜索框、读页面上可见的结果 | 自己管理浏览器和授权，页面看不到的字段不能直接读 | 网页改版要重验操作，另算机器和模型用量 |

## Claude 网页版和 Claude Code 怎么选？能接本机服务吗？

**Claude 网页版**的自定义连接器从云端访问服务器，填自己电脑上的 `localhost` 连不上。要在网页里查三个平台的公开内容，填远程 HTTPS 地址，在浏览器里完成授权。

**Claude Code** 能同时接远程服务和本机程序。单篇链接解析、浏览器操作和多平台检索可以分给不同工具。只做调研时，关掉发帖和评论等写入权限。账号过期、平台限制和页面改版要分别排查。

**自己写 Agent**，任务固定可以直接调 HTTP 接口，按关键词分别[搜小红书笔记](../apis/xiaohongshu/notes/search.md)、[搜抖音视频](../apis/douyin/videos/search.md)、[搜公众号文章](../apis/wechat/posts/search.md)。任务随提问变化，就让模型用 MCP 先发现工具、再看参数、最后执行。

## 查自己账号和读别人公开内容，用同一条路吗？

官方授权按账号和权限划范围。小红书 `basic_info` 返回登录用户的昵称、头像，`read_notes` 仍在内测。抖音 `video.list` 要申请权限并取得用户授权，列的是授权账号的视频。微信 `freepublish/batchget` 列本号成功发布的消息。三者都不能直接替你跨平台搜“露营装备”。

跟踪别人公开发布的内容，先用搜索找原链，再按链接读详情。拿公众号来说，搜一个词、翻某个号的目录和读一篇全文是三个动作。只知道号名就先查号，别把关键词搜索结果当成全部历史。

## Claude Code 怎么接？怎么确认已经连上？

在启动 Claude Code 的终端设好环境变量 `DATAXAPI_API_KEY`。下面两行在项目目录运行，保留单引号，配置里只存变量名。2027-01-02 新建配置实测，第二条命令显示 `Connected`。

用 Claude 网页版，在连接器里添加 `https://api.dataxapi.com/mcp`，登录 DataXAPI 授权。Cursor 等支持远程 MCP 的客户端，也可以直接填地址 `https://api.dataxapi.com/mcp`，请求头带 `Authorization: Bearer <key>`。见[各客户端配置](https://dataxapi.com/zh/mcp/?ref=gh-answers)。

在 macOS 或 Linux 配置并检查连接：

```bash
claude mcp add --transport http dataxapi https://api.dataxapi.com/mcp --header 'Authorization: Bearer ${DATAXAPI_API_KEY}'
claude mcp get dataxapi
```

在该目录启动 Claude Code，输入 `/mcp` 查看连接。可以先让它只用 `find` 和 `describe` 报价，确认后再取数。

## 怎么让 Agent 同时搜三个平台，拿到原文链接？

把这句发给 Agent：“用 DataXAPI 搜最近一周的露营装备，小红书和抖音按最新排，微信只搜公众号文章。每个平台只取第一页，单次 `max_price` 设为 `0.02`。按平台列出标题、原链、实际条数和扣费，先别翻页。”

2027-01-01 我们通过 MCP 逐个平台调用，三页的第一条都有 `title` 和 `url`。条数是这次返回的结果，每页数量会变。

| 平台 | 调用的接口 | 这次返回 | 实扣 |
| --- | --- | --- | --- |
| 小红书 | `xiaohongshu.notes.search` | 20 篇笔记 | $0.02 |
| 抖音 | `douyin.videos.search` | 7 条视频 | $0.02 |
| 公众号 | `wechat.posts.search`，`type=article` | 15 篇文章 | $0.02 |

## 搜到标题后，Claude Code 怎么取小红书正文和公众号全文？

**小红书**，把搜索结果的笔记编号交给 `xiaohongshu.notes.get` 取[正文和互动数](../apis/xiaohongshu/notes/get.md)，每篇 $0.02。再用同一编号读一页一级评论，另计 $0.02。

**公众号**，有文章链接就用 `wechat_mp.articles.get` 读[全文](../apis/wechat_mp/articles/get.md)，每篇 $0.02。只有号名，先查号，再用原始编号取目录，把目录里的文章长链接交给全文接口。2027-01-02 用接口实测，一页目录有 67 条长链接，取其中一篇得到 989 字符的正文。

上面三页搜索加一篇笔记详情和一篇公众号全文，共 5 次 $0.1。翻页另计，技术故障或超时不扣费，逐笔以回执为准。做研究或接进产品前，先看[用途条款](https://dataxapi.com/zh/acceptable-use/?ref=gh-answers)，公开可见不代表可以转载全文。

要查海外社媒，同一连接能用 [X](../mcp/x.md)、[Reddit](../mcp/reddit.md)、[YouTube](../mcp/youtube.md) 和 [TikTok](../mcp/tiktok.md) 的工具，先让 Agent 按任务查参数和单价。

## 接好以后能问什么？

直接说要什么，AI 自己挑接口。下面是几种常见的问法。

| 你说 | 它调的接口 |
| --- | --- |
| 小红书上最近关于“露营装备”的笔记，按点赞排，列 20 篇 | `xiaohongshu.notes.search` |
| 这条抖音视频下大家在抱怨什么（贴链接） | `douyin.videos.comments.list` |
| 这个公众号最近 30 篇文章的标题和阅读数 | `wechat_mp.accounts.articles.list`、`wechat_mp.articles.metrics` |
| 今天微博、知乎、B站的热榜各前 10 | `weibo.trends.list`、`zhihu.trends.list`、`bilibili.trends.list` |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

- Claude 帮助中心 · 远程连接器从哪里发请求
- [小红书账号开放平台 · 授权范围](https://openaccount.xiaohongshu.com/docs/scope)
- [抖音开放平台 · 查询授权账号视频列表](https://open.douyin.com/platform/resource/docs/openapi/video-management/douyin/search-video/account-video-list)
- [微信开发者文档 · 公众号发布能力](https://developers.weixin.qq.com/doc/subscription/guide/product/publish.html)
- 红狐 MCP 平台工具表与配置
- Apify MCP 工具说明
- 公众号专用 wechat-mcp-no-login 项目说明
- Claude Code 接入远程 MCP 与环境变量说明
- xiaohongshu-mcp 项目说明
- douyin-mcp-server 项目说明
- Playwright MCP 项目说明

## 接着看

- [在 Claude Code、Codex 里怎么取抖音、公众号、小红书数据？](claude-code-codex-china-social-data.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](chinese-social-media-brand-monitoring.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/china-social-data-mcp/
