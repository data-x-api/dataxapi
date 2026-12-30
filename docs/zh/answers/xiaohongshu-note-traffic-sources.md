# 小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查

1 次调用：xiaohongshu.pgy.creators.metrics 一次 $0.04，traffic_sources 给出近 30 或 90 天笔记的曝光和阅读各自来自发现页、搜索、关注页、笔记详情页、附近和其他的占比，每组加起来是 1。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 字段怎么读？

`traffic_sources.impressions` 和 `traffic_sources.reads` 下面各有 `homefeed`（发现页）、`search`（搜索）、`follow`（关注页）、`detail`（笔记详情页）、`nearby`（附近）、`other`（其他）。`window` 传 `30d` 或 `90d`，`tab` 传 `everyday` 或 `sponsored`。

搜索占比高，说明笔记被人主动搜到，适合做长期种草；发现页占比高，说明靠推荐流起量。

## 长效笔记的来源呢？

加 `view=full`，`long_term` 给大约半年前发布的一批笔记“近期”和“长效”两段的阅读、超过同行多少，以及各自的来源占比（发现页、搜索、主页、关注、其他）。长效阅读主要来自搜索，说明笔记被搜得久。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“比较这 10 个小红书博主（贴编号）近 30 天阅读的搜索占比，挑出搜索流量最高的 3 个”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主数据表现，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- [蒲公英博主怎么批量导出](export-xiaohongshu-pgy-creators.md)
- [小红书数码博主怎么批量筛](xiaohongshu-tech-creators.md)
- [小红书博主全部笔记怎么导出 Excel](export-xiaohongshu-creator-notes-excel.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-note-traffic-sources/
