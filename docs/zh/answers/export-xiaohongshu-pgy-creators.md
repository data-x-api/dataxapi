# 蒲公英博主怎么批量导出

搜 5 页约 100 位博主，$0.2：调 xiaohongshu.pgy.creators.search 加 view=full，每页 $0.04，带报价和阅读、互动中位数。入围的再用 xiaohongshu.pgy.creators.metrics 和 xiaohongshu.pgy.creators.audience.get 取数据表现和粉丝画像，各 $0.04。一把 Key，不用登录你的蒲公英。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 蒲公英自己的帮助怎么写

它的《博主广场使用指南》（2026-11-04 读取）写了搜笔记、搜昵称、标签筛选、相似博主，以及用招募合作批量找博主。这份指南里我们没有看到导出博主列表。《蒲公英博主合作指南》写到了数据导出，说的是笔记数据，默认笔记发布后 90 天内，可以自定义时间段。我们没有登录，里面的按钮具体能做什么，这里说不了。

## 导出一份名单

1. 搜。`dataxapi call xiaohongshu.pgy.creators.search query=咖啡 view=full --pages 5 --max-spend 0.2 --out creators.json`，每页 20 位。结果是 JSON，几行代码或者你的 AI 就能转成 CSV 或 Excel。

2. 清理。搜索词匹配的是博主写的内容；没有博主匹配的词，平台也会给出沾边的博主，所以先看 `categories` 对不对。搜多个词时同一位博主可能重复出现，按 `id` 去重。

3. 对入围的用 `id` 里的蒲公英博主编号继续取。或者跟你的 AI 说：“在蒲公英搜做咖啡内容的博主，翻 5 页。留下视频报价低于 5,000 元、粉丝过万的。取其中 20 位近 30 天的数据和粉丝画像，每位一行。”

## 每一列从哪来

搜索里的 `ext` 字段只有加 `view=full` 才有。数据表现接口的 `window` 可选 `30d` 或 `90d`。

| 接口 | 列 |
| --- | --- |
| `xiaohongshu.pgy.creators.search` | `id`、`account_id`、`username`、`name`、`location`、`categories`、`subcategories`、`metrics.followers` |
| 同上，加 `view=full` | `ext.rate_image_note`、`ext.rate_video_note`（人民币元）、`ext.sponsored_notes`、`ext.median_reads`、`ext.median_engagements` |
| `xiaohongshu.pgy.creators.metrics` | `notes`、`median_impressions`、`median_reads`、`median_engagements`、`engagement_rate`、`video_completion_rate`、`hundred_like_share`、`thousand_like_share`、`reads_percentile` |
| `xiaohongshu.pgy.creators.audience.get` | `gender`、`age`、`province`、`city`、`interest`、`device`，每段一个 `share`；`measured_at` 是数据对应的那一天 |

## 多少钱，要知道的

前三行合计 $1.8。粉丝画像只有占比，没有人数，也没有城市等级和消费分布。`id` 是蒲公英博主编号，不是小红书号；`account_id` 是小红书用户编号，可以传给 `xiaohongshu.users.notes.list`。要看博主的笔记和是否商业合作，用 `xiaohongshu.pgy.creators.notes.list`，每页 $0.04。这里不能下单。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 一个词 5 页，约 100 位，带报价 | 5 × $0.04 | $0.2 |
| 其中 20 位的数据表现 | 20 × $0.04 | $0.8 |
| 这 20 位的粉丝画像 | 20 × $0.04 | $0.8 |
| 10 个词各 5 页，约 1,000 行，含重复 | 50 × $0.04 | $2 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主数据表现，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主粉丝画像，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 返回长什么样

`xiaohongshu.users.notes.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 🌑🖤被这双黑丝绒狠狠拿… | N… | 3 | 0 | 0 | 2026-10-11 01:00 |
| 🍂棕粉撞色｜这双AJ直接戳中美拉… | N… | 13 | 1 | 2 | 2026-10-09 01:30 |
| ☕棕粉调｜秋冬球鞋氛围感天… | N… | 4 | 0 | 0 | 2026-10-08 08:46 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [蒲公英帮助：博主广场使用指南](https://pgy.xiaohongshu.com/help/detail?id=fcd9c98c29152a7826a676350f63bef9&userType=4)
- [蒲公英帮助：蒲公英博主合作指南](https://pgy.xiaohongshu.com/help/detail?id=97e5a307cc23aeefc7295c76926088c6&userType=4)

## 接着看

- [小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查](xiaohongshu-note-traffic-sources.md)
- [蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [小红书数码博主怎么批量筛](xiaohongshu-tech-creators.md)
- [小红书博主全部笔记怎么导出 Excel](export-xiaohongshu-creator-notes-excel.md)
- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-xiaohongshu-pgy-creators/
