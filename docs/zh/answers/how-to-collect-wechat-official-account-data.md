# 公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取

4 种办法：自己号的数据在公众号后台的数据分析里看，官方接口也只给你自己运营的号；别人的文章可以手动复制、用开源导出工具，或者用数据接口批量取。用 DataXAPI，一个号的历史文章一页约 10 篇 $0.02，一篇文章的阅读、点赞、在看、分享 $0.02，不用你的微信和公众号。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 4 种办法各能拿到什么？

别人文章的阅读数，网页上不显示，要在微信里一篇篇打开看。

| 办法 | 能拿到什么 | 要准备什么 | 适合 |
| --- | --- | --- | --- |
| 公众号后台、官方接口 | 自己号的阅读、分享、涨粉和用户数据 | 自己的公众号 | 复盘自己的号 |
| 手动复制 | 文章的标题和正文，阅读数要在微信里看 | 一篇篇打开 | 几十篇以内 |
| 开源导出工具 | 一个号的历史文章和全文 | 登录你自己的公众号后台，常遇到 freq control 频率限制 | 偶尔导一两个号 |
| 数据接口（DataXAPI） | 历史文章、全文、阅读点赞在看、精选评论、搜一搜的文章 | 一把 Key，按次付费 | 量大、定期取、接给 AI |

## 用数据接口采什么、多少钱？

一个号 200 篇文章：列表 20 页 $0.4，阅读数 200 次 $4.00，合计 $4.4；要全文再加 $4.00。阅读数是读取那一刻的，要看增长就隔几天再取一次。失败不收费。

先免费看看：在[公众号文章导出（免费）](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)里输入号名，导出最近 10 篇和每篇的阅读、点赞数，不用登录。

| 想采什么 | 接口 | 价格 |
| --- | --- | --- |
| 按名字找公众号 | `wechat.accounts.search` | 一页约 8 个 $0.02 |
| 一个号的历史文章 | `wechat_mp.accounts.articles.list` | 一页约 10 篇 $0.02 |
| 文章全文 | `wechat_mp.articles.get` | 每篇 $0.02 |
| 阅读、点赞、在看、分享、收藏 | `wechat_mp.articles.metrics` | 每篇 $0.02 |
| 精选评论 | `wechat_mp.articles.comments.list` | 一页约 20 条 $0.02 |
| 按关键词搜文章 | `wechat.posts.search` | 一页约 20 条 $0.02 |

## 定期取，会不会断？

公众号的页面和取数方式一变，自己写的脚本就得跟着修。用数据接口，这件事由我们跟：你的请求和读的字段不变，稳定的字段只增不改，要你动手的改动会先写进更新日志。调用出错时，同一次调用里会先重试，有备用线路的接口会自动换过去；还是取不到，就返回写明原因的报错，不扣费，并告诉你多久后再试。

公众号各接口现在能不能用，[状态页](https://dataxapi.com/zh/status/?ref=gh-answers)上公开可查。

## 不写代码怎么采？

接上 DataXAPI 后直接说：“取公众号‘某某’最近 30 篇文章，做成表格：标题、发布时间、阅读、点赞、在看、链接，按阅读排”。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的微信或公众号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-15。

- [微信公众平台](https://mp.weixin.qq.com/)
- [微信公众号官方文档](https://developers.weixin.qq.com/doc/subscription/guide/)

## 接着看

- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号、视频号 MCP：在 Claude、Cursor 里查微信数据](wechat-mcp.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/how-to-collect-wechat-official-account-data/
