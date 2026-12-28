# 公众号粉丝数能查到吗？怎么拿到估计的活跃粉丝、头条平均阅读和发文频率

1 次搜索就有估计值：平台不公开公众号的粉丝数，wechat_mp.accounts.search 按名字搜公众号，每个账号带估计的活跃粉丝数、头条平均阅读和点赞、每周发文数和最近发文时间，每个账号 $0.05635。这些是估计值，不是官方数，可能滞后。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按名字或关键词找公众号，最像的排前面：原始编号、微信号、名称、头像、主体名称，和第三方数据库的预估活跃粉丝等 | [`wechat_mp.accounts.search`](../apis/wechat_mp/accounts/search.md) | $0.05635 / 条，一次最低 $0.06 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回哪些字段？

估计值放在完整档里，请求时加 `view=full`。`limit` 定返回几个账号，默认 5，最多 15，最像的排前面；按返回的账号数计费。

| 字段 | 是什么 |
| --- | --- |
| `ext.estimated_followers` | 估计的活跃粉丝数 |
| `ext.estimated_headline_reads` | 头条文章的平均阅读数（估计） |
| `ext.estimated_headline_likes` | 头条文章的平均点赞数（估计） |
| `ext.estimated_weekly_articles` | 每周发文数（估计） |
| `ext.estimated_last_published_at` | 最近一次发文的时间（估计） |
| `id`、`username`、`name`、`ext.owner_name` | 原始编号、微信号、名称、主体名称 |

## 估计值准吗？

平台只让公众号主人自己在后台看粉丝数，别人看不到，所以这里给的是估计值，适合排个大小、筛一批号，不适合当成精确数。要核对一个号真实的阅读水平，取它最近几篇文章的阅读数：`wechat_mp.accounts.articles.list` 取文章列表，再用 `wechat_mp.articles.metrics` 逐篇取阅读、点赞、在看，每篇 $0.02。

只要原始编号、不要估计值时，用按次计费的 `wechat.accounts.search`，一次 $0.02，带名称、简介、是否认证和原创文章数。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜‘咖啡’相关的公众号，取前 15 个，按估计活跃粉丝从高到低排，列出头条平均阅读和每周发文数”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号账号搜索，$0.05635 / 条，一次最低 $0.06
npx dataxapi call wechat_mp.accounts.search 'query=咖啡' 'limit=1' 'view=full'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号实时查找连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.accounts.search` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 原始编号 (id) | 预估粉丝 |
| --- | --- | --- |
| 3… | gh_… | 5,409,492 |
| 3… | gh_… | 33,212 |
| 3… | gh_… | 16,046 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享](wechat-article-read-count-api.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [如何查看某个行业的公众号爆款文章](wechat-official-account-hit-articles-by-industry.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-follower-count/
