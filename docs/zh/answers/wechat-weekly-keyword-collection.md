# 怎么让 AI 每周从公众号里收集一类信息（优惠活动、招聘、招标）？

每个关键词每周 1 次起：wechat.posts.search 传关键词、type=article、published_within=week、sort=latest，一页最近一周的公众号文章，$0.02，带标题、摘要、公众号名称、发布时间和链接；要全文再用 wechat_mp.articles.get 逐篇取。DataXAPI 有 7 个微信搜一搜接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 参数怎么填？

`published_within` 只收 `day`、`week`、`half_year` 三个值；每周跑一次用 `week`，每天跑用 `day`。`type=article` 只要公众号文章，不要视频号视频。`sort=latest` 让新的排前面；一页约 20 条，要更多就把 `page.next_cursor` 作为 `cursor` 传回去取下一页，每页单独计费。

关键词照文章里会出现的词写，几个意思相近的词分开搜再去重，比一个长句搜得全，例如“信用卡 满减”“信用卡 立减”“刷卡 优惠”。

## 一周要多少次调用？

5 个关键词、每个取 2 页，就是 10 次 `wechat.posts.search`，每次 $0.02；挑出 30 篇要全文，再加 30 次 `wechat_mp.articles.get`，每次 $0.02。失败不扣费。

## 搜一搜给不了什么？

搜一搜的结果不带公众号的原始编号，只有名称；要盯住某几个固定的号，用 `wechat_mp.accounts.articles.list` 按原始编号取它们的文章列表更稳。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“每周一搜最近一周公众号里关于‘信用卡 满减’‘信用卡 立减’的文章，去重后列出银行、活动内容、截止日期和原文链接”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信搜一搜综合搜索，$0.02 / 次
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信搜一搜综合搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.posts.search` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](skill-feishu-cli-write-base.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-weekly-keyword-collection/
