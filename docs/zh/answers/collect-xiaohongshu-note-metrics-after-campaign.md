# 投后怎么批量回收小红书笔记互动数据

把笔记链接列成表，逐条调 xiaohongshu.notes.get，取点赞、收藏、评论、分享，每篇 $0.02，200 篇 $4。博主在蒲公英上的，xiaohongshu.pgy.creators.notes.list 能取阅读数，8 篇 $0.04。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按笔记编号取蒲公英给品牌看的这篇小红书笔记的数据：曝光、阅读、点赞、收藏、评论、分享、带来的涨粉，报备的合作品牌等 | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 几种办法怎么选？

看是谁的笔记、是不是走蒲公英下的单。下面是每种办法能拿到什么、要准备什么；这页后面讲的是最后一种。

| 办法 | 能拿到什么 | 要准备什么 |
| --- | --- | --- |
| 蒲公英下的单：蒲公英后台 | 每篇合作笔记的投放数据 | 下单的品牌或机构账号 |
| 自己号上的笔记：小红书创作服务平台 | 阅读、点赞、收藏、评论 | 自己的账号，看不了别人的 |
| 手动一篇篇记 | 笔记页上看得到的点赞、收藏、评论 | 每次都一条条打开 |
| 数据接口（DataXAPI） | 按链接取任何公开笔记；博主在蒲公英上的，`xiaohongshu.pgy.notes.get` 还能取蒲公英给的曝光和阅读 | 一把 Key，按次付费，不用你的账号 |

## 多少钱

链接原样贴就行：网页链接、分享文案、xhslink.com 短链接都收。取到的是读取那一刻的数字，要看增长就在固定的几天各取一次。失败不收费。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 200 篇回收一次 | 200 × $0.02 | $4 |
| 200 篇在第 1、7、30 天各取一次 | 600 × $0.02 | $12 |
| 30 位博主的阅读数，各 2 页 | 60 × $0.04 | $2.4 |

## 怎么跑

接好 DataXAPI 的 AI：“读这个文件里的笔记链接，给每行补上点赞、收藏、评论、分享。”写代码：循环这张表，每条写一行并带上日期，每轮的结果都留在表里。

蒲公英的列表按博主取，从新到旧，还带是否商业合作和合作品牌。它要的蒲公英博主编号从 `xiaohongshu.pgy.creators.search` 取。取完核对一下，你的笔记是不是在取到的页里。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.get` 在 2026-10-10 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 这画风，很 J-Hope… |
| 作者 | N… |
| 赞 | 927 |
| 评论 | 122 |
| 分享 | 256 |
| 收藏 | 59 |
| 发布时间 (UTC) | 2026-10-09 01:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么看别人的小红书笔记阅读量？曝光量能查到吗](xiaohongshu-note-reads-impressions.md)
- [小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查](xiaohongshu-note-traffic-sources.md)
- [蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [小红书合作笔记的结案数据（曝光、阅读、涨粉）怎么用 API 取？](xiaohongshu-sponsored-note-campaign-report.md)
- [小红书博主全部笔记怎么导出 Excel](export-xiaohongshu-creator-notes-excel.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/collect-xiaohongshu-note-metrics-after-campaign/
