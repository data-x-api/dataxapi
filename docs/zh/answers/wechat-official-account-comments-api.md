# 怎么查别人公众号文章的评论？不登录，按文章链接取精选评论和回复

1 个文章链接就能取：wechat_mp.articles.comments.list 按链接取一页这篇文章的精选评论，带正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶，每次 $0.02；一条评论下面的回复用 wechat_mp.comments.replies.list，每次 $0.02。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按评论编号和文章链接取公众号文章一条评论下面的回复：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条 | [`wechat_mp.comments.replies.list`](../apis/wechat_mp/comments/replies/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 链接要什么样的？

原样粘贴就行：带 `__biz`、`mid`、`idx`、`sn` 的长链接，`/s/` 开头的短链接，或者含其中一个的整段分享文字都可以。不用你的微信号，也不用 Cookie。

公众号文章下面只显示作者选出来的精选评论，所以取到的也是这些，没被选出的评论谁都看不到。作者关掉评论的文章没有评论可取。

## 要一个号所有文章的评论怎么办？

先用 `wechat.accounts.search` 按名字找到公众号的原始编号（$0.02），再用 `wechat_mp.accounts.articles.list` 取文章列表（$0.02 一页），返回的就是长链接，逐篇传给评论接口。10 篇文章各取一页评论是 10 次评论调用加 2 次查找。

回复接口要评论编号和文章链接，只给前面的一批，不翻页。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这篇公众号文章的精选评论，按点赞从高到低列出来，总结大家在说什么”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章评论，$0.02 / 次
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号评论回复，$0.02 / 次
npx dataxapi call wechat_mp.comments.replies.list 'id=4898789068743115328' 'post_id=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章评论连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.articles.comments.list 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.articles.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 法网恢恢，疏而不漏… | 老… | 364 | 0 | 2026-10-10 09:19 |
| 莫要伸手，伸手… | 人… | 276 | 0 | 2026-10-10 09:19 |
| 初心失守，自酿苦酒… | 暴… | 243 | 0 | 2026-10-10 09:19 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享](wechat-article-read-count-api.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-comments-api/
