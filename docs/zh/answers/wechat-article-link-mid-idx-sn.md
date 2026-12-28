# 公众号文章链接里的 mid、idx、sn 是什么意思？

公众号文章长链接里，除了代表公众号的 __biz，还有 mid（文章所在的那次群发）、idx（它在这次群发里排第几篇）和 sn（校验参数）。四个齐全，链接才完整。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个参数

`idx`：一次群发可以带好几篇文章，`idx` 是这篇排第几。微信官方文档里，消息推送的 `Idx` 是“多图文时第几篇文章，从1开始”，留言接口的 `index` 是“第几篇图文，从0开始”，起点不一样，用的时候看清是哪一种。

`mid`：据公开的开源项目说明，是那次群发的消息编号。微信官方接口里，一次群发叫 `msg_data_id`，但“链接里的 mid 就是 msg_data_id”没有官方原文。有个开源导出工具把它叫 `appmsgid`，把篇序叫 `itemidx`。

`sn`：校验参数。据公开的开源项目说明，`__biz`、`mid`、`idx`、`sn` 四个齐全，才能拿去取文章的阅读数。DataXAPI 实录的链接里，`sn` 是 32 位十六进制；没有它，微信不打开文章。

## DataXAPI 收什么

`wechat_mp.articles.metrics` 只收四个参数齐全的长链接，比如 `https://mp.weixin.qq.com/s?__biz=<Base64>&mid=<数字>&idx=2&sn=<32 位十六进制>`（占位写法，这里是一次群发的第二篇）。`wechat_mp.articles.get` 和 `wechat_mp.articles.comments.list` 也收 `/s/` 开头的短链接。

在 `sn` 之前被截断、或者 `sn` 不是 32 位十六进制的长链接，会在发出请求前被拒绝，不扣费。`wechat_mp.accounts.articles.list` 返回的都是长链接，可以原样传给互动数据接口。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章评论，$0.02 / 次
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章评论连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.articles.metrics` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 赞 | 2,235 |
| 评论 | 6 |
| 分享 | 9,041 |
| 收藏 | 97 |
| 推荐（原在看，full） | 605 |
| 阅读 | ≥ 100,001 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [微信开发文档：接收普通消息（Idx）](https://developers.weixin.qq.com/doc/subscription/guide/product/message/Receiving_standard_messages.html)
- [微信开发文档：查看留言（index）](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment.md)
- wechat-article-exporter（开源项目）：文章字段
- wechat_articles_spider（开源项目）：链接校验

## 接着看

- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- [公众号历史读完后，每天只取新文章怎么做：去重和算账](wechat-backfill-then-new-articles.md)
- [飞书多维表格怎么同步公众号文章数据](wechat-official-account-feishu-base.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-article-link-mid-idx-sn/
