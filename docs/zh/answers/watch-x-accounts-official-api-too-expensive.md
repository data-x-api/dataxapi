# 盯推特账号，X 官方 API 太贵怎么办

20 个账号每天查一次，用 DataXAPI 一个月 $1.2：x.users.posts.list 按账号名取最新帖子，约 20 条一次 $0.002，不用 X 开发者账号。X 官方按返回的内容计价，读一条帖子 $0.005（2026-11-04 读取它的价格页）。DataXAPI 有 20 多个X（推特）接口，一次 $0.0003 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名取一页该 X 用户主页上的帖子，从最新的开始 | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 / 次 |
| 按搜索词找 X 帖子，可按热门或最新排 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 / 次 |
| 按账号名取一页提及该 X 用户的帖子，从最新的开始 | [`x.users.mentions.list`](../apis/x/users/mentions/list.md) | $0.0003 / 条 |
| 按帖子编号取一页这条 X 帖子下面的回复，按平台的相关度排 | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## X 官方怎么算

它的价格页写的是按量付费、没有订阅：先买额度，读取按返回的内容计价。Posts: Read 每条 $0.005，1,000 条就是 $5；User: Read 每个 $0.01。同一内容在同一个 UTC 日内重复读只算一次，它说这是软保证。每个账期帖子读取上限 300 万条，再多要转 Enterprise。

你自己账号的数据单独定价，每条 $0.001。它的页面说价格会变，以 Developer Console 为准。

其他几家每 1,000 条推文多少钱，逐家对照见[推特（X）API 替代方案：每 1,000 条推文多少钱](x-twitter-api-alternatives-price-per-1000-tweets.md)。

## 盯什么用哪个接口

读的都是公开数据，一把 Key，不用你的推特账号。

| 盯什么 | 接口 | 每次 |
| --- | --- | --- |
| 一个账号发了什么，`tab` 选帖子、回复或媒体 | `x.users.posts.list` | 每次 $0.002，约 20 条 |
| 谁提到了一个账号，从新到旧 | `x.users.mentions.list` | 每条 $0.0003，每页约 20 条 |
| 关键词，或 X 自己的语法如 `from:账号名`，`sort=latest` 看最新 | `x.posts.search` | 每次 $0.002，约 20 条 |
| 一条帖子下面的回复 | `x.posts.replies.list` | 每次 $0.002，约 35 条 |

## 一个月多少钱

定时对每个账号调一次，用每条的 `id` 和存下的比对，新出现的就是更新，发到你看消息的地方。下面三行合计 $2.7。自带定时任务的 AI 客户端接好 DataXAPI 也能做，模型的费用另算。

| 要做的 | 调用 | 一个月 |
| --- | --- | --- |
| 20 个账号的帖子，每天 1 次 | 600 × $0.002 | $1.2 |
| 5 个账号的提及，每天一页 20 条 | 3,000 条 × $0.0003 | $0.9 |
| 10 个关键词，每天 1 次 | 300 × $0.002 | $0.6 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# X 用户帖子列表，$0.002 / 次
npx dataxapi call x.users.posts.list 'username=NASA'

# X 帖子搜索，$0.002 / 次
npx dataxapi call x.posts.search 'query=weather forecast'

# X 用户提及，$0.0003 / 条
npx dataxapi call x.users.mentions.list 'username=NASA'

# X 用户帖子列表连取 5 页，花到上限就停，存成文件
npx dataxapi call x.users.posts.list 'username=NASA' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`x.users.posts.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| RT… | B… | 0 | 0 | 4 | 2025-11-19 11:31 |
| RT… | B… | 0 | 0 | 11 | 2024-05-01 16:05 |
| RT… | B… | 0 | 0 | 10 | 2024-04-22 18:38 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [X：X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing)

## 接着看

- [推特（X）API 替代方案（2026）：每 1,000 条推文多少钱，逐家对比](x-twitter-api-alternatives-price-per-1000-tweets.md)
- [怎么只取一个 X（推特）账号自己发的帖子，不要转推？](x-own-posts-without-retweets.md)
- [怎么查某个国家的 X 热搜？](how-to-get-x-trends-for-a-country.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/watch-x-accounts-official-api-too-expensive/
