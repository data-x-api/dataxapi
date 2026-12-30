# 小红书爆款选题怎么批量找

1 个种子词一轮约 $0.26：用 xiaohongshu.pgy.keywords.related 拓词，挑 10 个词用 xiaohongshu.notes.search 按最热搜，再看 xiaohongshu.trends.list 的热点话题。约 200 篇笔记进一张表，按收藏和评论挑选题。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 取小红书创作灵感里的热点话题：名称和平台给的热度值 | [`xiaohongshu.trends.list`](../apis/xiaohongshu/trends/list.md) | $0.02 / 次 |
| 按一个关键词取小红书用户搜它之前和之后还会搜的词（蒲公英），各带相关度名次、搜索指数、相关笔记数和阅读数，用来拓词选题 | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三个接口，一张表

从你的读者会搜的一个词开始。三个接口各给选题的一部分。

| 接口 | 给什么 | 每次 |
| --- | --- | --- |
| `xiaohongshu.pgy.keywords.related` | 用户搜这个词之前和之后还搜的词，约 98 个，带名次和搜索指数。加 `view=full` 还有相关笔记数和阅读数 | $0.04 |
| `xiaohongshu.notes.search` | 带 `sort=popular` 每页约 20 篇：标题、正文、作者、点赞、收藏、评论、分享、图片、能打开的链接 | $0.02 |
| `xiaohongshu.trends.list` | 小红书创作灵感里的热点话题，约 20 个，带平台给的热度值 | $0.02 |

## 从表到选题

接好 DataXAPI 的 AI，直接说：“拓展这个词，挑 10 个最贴近我读者的词按最热搜，把笔记按角度归类。每个角度列出笔记、收藏和评论合计，再照这个路子给我写 3 个标题。”它自己选接口，并告诉你花了多少。

收藏和评论比点赞更有参考价值：收藏是打算回头再看，评论里能看到大家还想知道什么。一个种子词每周跑一轮，一个月 4 × $0.26 = $1.04。

## 要知道的

搜索结果里没有阅读数，也没有粉丝数。要找小号出的爆款，对入围的笔记用 `xiaohongshu.users.get` 读作者，每次 $0.02。搜索指数是平台算出的分，不是搜索次数；平台不给数的词，这一项为 null。DataXAPI 只读公开数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书热点，$0.02 / 次
npx dataxapi call xiaohongshu.trends.list

# 小红书蒲公英关联词，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.keywords.related 'keyword=面膜'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书爬虫总被封，自己维护和按次调用各要花多少](xiaohongshu-scraper-blocked-cost.md)
- [小红书爆款笔记榜怎么用 API 拿到？](xiaohongshu-trending-notes-api.md)
- [小红书关键词搜索指数怎么查？能批量查吗](xiaohongshu-keyword-search-index.md)
- [小红书笔记搜索排名怎么批量查](xiaohongshu-search-rank-tracking.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-hit-topic-ideas/
