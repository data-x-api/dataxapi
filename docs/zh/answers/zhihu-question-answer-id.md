# 知乎问题 ID、回答 ID 怎么找

问题编号是链接 zhihu.com/question/ 后面的数字；回答编号是 /answer/ 后面的数字；专栏文章是 zhuanlan.zhihu.com/p/ 后面的数字；用户是主页 zhihu.com/people/ 后面的用户名（url_token）。DataXAPI 的知乎接口收编号，也收原样粘贴的链接，每次 $0.002。DataXAPI 有十几个知乎接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按问题编号或链接取一个知乎问题：标题、补充说明、提问时间、回答数、关注数、浏览数 | [`zhihu.questions.get`](../apis/zhihu/questions/get.md) | $0.002 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |
| 按回答编号或链接取一条知乎回答：所属问题、正文、作者、发布时间 | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 / 次 |
| 按回答编号取一页知乎评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 / 次 |
| 按文章编号或链接取一篇知乎专栏文章：标题、正文、作者、赞同数、评论数、话题 | [`zhihu.articles.get`](../apis/zhihu/articles/get.md) | $0.002 / 次 |
| 按主页地址里的用户名取知乎用户资料：显示名、一句话介绍、是否认证、是不是机构号、粉丝数、回答数、文章数、IP 属地 | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 / 次 |
| 取知乎热榜：上榜的问题、名次、热度（约数）、回答数、关注数、提问时间、摘要和配图 | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 各种编号在哪？

一个回答的链接里同时有问题编号和回答编号。

| 编号 | 链接里的位置 | 用在 |
| --- | --- | --- |
| 问题编号 | `zhihu.com/question/55043447` | `zhihu.questions.get`、`zhihu.questions.answers.list` |
| 回答编号 | `…/question/…/answer/2430879961` | `zhihu.answers.get`、`zhihu.answers.comments.list` |
| 文章编号 | `zhuanlan.zhihu.com/p/…` | `zhihu.articles.get` |
| 用户名（url_token） | `zhihu.com/people/zhihuadmin` | `zhihu.users.get`、`zhihu.users.answers.list` |

## 从热榜和搜索里拿编号

`zhihu.trends.list` 每条的编号就是问题编号，可以直接传给 `zhihu.questions.answers.list`；`zhihu.posts.search` 的回答带 `parent_id`，就是它所在问题的编号。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 知乎问题详情，$0.002 / 次
npx dataxapi call zhihu.questions.get 'id=55043447'

# 知乎问题回答，$0.002 / 次
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# 知乎回答详情，$0.002 / 次
npx dataxapi call zhihu.answers.get 'id=2430879961'

# 知乎问题回答连取 5 页，花到上限就停，存成文件
npx dataxapi call zhihu.questions.answers.list 'id=55043447' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`zhihu.questions.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 求大佬推荐一款家用意式咖啡机顺便说下价… |
| 评论 | 0 |
| 浏览 | 149,214 |
| 发布时间 (UTC) | 2017-01-22 20:48 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [知乎数据接口有哪些？问题、回答、评论怎么取](zhihu-data-apis.md)
- [知乎爬虫爬不了了怎么办](zhihu-scraper-not-working.md)
- [知乎 MCP：在 Claude、Cursor 里查知乎问答](zhihu-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- 教程：[知乎文章转 Markdown：贴链接批量存成文件，不用登录](../guides/zhihu-article-to-markdown.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/zhihu-question-answer-id/
