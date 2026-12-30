# 蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读

1 个参数：用 xiaohongshu.pgy.creators.notes.list 取博主的笔记，traffic=organic 时阅读数只算自然流量，默认 all 含推广流量；每篇的 is_promoted 标明是否带过付费推广流量，一页 $0.04。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两种口径差在哪？

推广流量是品牌花钱给笔记买来的曝光和阅读，自然流量是笔记自己跑出来的。`traffic` 只改阅读数 `metrics.views`，点赞和收藏不变：实测同一篇笔记全部流量 12,462 次阅读，只算自然流量 11,428 次。

`is_promoted` 和是不是合作笔记无关：合作笔记可以没有推广流量，日常笔记也可以有。合作笔记看 `is_sponsored` 和 `brand`。

## 评估博主时看哪个？

看博主自己的内容能力，用 `traffic=organic`，再配 `sort=most_read` 找自然阅读最高的笔记；两种口径各取一次，相减就是推广带来的阅读。博主整体的中位数和互动率用 `xiaohongshu.pgy.creators.metrics`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这个小红书博主（贴编号）最近的笔记，分别列出全部阅读和自然阅读，标出带推广流量的”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主数据表现，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查](xiaohongshu-note-traffic-sources.md)
- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- [蒲公英博主怎么批量导出](export-xiaohongshu-pgy-creators.md)
- [小红书数码博主怎么批量筛](xiaohongshu-tech-creators.md)
- [小红书博主全部笔记怎么导出 Excel](export-xiaohongshu-creator-notes-excel.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-pgy-organic-vs-promoted-reads/
