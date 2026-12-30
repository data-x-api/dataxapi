# 小红书爆款笔记榜怎么用 API 拿到？

用 xiaohongshu.pgy.notes.trending 取蒲公英内容广场的热门笔记榜，一次 34 条、$0.04，不用给编号：8 个榜（小红书热门、产品种草、电商推广、蒲公英合作等），看整榜或只看某个词，近 3、7、14、30 天，每条带阅读、点赞、收藏、评论和博主信息。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，看整榜或只看和某个词有关的，近 3等 | [`xiaohongshu.pgy.notes.trending`](../apis/xiaohongshu/pgy/notes/trending.md) | $0.04 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 取小红书创作灵感里的热点话题：名称和平台给的热度值 | [`xiaohongshu.trends.list`](../apis/xiaohongshu/trends/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么选榜和范围？

参数都可以不填，默认是“小红书热门”榜、近 7 天、图文和视频都要。每个榜最多前 100 条，翻 3 页就到底。

| 参数 | 取值 |
| --- | --- |
| `board` | `hot` 小红书热门、`seeding` 产品种草、`shop_promo` 电商推广、`pgy` 蒲公英合作、`leads` 客资收集、`shop_hot` 电商热门、`direct_seeding` 种草直达、`app_promo` 应用推广 |
| `query` | 只看和这个词有关的笔记，比如“咖啡”；按笔记全文匹配，标题里不一定有这个词（实测“咖啡”的 34 条里 15 条标题带它） |
| `window` | `3d`、`7d`、`14d`、`30d` |
| `type` | `image` 只要图文、`video` 只要视频 |

## 能用来做什么？

找选题和爆款写法：看自己赛道近 7 天阅读最高的笔记标题；看竞品种草：在“产品种草”“蒲公英合作”榜里搜品牌名；找博主：榜上笔记的博主编号可以直接传给蒲公英博主接口查报价和粉丝画像。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“看看小红书近 7 天关于露营的热门笔记，总结标题和封面的共同点，给我 10 个选题”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英内容广场热门笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.notes.trending

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英内容广场热门笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.notes.trending --pages 5 --max-spend 0.2 --out 结果.json
```

## 返回长什么样

`xiaohongshu.pgy.notes.trending` 在 2026-11-07 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 出差摸鱼，路上路过服装店，看到这个… | 7… | 7,175 | 2,836 | 1,966,848 | 2026-10-30 00:54 |
| 茶商早上醒来发现自己成大毒枭了… | 科… | 302,598 | 1,030 | 6,458,147 | 2026-10-30 04:07 |
| 遇到这种情况怎么啊！难得点到333的靓号…… | 盒… | 28,251 | 793 | 5,947,650 | 2026-10-27 10:39 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么用关键词查爆款内容排行？抖音、小红书按点赞排，视频号按最热排（API）](keyword-viral-content-ranking-api.md)
- [竞品在小红书找了哪些博主投放？用报备合作笔记反查](xiaohongshu-competitor-sponsored-creators.md)
- [小红书爆款选题怎么批量找](xiaohongshu-hit-topic-ideas.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [小红书笔记搜索排名怎么批量查](xiaohongshu-search-rank-tracking.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-trending-notes-api/
