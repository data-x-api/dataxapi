# 竞品在小红书找了哪些博主投放？用报备合作笔记反查

3 步：xiaohongshu.notes.search 按竞品品牌名搜最新笔记，$0.02 一页，挑出 ext.is_sponsored 为真的报备合作笔记；xiaohongshu.pgy.notes.get 逐篇确认报备品牌、看曝光和阅读；再用博主编号取报价。只覆盖搜得到、报备过的笔记。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号取蒲公英给品牌看的这篇小红书笔记的数据：曝光、阅读、点赞、收藏、评论、分享、带来的涨粉，报备的合作品牌等 | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每一步怎么做？

| 步骤 | 接口和参数 | 拿到什么 |
| --- | --- | --- |
| 1 搜品牌 | `xiaohongshu.notes.search`：`query` 品牌名，`sort=latest`，`published_within=half_year` 或 `week` | 笔记、作者、互动数；`ext.is_sponsored` 标出报备的合作笔记 |
| 2 确认品牌和效果 | `xiaohongshu.pgy.notes.get`：传笔记编号 | `brand` 报备品牌、曝光、阅读、涨粉、`creator_id` 博主编号 |
| 3 看博主报价 | `xiaohongshu.pgy.creators.get`：传 `creator_id`，`view=full` | 图文、视频报价，粉丝数，签约机构 |

## 一个竞品大约要多少次调用？

搜 5 页（约 100 篇）是 5 次 `xiaohongshu.notes.search`；其中 20 篇报备笔记各 1 次 `xiaohongshu.pgy.notes.get`，每次 $0.04；去重后 15 位博主各 1 次 `xiaohongshu.pgy.creators.get`，每次 $0.04。失败不扣费。

## 能看全吗？

看不全，只能看到搜得到的、报备过的合作笔记：搜索结果只有平台给的那么多页，没报备的合作平台不标，接口也分不出来。已知某位博主时，`xiaohongshu.pgy.creators.notes.list` 传 `tab=sponsored` 能列出他全部合作笔记和品牌，反过来核对。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜小红书上最近半年提到‘某品牌’的笔记，挑出报备合作笔记，列出合作博主、粉丝数、报价和每篇的曝光、阅读”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书蒲公英笔记数据，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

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

- [怎么只看一个小红书博主的合作笔记（商单）？](xiaohongshu-creator-sponsored-notes.md)
- [小红书报备的品牌合作笔记怎么识别？](xiaohongshu-sponsored-note-detection.md)
- [飞书多维表格怎么同步小红书笔记数据](xiaohongshu-feishu-base.md)
- [小红书合作笔记的结案数据（曝光、阅读、涨粉）怎么用 API 取？](xiaohongshu-sponsored-note-campaign-report.md)
- [怎么看别人的小红书笔记阅读量？曝光量能查到吗](xiaohongshu-note-reads-impressions.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-competitor-sponsored-creators/
