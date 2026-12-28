# 公众号数据 API 有哪些？历史文章、全文、阅读数、评论都能取吗

都能。微信官方接口只管你自己运营的号。DataXAPI 有 8 个公众号接口，一把 Key 就能读任意公开的公众号：历史文章、全文、阅读和点赞、评论和回复、账号资料和主体。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按评论编号和文章链接取公众号文章一条评论下面的回复：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条 | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 / 次 |
| 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁 | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 / 次 |
| 按名字或关键词找公众号，最像的排前面：原始编号、微信号、名称、头像、主体名称，和第三方数据库的预估活跃粉丝等 | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 / 条，一次最低 $0.06 |
| 按公众号原始编号取它的主体（背后的公司、机构或个人）：名称、类型、登记证照号码、国家或地区、认证状态、种类和日期等 | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.1 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个接口给什么

8 个接口的价格都列在上面的表里。账号搜索还带预估的活跃粉丝和头条平均阅读。

| 问题 | 能取吗 | 你给什么 |
| --- | --- | --- |
| 一个号的历史文章 | 能，从新到旧一页页取 | 原始编号 |
| 文章全文 | 能 | 文章链接 |
| 阅读、点赞、分享；加 `view=full` 有推荐数 | 能，取的是此刻的数字 | 文章长链接 |
| 评论和回复 | 能，精选评论 | 文章链接 |
| 号背后的主体 | 能 | 原始编号 |
| 号的原始编号 | 能，按名字或关键词 | 名字 |

## 和微信官方接口的区别

微信官方接口是用来运营自己账号的：要注册、拿 AppID，管的是这个号自己发布的内容，读不了别的号。这些接口读的是公开内容，你不需要有自己的公众号。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [微信公众号官方文档](https://developers.weixin.qq.com/doc/subscription/guide/)

## 接着看

- [公众号文章页和主页上的每个数据，API 都能取到吗？逐项对照](wechat-official-account-page-fields.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-data-apis/
