# 怎么用 API 取一个 Reddit 社区历来或今年最高分的帖子？

1 次调用一页 25 条：reddit.subreddits.posts.list 传社区名、sort=popular，再用 window 选时间段：all 历来、365d 最近一年、30d、7d、24h（默认），$0.002 一页，每条带得分、赞成比例、评论数和链接。DataXAPI 有十几个Reddit接口，一次 $0.0008 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按社区名取一页该 Reddit 社区的帖子，可按热门、最新或最高分排 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 / 次 |
| 按帖子编号或链接取一页 Reddit 评论：正文、评论者、得分、回复数、发布时间，含前几层回复 | [`reddit.posts.comments.list`](../apis/reddit/posts/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 时间段怎么选？

用 `window` 选：它只能和 `sort=popular` 一起用，不写就是最近 24 小时的最高分。做社区研究看历来的高分帖用 `all`，看今年的趋势用 `365d`。一页 25 条，翻页把 `page.next_cursor` 作为 `cursor` 传回，失败不扣费。

## 接着看评论呢？

把帖子编号传给 `reddit.posts.comments.list` 取评论，$0.002 一页。10 个社区各取历来前 100 帖是 40 次调用。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取 r/SaaS 和 r/Entrepreneur 历来得分最高的 100 个帖子，总结大家反复提到的痛点”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Reddit 社区帖子，$0.002 / 次
npx dataxapi call reddit.subreddits.posts.list 'id=nasa'

# Reddit 帖子评论，$0.002 / 次
npx dataxapi call reddit.posts.comments.list 'id=t3_1nnrvkr'

# Reddit 社区帖子连取 5 页，花到上限就停，存成文件
npx dataxapi call reddit.subreddits.posts.list 'id=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`reddit.subreddits.posts.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| FB marketplace Nasa Fi… | Z… | 30 | 2026-10-11 22:55 |
| NASA Artemis and CLPS lunar miss… | t… | 1 | 2026-10-12 12:59 |
| Vintage Apollo 11 phot… | O… | 4 | 2026-10-11 22:08 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [GummySearch 的 Reddit 产品已关停，Reddit 研究现在用什么](gummysearch-alternative-reddit.md)
- [Reddit 的帖子和评论怎么批量抓取：不写代码的做法、脚本和价格](reddit-posts-comments-bulk.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/reddit-top-posts-all-time/
