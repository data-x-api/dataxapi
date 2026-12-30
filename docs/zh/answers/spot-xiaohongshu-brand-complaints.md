# 怎么低成本发现小红书上关于自己品牌的负面

1 个品牌每天约 $0.32，一个月 $9.6：用 xiaohongshu.notes.search 按最新搜“品牌名 + 避雷、差评”这类词，用 xiaohongshu.notes.comments.list 读新笔记的评论，让 AI 挑出负面。每次 $0.02，只读公开数据。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按评论编号和它所在的笔记编号取一页回复：正文、回复者、点赞数、发布时间、回复的是哪一条 | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 搜哪些词

大家很少写“投诉”，写的是发生了什么。每个词前面加上你的品牌名或产品名，按行业改。调用时带 `sort=latest`，存下看过的笔记编号，每天只读新的。

| 类型 | 可以加的词 |
| --- | --- |
| 通用 | 避雷、踩雷、差评、翻车、别买 |
| 售后 | 退货、售后、客服、假货 |
| 护肤、食品 | 过敏、烂脸、拉肚子、变质 |

## 每天一轮

1. 搜 6 组词：6 × $0.02，$0.12。每页约 20 篇，带标题、正文、作者、点赞、收藏、评论、分享和链接。

2. 读要紧的 10 篇的评论，新笔记或者你自己最近的笔记：10 × $0.02，$0.2。每页约 10 条，从新到旧。回复要另调 `xiaohongshu.comments.replies.list`，$0.02。

3. 归类。跟 AI 说：“只留真正说这个品牌的。按产品、物流、客服分类，按点赞排。每条给链接和一句原话，不要昵称。”把结果发到负责处理的群里。

4. 跟进还在涨的笔记：`xiaohongshu.notes.get` 再读一次互动数，$0.02，看它还在不在扩散。

## 之后怎么做

把它当成低成本的早期信号。之后怎么做在你：改产品，改客服流程，公开回应。

别的平台也想这么看，用 `brand-mentions` 这个 Skill，一个品牌词在你指定的平台上各搜一次。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书评论回复，$0.02 / 次
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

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

- [小红书笔记评论怎么批量导出，分析用户痛点](export-xiaohongshu-comments-pain-points.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- [n8n 怎么接小红书数据](xiaohongshu-n8n.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/spot-xiaohongshu-brand-complaints/
