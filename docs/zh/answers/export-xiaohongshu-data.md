# 小红书数据怎么导出？

用 DataXAPI 的小红书接口按页取：笔记搜索和详情、博主的笔记列表、评论和回复、蒲公英博主数据，都以同一种 JSON 格式返回。不写代码的话，命令行能把结果写成文件，评论和关键词搜索这两类任务用技能能直接出 CSV 表格。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能导出哪些数据

按关键词搜出的笔记，一篇笔记的完整正文、话题标签和图片，某位博主的笔记列表，笔记下的一级评论和回复，小红书热榜，蒲公英博主的报价、数据表现和粉丝画像，还有商品和商品评价。都是公开能看到的数据，不用登录你的小红书账号。

## 三种导出方法

**写代码**：每次调用返回一页，列表在 `data.items`；把 `page.next_cursor` 作为 `cursor` 传回去就是下一页，游标一小时内有效。每页是一次单独计费的调用。

**命令行**：`dataxapi call` 加 `--pages` 连翻几页，`--max-spend` 限定最多花多少，`--out` 把结果写进 JSON 文件。**技能**：`dataxapi run comments` 取一篇笔记的评论，`dataxapi run mentions` 按关键词搜一页笔记，加 `--out` 写成 CSV。

## 导出前要知道的

搜索结果里的正文是卡片上的摘录，不是全文；要全文，用笔记详情接口按编号再取。笔记编号是 24 位十六进制，详情接口也收网页长链接、App 里复制的分享文案和 xhslink.com 短链接。

搜索结果带每条笔记的正文、作者和互动数。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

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

- [小红书数据怎么采集？官方后台、插件、爬虫、数据接口怎么选](how-to-collect-xiaohongshu-data.md)
- [小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选](best-xiaohongshu-data-api.md)
- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-xiaohongshu-data/
