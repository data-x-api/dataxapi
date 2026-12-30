# 小红书报备的品牌合作笔记怎么识别？

3 个接口都标了：笔记详情 xiaohongshu.notes.get 和笔记搜索 xiaohongshu.notes.search 的 ext.is_sponsored 说明是不是报备过的合作笔记（App 里标“合作”的那种），$0.02 一次。要知道合作的品牌，用蒲公英的 xiaohongshu.pgy.notes.get 看 brand。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号取蒲公英给品牌看的这篇小红书笔记的数据：曝光、阅读、点赞、收藏、评论、分享、带来的涨粉，报备的合作品牌等 | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 各接口给什么？

| 接口 | 给什么 |
| --- | --- |
| `xiaohongshu.notes.get` | 按链接或编号取一篇，`ext.is_sponsored`（加 `view=full`）；品牌名这里拿不到 |
| `xiaohongshu.notes.search` | 按关键词一页笔记，每条带 `ext.is_sponsored` |
| `xiaohongshu.pgy.notes.get` | 蒲公英博主的一篇笔记：`brand`、`brand_id` 和曝光、阅读等数 |
| `xiaohongshu.pgy.creators.notes.list` | 一位蒲公英博主的笔记，`is_sponsored` 和 `brand`；`tab=sponsored` 只要合作笔记 |

## 能做什么？

搜一个品类词，数出合作笔记占多少，就知道这个赛道商单多不多；盯竞品，看哪些博主接了它的单。没报备的软广平台不标，接口也标不出来。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜小红书‘防晒霜’最新 5 页笔记，统计报备合作笔记的比例，列出这些笔记的作者”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书蒲公英笔记数据，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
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

- [飞书多维表格怎么同步小红书笔记数据](xiaohongshu-feishu-base.md)
- [小红书合作笔记的结案数据（曝光、阅读、涨粉）怎么用 API 取？](xiaohongshu-sponsored-note-campaign-report.md)
- [竞品在小红书找了哪些博主投放？用报备合作笔记反查](xiaohongshu-competitor-sponsored-creators.md)
- [怎么看别人的小红书笔记阅读量？曝光量能查到吗](xiaohongshu-note-reads-impressions.md)
- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-sponsored-note-detection/
