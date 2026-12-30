# n8n 怎么接小红书数据

有两种接法。按固定时间跑，用 HTTP Request 节点调 DataXAPI 的笔记搜索，一页 $0.02。要让 AI 决定读什么，用 MCP Client Tool 节点接 https://api.dataxapi.com/mcp。5 个词每天各搜一页，一个月 $3，不用小红书账号，也不用 Cookie。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 最快：直接导入模板

下载[工作流文件](https://dataxapi.com/templates/n8n-xiaohongshu-search.json)，在 n8n 新建工作流后选 Import from File。把 HTTP Request 节点里的 `query` 换成你的关键词，再新建一个 Bearer Auth 凭证，只填你的 Key。它每天 9 点跑一次，每条笔记一条。

## 定时跑：HTTP Request 节点

1. Schedule Trigger：设定什么时候跑。

2. HTTP Request：方法 GET，URL 填 `https://api.dataxapi.com/v1/xiaohongshu/notes/search`。打开 Send Query Parameters，`query` 填关键词，需要的话 `sort` 填 `latest` 或 `popular`。Authentication 选通用凭证里的 Bearer Auth，Token 只填 Key 本身。

3. Split Out：Field to Split Out 填 `data.items`。每条有 `id`、`url`、`title`、`text`、`published_at`，`metrics` 里有点赞、评论、分享、收藏。

4. 要评论，再加一个 HTTP Request：`https://api.dataxapi.com/v1/xiaohongshu/notes/comments/list`，`url` 填 `{{ $json.url }}`，一页 $0.02。要翻页，把 `page.next_cursor` 作为 `cursor` 传回去；每页算一次调用，记得限制页数。

## 让 AI 选：MCP Client Tool 节点

在 AI Agent 节点下挂 MCP Client Tool 节点。Endpoint 填 `https://api.dataxapi.com/mcp`，Server Transport 选 HTTP Streamable，Authentication 选 Bearer Auth，Token 只填 Key 本身。然后从聊天触发器问：“用 DataXAPI 找这周小红书上‘露营’的热门笔记。”模型的费用另算。

## 一个月多少钱

5 个词每天各搜一页是 150 次，每次 $0.02，$3。每天再取 10 篇笔记的第一页评论，加 300 次，每次 $0.02，$6，共 $9。失败不收费。记得在控制台给这把 Key 设每日上限。步骤按文末日期的 n8n 文档写，界面以你的版本为准。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [n8n：HTTP Request 节点](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)
- [n8n：HTTP Request 凭证（Bearer auth）](https://docs.n8n.io/integrations/builtin/credentials/httprequest/)
- [n8n：Schedule Trigger 节点](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/)
- [n8n：Split Out 节点](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.splitout/)
- [n8n：MCP Client Tool 节点](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/)

## 接着看

- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- [小红书开放平台能拿到笔记和评论吗](xiaohongshu-open-platform-api.md)
- [小红书怎么搜最近一周评论最多、收藏最多的笔记？只看视频或图文](xiaohongshu-search-most-comments-favorites.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-n8n/
