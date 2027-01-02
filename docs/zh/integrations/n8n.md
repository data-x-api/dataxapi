# 在 n8n 里用 DataXAPI

让 n8n 读到 94 个平台的公开数据。填一次 4 项配置：5 个工具，544 个接口，一次 $0.0003 起，失败的调用不收费。能不能让 n8n 查小红书、抖音？可以：接上以后它直接读公开数据，三步接好。

更新于 2026-12-29

n8n 要连的地址：`https://api.dataxapi.com/mcp`. 一个地址，一个请求头：把你的 API Key 作为 Bearer Token。

## 接入步骤

在 n8n 里三步。步骤照这个客户端自己的文档写的。

1. 打开添加 MCP 服务的地方：工作流里 AI Agent 节点下挂的“MCP Client Tool”节点

2. 把这几项填上：照这里写的填。Key 是填进客户端、由它保管的。

| 字段 | 填什么 |
| --- | --- |
| Endpoint | https://api.dataxapi.com/mcp |
| Server Transport | HTTP Streamable |
| Authentication | Bearer Auth |
| Credential for Bearer Auth → Bearer Token | 你的 API Key |

3. 保存，然后让它列出工具：应该是下面这五个。

## 确认账户已授权

列工具和用 find 查价都免费。再用同一 MCP 连接的 account 查询 {"what":"balance"}，能查到余额才算授权成功。不用付费调用来验证。

> 列出 DataXAPI 的工具。

> 列出 DataXAPI 的工具，再用同一 MCP 连接的 account 查询 {"what":"balance"}，只确认是否已授权，不显示余额，不调用付费接口。

DataXAPI 列出了 5 个工具：`find` 按需求找接口，`describe` 看参数和价格，`call` 调用（只有它扣费），`read_more` 在 24 小时内重读结果，`account` 看余额。目录里有 94 个平台的 544 个接口。

## 第一次对话

一个问题、它调了哪几次、每次多少钱。

> 这个公众号最近发了哪些文章？

|  |  |  |
| --- | --- | --- |
| `find({ query: "公众号 最近 文章" })` | 找到 wechat_mp.accounts.articles.list · 微信公众号文章列表 · 一次 $0.0200 | 免费 |
| `call({ capability: "wechat_mp.accounts.articles.list", id: "gh_13c97ab93ce8", max_price: "0.02" })` | 一页约 10 篇文章 · 精简档 | $0.0200 |

2 次工具调用 · 1 次扣费 · $0.0200

## 在 n8n 里的几个提示

- **给它单独一把 Key.** 在控制台建一把叫“n8n”的 Key，设好每天的预算。预算用完，调用就停，账户里别的不受影响。
- **让不花钱的工具免确认.** 如果 n8n 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在 n8n 里要知道的

- n8n 官方文档里这个节点的参数还写着“SSE Endpoint”，那是第一版的字段。现在的节点是 Endpoint 加 Server Transport，选 HTTP Streamable。
- Bearer Auth 凭证里只填 Key 本身，不要再写 Bearer。

### 第一次调用

从聊天触发器运行工作流，问 AI Agent：“用 DataXAPI 找这周小红书上‘露营’的热门笔记”。

照 n8n 自己的文档写，读取于 2026-10-29。菜单位置会变，和对方页面不一致时以对方为准。

- https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/
- https://github.com/n8n-io/n8n/blob/master/packages/@n8n/nodes-langchain/nodes/mcp/McpClientTool/McpClientTool.node.ts

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| n8n 里看不到 DataXAPI 的工具 | 加配置之前 n8n 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把 n8n 退出再打开。 |
| `find` 能用，`call` 报 `unauthorized` | Key 没有从 n8n 送到服务端。两个不要 Key 的工具照常能用。 | 看看 Key 是不是放在配置读取的那个地方、是不是以 `dx_` 开头，然后重启。 |
| `call` 报 `insufficient_balance` 或 `key_budget_exceeded` | 余额或这把 Key 的预算不够这一次的价格。没有扣费。 | 让它跑一次 `account`，然后充值或者调高这把 Key 的预算。 |

## 全部客户端

- [在 Claude Code 里用 DataXAPI](claude-code.md)
- [在 Cursor 里用 DataXAPI](cursor.md)
- [在 Codex 里用 DataXAPI](codex.md)
- [在 Cherry Studio 里用 DataXAPI](cherry-studio.md)
- [在 Trae 里用 DataXAPI](trae.md)
- [在扣子 Coze 里用 DataXAPI](coze.md)
- [在 Dify 里用 DataXAPI](dify.md)
- [在 ChatGPT 里用 DataXAPI](chatgpt.md)
- [在 Claude 里用 DataXAPI](claude.md)
- [在飞书里用 DataXAPI](feishu.md)
- [MCP 服务](https://dataxapi.com/zh/mcp/?ref=gh-answers)
- [agent 自己接入时读的那一页](https://dataxapi.com/zh/agents/?ref=gh-answers)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/integrations/n8n/?ref=gh-answers)
