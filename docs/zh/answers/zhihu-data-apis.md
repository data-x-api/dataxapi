# 知乎数据接口有哪些？问题、回答、评论怎么取

两条路：知乎数据开放平台有搜索、热榜和问题回答，按它的额度和价格走；第三方数据接口能读问题、回答全文、评论、专栏、想法和用户。DataXAPI 有十几个知乎接口，每次 $0.002 起，一把 Key，不用你的账号和 Cookie。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按问题编号或链接取一个知乎问题：标题、补充说明、提问时间、回答数、关注数、浏览数 | [`zhihu.questions.get`](../apis/zhihu/questions/get.md) | $0.002 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |
| 按回答编号或链接取一条知乎回答：所属问题、正文、作者、发布时间 | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 / 次 |
| 按回答编号取一页知乎评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 / 次 |
| 按主页地址里的用户名取知乎用户资料：显示名、一句话介绍、是否认证、是不是机构号、粉丝数、回答数、文章数、IP 属地 | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 / 次 |
| 取知乎热榜：上榜的问题、名次、热度（约数）、回答数、关注数、提问时间、摘要和配图 | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 知乎有官方 API 吗？

有，叫知乎数据开放平台。按它自己的文档：搜索一次不超过 10 条，`HasMore` 目前固定为 false；问题回答一次 1 到 50 条，给的是摘要。每天有免费额度，按账号和服务分组，是限时优惠，剩多少在它的个人中心看；用完后搜索和问题回答都是 20 元／千次（2026-12-25 读取它的价格页）。

## DataXAPI 的知乎接口能取什么？

问题、回答、文章都可以传编号或原样粘贴链接；用户用主页地址里的用户名（url_token）。

| 想取 | 接口 | 返回 |
| --- | --- | --- |
| 搜回答和文章 | `zhihu.posts.search` | 每页约 18 条，可翻页，可按相关、最新或赞同排 |
| 问题和它的回答 | `zhihu.questions.get`、`zhihu.questions.answers.list` | 排在前面的 20 条回答，带正文、赞同、评论、收藏数 |
| 一条回答、评论和回复 | `zhihu.answers.get`、`zhihu.answers.comments.list`、`zhihu.comments.replies.list` | 回答全文；评论每页约 10 条 |
| 专栏、文章、想法 | `zhihu.columns.articles.list`、`zhihu.articles.get`、`zhihu.pins.get` | 标题、正文、赞同和评论数 |
| 用户和他写的东西 | `zhihu.users.get`、`zhihu.users.answers.list`、`zhihu.users.articles.list` | 从新到旧 |
| 热榜 | `zhihu.trends.list` | 上榜问题、名次、热度和回答数 |
| 按关键词找话题，看浏览数和关注人数 | [`zhihu.topics.search`](../apis/zhihu/topics/search.md) | 最相关的约 20 个话题：名称、介绍、浏览数、问题数；关注人数加 `view=full` |
| 搜索框的联想词 | [`zhihu.keywords.related`](../apis/zhihu/keywords/related.md) | 一个词约 10 个联想词，按知乎的顺序；没有热度 |

## 一次调研多少钱？

20 个词各搜 3 页（约 1,080 条）$0.12，50 个问题的回答（约 1,000 条）$0.1，100 条回答各 3 页评论（约 3,000 条）$0.6，合计 $0.82。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 知乎内容搜索，$0.002 / 次
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# 知乎问题详情，$0.002 / 次
npx dataxapi call zhihu.questions.get 'id=55043447'

# 知乎问题回答，$0.002 / 次
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# 知乎内容搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`zhihu.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [知乎数据开放平台：首页](https://developer.zhihu.com/)
- [知乎数据开放平台：服务价格](https://developer.zhihu.com/docs?key=billing_price)
- [知乎数据开放平台：知乎搜索 API](https://developer.zhihu.com/docs?key=zhihu_search)

## 接着看

- [知乎爬虫爬不了了怎么办](zhihu-scraper-not-working.md)
- [知乎 MCP：在 Claude、Cursor 里查知乎问答](zhihu-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [怎么批量查账号和评论的 IP 属地？8 个平台 28 个接口逐项对照](ip-location-by-platform.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 教程：[知乎文章转 Markdown：贴链接批量存成文件，不用登录](../guides/zhihu-article-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/zhihu-data-apis/
