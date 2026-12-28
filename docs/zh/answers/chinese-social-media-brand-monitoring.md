# 中文社媒品牌监测怎么做？微博、抖音、小红书一起查

四步：按品牌词定时搜微博、抖音、小红书；挑出互动高的内容；取它们的评论看大家在说什么；有变化就提醒。DataXAPI 一把 Key 调这三个平台的搜索和评论接口，10 个品牌词三个平台每天各查一次，一个月 $12.6。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |
| 按品牌名和起止日期，取这个品牌在抖音上逐日的搜索指数、内容指数和传播指数（巨量算数） | [`douyin.index.brands.history`](../apis/douyin/index/brands/history.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每一步用哪个接口？

三个平台的返回都是同一种内容对象，存进一张表就能比。

只想知道今天先看哪几条，先用[抖音和小红书的同品牌新帖表](../apis/douyin/videos/search.md)。近一周各搜一页共 $0.04，点开原帖后再决定要不要读评论。

在这次[双品牌评论抽样](https://dataxapi.com/zh/solutions/word-of-mouth/?ref=gh-answers#comment-sample)中，我们在抖音和小红书各搜两个品牌，选 4 篇原帖各取一页评论，搜索和取评论共花了 $0.124。只看微博一个平台，一场联名从预热到上线怎么复盘，看[微博数据接口哪里有](weibo-data-apis.md)里的真跑。

| 步骤 | 微博 | 抖音 | 小红书 |
| --- | --- | --- | --- |
| 搜品牌词 | `weibo.posts.search`（新的在前） | `douyin.videos.search`（可按最新） | `xiaohongshu.notes.search`（可按最新） |
| 读评论 | `weibo.posts.comments.list` | `douyin.videos.comments.list` | `xiaohongshu.notes.comments.list` |
| 看热度 | `weibo.trends.list` 热搜榜 | `douyin.index.brands.history` 品牌指数 | `xiaohongshu.pgy.keywords.history` 搜索指数 |

## 一个月要花多少？

10 个品牌词，每天每个平台搜 1 页：微博 300 次 × $0.002 = $0.6，抖音 300 次 × $0.02 = $6，小红书 300 次 × $0.02 = $6，共 $12.6。小红书改成每 3 天查一次，约 $8.6。失败不收费。

## 不写代码能做吗？

能。现成的 Skill“关键词搜索与提及”一次查多个平台。也可以把 DataXAPI 接进 Claude 或 ChatGPT，说：“每天帮我查微博、抖音、小红书上关于某品牌的新内容，挑互动最高的 10 条，总结评论里的负面意见。”AI 会自己调这些接口。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微博实时搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`weibo.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- [BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据](bettafish-data-source.md)
- [写论文要采集微博评论、小红书笔记，不会写代码怎么办？](social-media-data-for-thesis-research.md)
- [用户口碑怎么批量取？小红书、抖音评论和电商评价](product-reviews-chinese-social-media.md)
- [小红书 Skill、抖音 Skill 怎么接](xiaohongshu-douyin-skill.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/chinese-social-media-brand-monitoring/
