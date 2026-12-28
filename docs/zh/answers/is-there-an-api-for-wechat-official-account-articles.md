# 公众号文章能用 API 读取吗？

能。用 DataXAPI，按文章链接就能读一篇公众号文章，按原始编号能取一个号发过的文章列表，还能取文章的阅读数、点赞数和精选评论。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁 | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能读到什么

文章详情按链接取，返回标题、正文、发布时间和所属公众号。文章列表按公众号原始编号取，返回标题、摘要、链接和发布时间，从新到旧。互动数据返回阅读、点赞、推荐、分享、收藏和评论数；文章评论接口返回精选评论；公众号资料给出名称、IP 属地、原创文章数和关联的视频号。

每周要交行业简报，可以先看目录再挑两篇读。[公众号选稿周报](../apis/wechat_mp/articles/get.md)有两份目录的实测账单和带原链的样表。

读的都是公开内容，也就是谁打开文章都能看到的那些。不用你的微信账号，也不用登录或 Cookie。

## 链接和编号

文章详情和文章评论两种链接都收：带 `__biz`、`mid`、`idx`、`sn` 的长链接，或 `/s/` 开头的短链接；互动数据只收长链接。文章列表里给的都是长链接。

文章详情里的 `author.id` 就是公众号的原始编号（`gh_` 开头），所以有一篇文章的链接，就能顺着取到这个号的整个文章列表。

## 需要准备什么

一篇文章的链接，或者公众号的 `gh_` 编号，就够了。任何公开的公众号都能这样读，不限于你自己运营的号：不用微信账号、不用登录，不用注册应用、不用审核，按次付费。

写代码前想先看看能拿到什么：在[公众号文章导出（免费）](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)里输入号名，导出最近 10 篇和阅读数，不用登录。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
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

- [公众号文章页和主页上的每个数据，API 都能取到吗？逐项对照](wechat-official-account-page-fields.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号数据 API 有哪些？历史文章、全文、阅读数、评论都能取吗](wechat-official-account-data-apis.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- [公众号历史读完后，每天只取新文章怎么做：去重和算账](wechat-backfill-then-new-articles.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/is-there-an-api-for-wechat-official-account-articles/
