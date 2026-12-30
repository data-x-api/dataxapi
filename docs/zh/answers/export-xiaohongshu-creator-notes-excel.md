# 小红书博主全部笔记怎么导出 Excel

用博主的主页链接一页页调 xiaohongshu.users.notes.list，再转成表格。每页约 20 篇、$0.02，500 篇约 $0.5。这样拿到的正文是前 100 个字，500 篇都要全文再加 $10。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 几种办法怎么选？

看是谁的笔记、要多少篇。下面是每种办法能拿到什么、要准备什么；这页后面讲的是最后一种。

| 办法 | 能拿到什么 | 要准备什么 |
| --- | --- | --- |
| 自己的号：小红书创作服务平台 | 自己每篇笔记的阅读、点赞、收藏、评论 | 自己的账号，看不了别人的 |
| 手动复制、浏览器插件 | 博主主页上看得到的，翻到底为止 | 登录自己的账号，翻几百篇容易被限制 |
| 自己写脚本 | 看你能维护到什么程度 | Cookie、签名，平台一改就要修 |
| 数据接口（DataXAPI） | 用主页链接一次翻完，再转成表格 | 一把 Key，按次付费，不用你的账号 |

## 不写代码，先免费导一份看看

打开[小红书博主笔记导出](https://dataxapi.com/zh/tools/xiaohongshu-creator-notes-export/?ref=gh-answers)，粘贴博主的主页链接，免费导出最近 20 条笔记的标题、发布时间、点赞、评论、收藏、分享数，不用登录，也不用装插件。每个网络地址一天能导 3 次，结果可以下载成 CSV，Excel 和 WPS 直接打开。

要更多，登录后在同一页接着导：先选导多少条，页面告诉你最多花多少，你确认了才开始，一页约 20 条 $0.02。

导完还想知道这个博主以后发了什么、哪篇在涨，用开源的 [social-media-monitor](https://github.com/data-x-api/social-media-monitor) 每天看一次，写法和花费在[小红书博主和关键词怎么监控](xiaohongshu-creator-keyword-monitor.md)。

## 怎么做

命令行：`dataxapi call xiaohongshu.users.notes.list url=主页链接 --pages 25 --max-spend 0.5 --out notes.json`，翻完或到上限就停。或者跟你的 AI 说：“取这个博主的全部笔记，做成表格，每篇一行：标题、正文、点赞、收藏、评论、分享、发布时间。”

自己写代码，就把 `page.next_cursor` 作为 `cursor` 传回去，直到 `page.has_more` 为 false，游标一小时内有效。结果是 JSON，几行代码或者你的 AI 就能转成 CSV 或 Excel。

## 500 篇多少钱

一页最多 30 篇，列表这部分可能更少。失败不收费。

| 想要 | 调用 | 合计 |
| --- | --- | --- |
| 标题、前 100 字、点赞、收藏、评论、分享、发布时间 | 25 页 × $0.02 | $0.5 |
| 再加全文 | + 500 × $0.02 | $10.5 |
| 还要阅读数（博主在蒲公英上） | 63 页（每页 8 篇）× $0.04 | 单独 $2.52 |

## 要知道的

笔记列表和笔记详情都没有阅读数。蒲公英的 `xiaohongshu.pgy.creators.notes.list` 有，它要的蒲公英博主编号从 `xiaohongshu.pgy.creators.search` 取。读的是公开内容，但能读到不等于有权再发布，怎么用要符合法律和作者的权利。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书用户笔记，$0.02 / 次
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书用户笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862' --pages 5 --max-spend 0.1 --out 结果.json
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

## 接着看

- [怎么看别人的小红书笔记阅读量？曝光量能查到吗](xiaohongshu-note-reads-impressions.md)
- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- [小红书数据怎么导出？](export-xiaohongshu-data.md)
- [蒲公英博主怎么批量导出](export-xiaohongshu-pgy-creators.md)
- [小红书数据怎么采集？官方后台、插件、爬虫、数据接口怎么选](how-to-collect-xiaohongshu-data.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-xiaohongshu-creator-notes-excel/
