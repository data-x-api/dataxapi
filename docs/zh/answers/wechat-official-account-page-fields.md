# 公众号文章页和主页上的每个数据，API 都能取到吗？逐项对照

7 个公众号接口能取到文章页和主页上的这些数据，多数每次 $0.02：标题、正文、头条还是次条、封面、摘要、作者、阅读原文链接、发文 IP 属地，阅读、点赞、在看、分享、收藏、评论数，精选评论和回复，账号的 IP 属地、原创文章数、关联视频号、主页各栏和主体，逐项写明在哪个接口、哪个字段。粉丝数平台不公开。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按评论编号和文章链接取公众号文章一条评论下面的回复：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条 | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 / 次 |
| 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁 | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按公众号原始编号取它的主体（背后的公司、机构或个人）：名称、类型、登记证照号码、国家或地区、认证状态、种类和日期等 | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.1 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 文章页上的数据在哪？

文章本身用 `wechat_mp.articles.get`，传文章链接（长链接、/s/ 短链接或整段分享文字都行）。带 `ext.` 的字段加 `view=full`。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 标题、正文、发布时间 | `title`、`text`、`published_at` |
| 公众号名称和原始编号 | `author.name`、`author.id` |
| 头条还是次条（第几条） | `ext.position` |
| 内容形态（图文、视频、贴图等） | `ext.content_type` |
| 封面、摘要 | `ext.cover_url`、`ext.digest` |
| 署名作者 | `ext.byline` |
| 阅读原文链接 | `ext.source_url` |
| 发文 IP 属地 | `ext.ip_location`：省份，海外为国家 |

## 阅读、点赞、在看这些数在哪？

在 `wechat_mp.articles.metrics`，传文章长链接，取的是调用这一刻的数。阅读数超过 10 万时平台只给“10万+”，这里给的是下限。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 阅读 | `metrics.views` |
| 点赞 | `metrics.likes` |
| 在看（推荐） | `ext.recommends` |
| 分享、收藏、评论 | `metrics.shares`、`metrics.favorites`、`metrics.comments` |

## 评论区在哪？

接口给的是文章下面显示出来的精选评论。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 精选评论：正文、评论者、点赞、回复数、时间 | `wechat_mp.articles.comments.list`：`text`、`author`、`metrics.likes`、`metrics.comments`、`published_at` |
| 评论者的 IP 属地、是否置顶 | `ext.ip_location`、`ext.is_pinned` |
| 一条评论下的回复 | `wechat_mp.comments.replies.list`：传评论 `id` 和文章链接；只给前面一批，不翻页 |

## 主页上的数据在哪？

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 名称、IP 属地、原创文章数 | `wechat_mp.accounts.get`：`name`、`ext.ip_location`、`ext.original_articles` |
| 关联的视频号 | `ext.channels_id`，可以直接传给视频号接口 |
| 是否被封禁 | `ext.banned` |
| “文章”“视频”“贴图”三栏 | `wechat_mp.accounts.articles.list`：`tab` 传 `articles`、`videos`、`images`，从新到旧 |
| 主体（背后的公司） | `wechat_mp.accounts.owner.get` |

## 哪些拿不到？

公众号的粉丝数平台只给主人自己看，接口给不了；要估计值见“公众号粉丝数能查到吗”一页。文章的“赞赏”金额和人数、留言区没被精选的评论，也取不到。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 20 篇公众号文章（贴链接），逐篇取头条还是次条、阅读、点赞、在看和发文 IP 属地，做成表”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章评论，$0.02 / 次
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章评论连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.articles.get` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 周先旺，一审获刑14年… |
| 作者 | 人… |
| 发布时间 (UTC) | 2026-10-10 09:13 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [公众号数据 API 有哪些？历史文章、全文、阅读数、评论都能取吗](wechat-official-account-data-apis.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-page-fields/
