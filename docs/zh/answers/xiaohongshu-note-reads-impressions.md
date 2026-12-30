# 怎么看别人的小红书笔记阅读量？曝光量能查到吗

1 篇 1 次调用，但只对蒲公英博主的笔记：小红书前台不显示阅读量，普通笔记接口也不给；笔记作者是蒲公英博主时，xiaohongshu.pgy.notes.get 传笔记编号，$0.04，返回曝光、阅读、点赞、收藏、评论、分享和带来的涨粉。品牌自己发的笔记取不到。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号取蒲公英给品牌看的这篇小红书笔记的数据：曝光、阅读、点赞、收藏、评论、分享、带来的涨粉，报备的合作品牌等 | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 普通笔记能拿到什么？

笔记详情 `xiaohongshu.notes.get`（$0.02）给的是页面上看得到的数：点赞、收藏、评论数，以及标题、正文、作者、发布 IP 属地和是不是报备的合作笔记。阅读量（`metrics.views`）平台不给，这一项是空的。

## 蒲公英博主的笔记能拿到什么？

笔记编号就是笔记链接 explore/ 后面那 24 位。取不到数据的笔记返回 404。阅读数除以曝光数可以自己算个比例做参考，但它不是平台口径的点击率，平台给的点击率只有上面的组件档位。

| 字段 | 是什么 |
| --- | --- |
| `metrics.impressions`、`metrics.views` | 曝光数、阅读数 |
| `metrics.likes`、`favorites`、`comments`、`shares` | 点赞、收藏、评论、分享 |
| `metrics.follows` | 这篇笔记带来的涨粉 |
| `brand` | 报备的合作品牌；不是报备合作笔记时为 null |
| `component_clicks` | 品牌组件的点击率档位：normal（0–2%）、high（2%–10%）、very_high（10% 以上） |

## 怎么知道作者是不是蒲公英博主？

直接用笔记编号调 `xiaohongshu.pgy.notes.get`，有数就是；也可以按作者名在 `xiaohongshu.pgy.creators.search` 里搜。一个博主的近期笔记，`xiaohongshu.pgy.creators.notes.list` 一次给一页，每篇带阅读数。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 20 篇小红书笔记（贴链接），能取到蒲公英数据的取曝光、阅读、涨粉，取不到的只列点赞、收藏、评论”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英笔记数据，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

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

- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- [小红书合作笔记的结案数据（曝光、阅读、涨粉）怎么用 API 取？](xiaohongshu-sponsored-note-campaign-report.md)
- [小红书博主全部笔记怎么导出 Excel](export-xiaohongshu-creator-notes-excel.md)
- [小红书报备的品牌合作笔记怎么识别？](xiaohongshu-sponsored-note-detection.md)
- [飞书多维表格怎么同步小红书笔记数据](xiaohongshu-feishu-base.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-note-reads-impressions/
