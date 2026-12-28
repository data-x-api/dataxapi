# 知乎爬虫爬不了了怎么办

不再自己爬，有 2 条路：知乎数据开放平台，有搜索、热榜和问题回答，按它的额度和价格走；或者按次计费的数据接口。后者用 zhihu.posts.search 搜回答和文章，一页约 18 条，用 zhihu.questions.answers.list 取问题排在前面的 20 条回答和正文，每次 $0.002，一把 Key，不用你的账号和 Cookie。DataXAPI 有十几个知乎接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |
| 按回答编号取一页知乎评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 / 次 |
| 按问题编号或链接取一个知乎问题：标题、补充说明、提问时间、回答数、关注数、浏览数 | [`zhihu.questions.get`](../apis/zhihu/questions/get.md) | $0.002 / 次 |
| 按回答编号或链接取一条知乎回答：所属问题、正文、作者、发布时间 | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 / 次 |
| 按文章编号或链接取一篇知乎专栏文章：标题、正文、作者、赞同数、评论数、话题 | [`zhihu.articles.get`](../apis/zhihu/articles/get.md) | $0.002 / 次 |
| 按主页地址里的用户名取一页该知乎用户写的回答，从最新的开始 | [`zhihu.users.answers.list`](../apis/zhihu/users/answers/list.md) | $0.002 / 次 |
| 取知乎热榜：上榜的问题、名次、热度（约数）、回答数、关注数、提问时间、摘要和配图 | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 知乎自己的平台，和数据接口

知乎这一列来自它的文档，2026-11-04 读取；免费额度它写的是限时优惠。

| 要做的 | 知乎数据开放平台 | DataXAPI |
| --- | --- | --- |
| 搜索 | `zhihu_search`：一次不超过 10 条，文档写 `HasMore` 目前固定为 false | `zhihu.posts.search`：每页约 18 条，可翻页；`type` 选回答或文章，`sort` 按相关、最新或赞同排 |
| 问题下的回答 | `question_answers`：一次 1 到 50 条，可翻页；给的是摘要，不是回答全文 | `zhihu.questions.answers.list`：排在前面的 20 条，不翻页，带正文、作者、赞同、评论数和收藏数 |
| 回答下的评论 | 文档里列的是“我的创作评论” | `zhihu.answers.comments.list`：每页约 10 条，传回答的 `id` |
| 额度和价格 | 每天有免费额度，按服务分组，是限时优惠，以它的个人中心为准。用完后搜索和问题回答都是 20 元／千次。问题回答默认和问题推荐共用每天 100 次 | 每次 $0.002，从余额扣；失败不收费 |

## 爬虫常做的其他事

`zhihu.questions.get` 取问题：标题、补充说明、浏览数；加 `view=full` 多 `ext.answers` 和 `ext.followers`。`zhihu.answers.get` 取一条回答的正文，`zhihu.articles.get` 取一篇文章和它的互动数。`zhihu.users.answers.list` 按主页地址里的用户名取作者的回答，从新到旧。`zhihu.trends.list` 取热榜，约 30 个问题。

你只带 Key 和问题。不用自己处理签名请求头，也不用你的 Cookie 和账号。

## 一次调研多少钱

三行合计 $0.82。命令行：`dataxapi call zhihu.posts.search query=咖啡机推荐 type=answer --pages 3 --max-spend 0.006 --out answers.json`。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 20 个词各 3 页，约 1,080 条回答和文章 | 60 × $0.002 | $0.12 |
| 50 个问题的回答，约 1,000 条 | 50 × $0.002 | $0.1 |
| 100 条回答各 3 页评论，约 3,000 条 | 300 × $0.002 | $0.6 |

## 要知道的

赞同数在 `metrics.likes` 里。只读公开数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 知乎内容搜索，$0.002 / 次
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# 知乎问题回答，$0.002 / 次
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# 知乎回答评论，$0.002 / 次
npx dataxapi call zhihu.answers.comments.list 'id=2509154330'

# 知乎内容搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/zhihu/posts/search" \
  --data-urlencode "query=咖啡机推荐" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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
- [知乎数据开放平台：问题回答 API](https://developer.zhihu.com/docs?key=question_answers)

## 接着看

- [知乎数据接口有哪些？问题、回答、评论怎么取](zhihu-data-apis.md)
- [知乎 MCP：在 Claude、Cursor 里查知乎问答](zhihu-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [有没有能让 Claude 查小红书、抖音、公众号的 MCP？](china-social-data-mcp.md)
- 教程：[知乎文章转 Markdown：贴链接批量存成文件，不用登录](../guides/zhihu-article-to-markdown.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/zhihu-scraper-not-working/
