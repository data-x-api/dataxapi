# Dify 怎么接小红书数据（MCP）

在 Dify 的工具、MCP 里添加 https://api.dataxapi.com/mcp，请求头带 Key，Agent 就能读小红书；流程固定的，用工作流的 HTTP 请求节点直接调接口。搜索一页 $0.02。搜一个词、再看 5 篇笔记的评论是 $0.12，模型的费用另算。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 Agent：MCP

在集成（Integrations）、工具（Tools）、MCP 里添加 MCP 服务（HTTP）。URL 填 `https://api.dataxapi.com/mcp`，Name 填 `DataXAPI`，Server Identifier 填 `dataxapi`。在 Advanced Options 的 Custom Headers 里，`Authorization` 填 `Bearer` 加空格加 Key。

建一个 Agent 应用，或在工作流里加 Agent 节点，工具选 DataXAPI。然后问：“用 DataXAPI 查小红书上‘露营’的热门笔记，看看评论里都在抱怨什么。”

请求头是 Dify 1.9.0 才有的，自部署的版本更低就改用 OAuth 登录。请求头里的 Key 是整个工作区共用的，记得给它设每日上限。

## 不想自己配：装插件，或粘贴一份现成的定义

**装插件。** 在 Dify 插件市场装 [DataXAPI 插件](https://marketplace.dify.ai/plugin/dataxapi/dataxapi)，填一次 Key。小红书的搜笔记、读全文、看评论、查博主都是现成的工具，工作流和 Agent 里都能直接选；每个工具写着单价，每次返回的 `billing.amount` 是这次扣了多少。

**粘贴定义。** 不装插件，就在集成、工具、Swagger API 里新建一个自定义工具，把[这篇教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/social-data-in-dify-coze-n8n.md)里的 OpenAPI 定义粘贴进去，得到四个工具：搜小红书、搜抖音、按名字找公众号、取公众号文章。教程里还有 n8n 能直接导入的工作流。

## 流程固定：HTTP 请求节点

GET 请求 `https://api.dataxapi.com/v1/xiaohongshu/notes/search`，参数 `query`，鉴权选 API Key 的 Bearer，填你的 Key。笔记在 `data.items` 里。接口由你选，不让模型决定，每次花费一样。

## 算一下

搜索一次 $0.02，再取 5 篇笔记的第一页评论，每篇 $0.02，共 $0.12。这样问 100 次是 $12。Agent 自己决定调几次，所以每次花费可能不同；失败不收费。步骤按文末日期的 Dify 文档写，界面以你的版本为准。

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

- [Dify：工具和 MCP](https://docs.dify.ai/en/cloud/use-dify/workspace/tools)
- [Dify：HTTP 请求节点](https://docs.dify.ai/en/use-dify/nodes/http-request)

## 接着看

- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- [n8n 怎么接小红书数据](xiaohongshu-n8n.md)
- [小红书开放平台能拿到笔记和评论吗](xiaohongshu-open-platform-api.md)
- [小红书怎么搜最近一周评论最多、收藏最多的笔记？只看视频或图文](xiaohongshu-search-most-comments-favorites.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-dify/
