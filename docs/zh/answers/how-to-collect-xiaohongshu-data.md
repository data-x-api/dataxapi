# 小红书数据怎么采集？官方后台、插件、爬虫、数据接口怎么选

5 种办法，看你要谁的数据、要多少：自己账号的数据在小红书创作服务平台看，投放的合作笔记在蒲公英看；别人的公开笔记、评论和博主，几十条以内手动或用插件，量大、要定期取，就自己写爬虫或用数据接口。用 DataXAPI，搜一次笔记 $0.02（一页约 20 篇），不用你的小红书账号。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 5 种办法各能拿到什么？

小红书开放平台目前只开放授权用户的基本信息，读不到笔记和评论，所以不在下面。

| 办法 | 能拿到什么 | 要准备什么 | 适合 |
| --- | --- | --- | --- |
| 小红书创作服务平台 | 自己账号每篇笔记的曝光、阅读、互动和涨粉 | 用自己的账号登录 | 复盘自己的号 |
| 蒲公英 | 合作笔记的投放数据，博主的报价和粉丝画像 | 品牌或机构账号 | 品牌投放 |
| 手动复制、浏览器插件 | 页面上看得到的标题、正文、点赞、收藏、评论 | 登录自己的账号，一页页翻 | 几十条以内 |
| 自己写爬虫 | 看你能维护到什么程度 | 账号、签名、代理，常见 461、300011 报错，平台一改就要修 | 有开发、量大 |
| 数据接口（DataXAPI） | 笔记、评论、博主和蒲公英的数据，同一种格式 | 一把 Key，按次付费 | 量大、定期取、接给 AI |

## 不想碰接口，四种现成的办法怎么分？

先看你要的是分析好的榜单，还是原始的笔记和评论。下表的价格和功能，2026 年 12 月 23 日核对自各家页面。

| 办法 | 你会拿到 | 花多少 | 要准备什么 |
| --- | --- | --- | --- |
| AI 助手接上 DataXAPI | 笔记、评论、博主的原始数据，直接出表，还能接着问 | 搜一次 $0.02，约 20 篇 | WorkBuddy、豆包、Claude 这类助手，一把 Key |
| DataXAPI 的小红书评论导出网页 | 一篇笔记的评论表格 | 免费导出第一页一级评论，最多 20 条 | 笔记链接，不用登录 |
| 浏览器插件，如社媒虾 MediaClaw | 你自己登录后看得到的页面 | 有免费版；批量筛选在个人版，¥33/月（季付 ¥99） | 电脑、浏览器、自己的小红书号 |
| 千瓜这类数据会员 | 平台整理好的达人库、榜单和预估数据 | 高级版 ¥1,599/月，专业版 ¥2,599/月 | 注册登录 |

## 用 AI 助手采，三句话出表

**第一句，接好。** 发给你的 AI 助手：“读 https://dataxapi.com/agents.md，帮我接好 DataXAPI。”按提示填 Key。

**第二句，出表。** “搜小红书‘露营装备’点赞最多的 40 篇笔记，做成表格：标题、作者、点赞、收藏、评论数、链接。最多花 $0.1。”

**第三句，接着问。** “给点赞最多的 5 篇各取一页评论，按大家在抱怨什么归成五类，每类附两句原话。最多花 $0.2。”先各取一页要 $0.1，哪一类样本太少，再对那几篇往下翻。

DataXAPI 适合要原始内容、要定期更新、要交给 AI 的人，不用你的小红书账号。只要一篇笔记的评论，用[小红书评论导出](https://dataxapi.com/zh/tools/xiaohongshu-comment-export/?ref=gh-answers)；想专门找小号爆款，看[小红书低粉爆文怎么找](xiaohongshu-low-fan-viral-notes.md)。

## 手里已经有笔记链接，还要搜一遍吗？

不用。把链接贴给接好 DataXAPI 的助手，说“用 `xiaohongshu.notes.get` 读这篇，按标题、互动、原链给我一行，读完就停”。只取详情一次，$0.02。

2026 年 12 月 24 日，我们用一篇讲阳台种菜的笔记核过这三列。标题以“一平米阳台排四茬”开头，互动是 39 赞、74 收藏、10 评论，原链取返回的 `url`。标题空着就保留编号，别拿正文首句冒充。只核一篇到这里就够了。手里有一批链接，先按笔记编号去重，每个编号只取一次。

## 用数据接口采什么、多少钱？

按 1,000 篇笔记算：搜 50 页 $1.00，再逐篇取全文 $20.00。失败不收费，每次返回都写明扣了多少。

| 想采什么 | 接口 | 价格 |
| --- | --- | --- |
| 按关键词搜笔记，可按最新、最多点赞、最多评论、最多收藏排 | `xiaohongshu.notes.search` | 一页约 20 篇 $0.02 |
| 一个博主的全部笔记 | `xiaohongshu.users.notes.list` | 一页约 20 篇 $0.02，500 篇约 $0.5 |
| 一篇笔记的全文和互动数 | `xiaohongshu.notes.get` | 每篇 $0.02 |
| 笔记的评论 | `xiaohongshu.notes.comments.list` | 一页约 10 条 $0.02 |
| 蒲公英博主的报价、阅读和互动中位数 | `xiaohongshu.pgy.creators.search` | $0.04 一次 |

## 不写代码怎么采？

接上 DataXAPI 后直接说：“搜‘露营装备’最近一周点赞最多的 100 篇笔记，做成表格：标题、作者、点赞、收藏、评论、链接”。飞书多维表格、扣子、Dify、n8n 也都能接。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的小红书账号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书用户笔记，$0.02 / 次
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-15。

- [小红书创作服务平台](https://creator.xiaohongshu.com/)
- [小红书蒲公英](https://pgy.xiaohongshu.com/)
- [小红书开放平台：授权范围](https://openaccount.xiaohongshu.com/docs/scope)
- 千瓜：价格页（2026-12-23 读）
- MediaClaw：价格方案（2026-12-23 读）

## 接着看

- [小红书数据怎么导出？](export-xiaohongshu-data.md)
- [小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选](best-xiaohongshu-data-api.md)
- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/how-to-collect-xiaohongshu-data/
