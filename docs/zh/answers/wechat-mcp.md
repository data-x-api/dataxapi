# 公众号、视频号 MCP：在 Claude、Cursor 里查微信数据

DataXAPI 的 MCP 服务能读公众号文章全文、阅读数、评论，视频号作品和评论，以及微信搜一搜：公众号 10 个、视频号十几个、搜一搜 7 个接口。接进 Claude、Cursor 或 ChatGPT 后用一句话查，不用你的微信号，一次 $0.02 起。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在 AI 里能问微信的什么？

公众号文章用链接指定，公众号用 gh_ 开头的原始编号；只知道名字，AI 会先用搜一搜找出编号。

| 你说 | 它调的接口 |
| --- | --- |
| 某个公众号最近 20 篇文章，列标题和阅读数 | `wechat.accounts.search`、`wechat_mp.accounts.articles.list`、`wechat_mp.articles.metrics` |
| 把这篇文章（贴链接）的正文和精选评论总结一下 | `wechat_mp.articles.get`、`wechat_mp.articles.comments.list` |
| 搜一搜里最近一周讲“AI 眼镜”的文章和视频 | `wechat.posts.search` |
| 这个视频号最近的作品和评论 | `wechat_channels.users.videos.list`、`wechat_channels.videos.comments.list` |

## 要知道的

阅读数要用文章的长链接。只读公开数据，不能发文章、留言或回复。找接口、看价格不收费，失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号实时查找连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.accounts.search` 在 2026-11-02 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 原始编号 (id) | 原创文章数 |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-mcp/
