# 如何查看某个行业的公众号爆款文章

10 个行业词约 $1.2：用 wechat.posts.search 按热度搜文章，再用 wechat_mp.articles.metrics 逐篇取阅读和点赞，按阅读排序。每次 $0.02。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按名字或关键词找公众号，最像的排前面：原始编号、微信号、名称、头像、主体名称，和第三方数据库的预估活跃粉丝等 | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 / 条，一次最低 $0.06 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 从关键词出发：三步

1. 搜。用行业词调 `wechat.posts.search`，带 `sort=popular` 和 `published_within=week`，想看长一点就用 `half_year`。搜一搜把文章和视频号视频混在一起，只留 `type` 是 `article` 的。这时能拿到标题、摘要、账号名称、时间和链接。加 `view=full`，还能从 `ext.reads_label` 看有没有显示阅读档位。

2. 取数。把每篇的 `url` 传给 `wechat_mp.articles.metrics`：`metrics.views` 是阅读，`metrics.likes` 是点赞，`metrics.shares` 是分享，`metrics.favorites` 是收藏，`metrics.comments` 是评论。它要带 `__biz`、`mid`、`idx`、`sn` 的长链接，`/s/` 开头的短链接不行。

3. 排序。阅读过 10 万，微信只显示“10万+”，这时返回 100001，并在 `approximate` 里标成下限。这些文章之间，用分享和点赞来比。

2026-12-14 实测，用 `query=装修`、`type=article`、`sort=popular`、`published_within=half_year` 和 `view=full` 搜一页，36 篇都带阅读档位。把“7.1万”这样的值换成数字后降序排，只给前两篇补取互动数。按阅读排是 71,242 次、61,823 次，按分享排却是第二篇在前，1,503 次对 740 次。想找更容易被转发的选题，就保留这两列。

这次只比较了两篇，搜 1 页加查 2 篇，三次成功调用按现价共 $0.06。合并多个词或多页时，先按文章 `id` 去重，把命中的词保留在同一行。同名文章可能来自不同公众号。要给整批排名，就给每个不同的 `id` 用原文长链接查一次，没显示档位的也算在内。失败不收费。

## 从账号出发：想看这个行业里常写的号

`wechat_mp.accounts.search` 按关键词找公众号，每个号 $0.05635，默认 5 个。加 `view=full` 还带预估活跃粉丝和头条平均阅读。把每个号的 `id` 传给 `wechat_mp.accounts.articles.list`，每页约 10 篇，再逐篇取互动数。

阅读数要和这个号平时的水平比：头条平时 5,000 阅读的号，一篇 5 万才算爆。可以拿上面的估计值粗略比，或者比它自己最近的文章。

## 从榜单出发：低粉账号的爆文

`wechat_mp.articles.trending` 按天给一份榜：阅读远超这个号平时水平的文章，一页最多 50 篇，每页 $0.06。`window` 选近 3、7 或 30 天。每篇带阅读、点赞、分享和评论数；加 `view=full`，还有这个号平时的阅读（`ext.usual_reads`）、这篇是平时的多少倍（`ext.reads_multiple`）和账号分类。

榜单不能按行业筛，取回来后按标题或账号分类自己挑。阅读显示“10万+”时，倍数是下限。2026-11-29 取的近 3 天榜第一篇：这个号平时阅读 1,273，这篇超过 10 万，至少是平时的 78.5 倍。

参数、真实返回和价格见[公众号低粉爆文榜接口](../apis/wechat_mp/articles/trending.md)。

## 一轮多少钱

取到的是读取那一刻的数。隔一周再取一次，就知道它走了多远。

| 做法 | 调用 | 合计 |
| --- | --- | --- |
| 10 个词各搜一页，挑 50 篇取互动数 | 10 × $0.02 + 50 × $0.02 | $1.2 |
| 找 5 个号，各取一页文章，50 篇取互动数 | 5 × $0.05635 + 5 × $0.02 + 50 × $0.02 | $1.38175 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信搜一搜综合搜索，$0.02 / 次
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号账号搜索，$0.05635 / 条，一次最低 $0.06
npx dataxapi call wechat_mp.accounts.search 'query=咖啡'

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

- [公众号粉丝数能查到吗？怎么拿到估计的活跃粉丝、头条平均阅读和发文频率](wechat-official-account-follower-count.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- [有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享](wechat-article-read-count-api.md)
- [公众号历史读完后，每天只取新文章怎么做：去重和算账](wechat-backfill-then-new-articles.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-hit-articles-by-industry/
