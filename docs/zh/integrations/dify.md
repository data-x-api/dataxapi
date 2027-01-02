# 在 Dify 里用 DataXAPI

让 Dify 读到 94 个平台的公开数据。填一次 4 项配置：5 个工具，544 个接口，一次 $0.0003 起，失败的调用不收费。能不能让 Dify 查小红书、抖音？可以：接上以后它直接读公开数据，三步接好。

更新于 2026-12-29

Dify 要连的地址：`https://api.dataxapi.com/mcp`. 一个地址，一个请求头：把你的 API Key 作为 Bearer Token。

## 接入步骤

在 Dify 里三步。步骤照这个客户端自己的文档写的。

1. 打开添加 MCP 服务的地方：集成（Integrations）→ 工具（Tools）→ MCP → 添加 MCP 服务（HTTP）

2. 把这几项填上：照这里写的填。Key 是填进客户端、由它保管的。

| 字段 | 填什么 |
| --- | --- |
| URL | https://api.dataxapi.com/mcp |
| Name | DataXAPI |
| Server Identifier | dataxapi |
| Advanced Options → Custom Headers | Authorization: Bearer 加空格加你的 API Key |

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

## 在 Dify 里的几个提示

- **给它单独一把 Key.** 在控制台建一把叫“Dify”的 Key，设好每天的预算。预算用完，调用就停，账户里别的不受影响。
- **让不花钱的工具免确认.** 如果 Dify 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在 Dify 里要知道的

- 请求头是 Dify 1.9.0 才有的。自部署的版本低于 1.9.0 就填不了 Key，改用 OAuth 登录（动态客户端注册默认打开）。
- 应用靠服务器标识符找到这个服务：保持 `dataxapi`，换工作区也用同一个。
- 请求头里的 Key 是整个工作区共用的：在控制台给它设一个每天的上限。

### 第一次调用

建一个 Agent 应用（或在工作流里加 Agent 节点），工具里选 DataXAPI，在预览里问：“用 DataXAPI 查 B 站‘露营’的热门视频。”

照 Dify 自己的文档写，读取于 2026-10-29。菜单位置会变，和对方页面不一致时以对方为准。

- https://docs.dify.ai/en/cloud/use-dify/workspace/tools#mcp
- https://github.com/langgenius/dify/pull/24760

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| Dify 里看不到 DataXAPI 的工具 | 加配置之前 Dify 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把 Dify 退出再打开。 |
| `find` 能用，`call` 报 `unauthorized` | Key 没有从 Dify 送到服务端。两个不要 Key 的工具照常能用。 | 看看 Key 是不是放在配置读取的那个地方、是不是以 `dx_` 开头，然后重启。 |
| `call` 报 `insufficient_balance` 或 `key_budget_exceeded` | 余额或这把 Key 的预算不够这一次的价格。没有扣费。 | 让它跑一次 `account`，然后充值或者调高这把 Key 的预算。 |

## 全部客户端

- [在 Claude Code 里用 DataXAPI](claude-code.md)
- [在 Cursor 里用 DataXAPI](cursor.md)
- [在 Codex 里用 DataXAPI](codex.md)
- [在 n8n 里用 DataXAPI](n8n.md)
- [在 Cherry Studio 里用 DataXAPI](cherry-studio.md)
- [在 Trae 里用 DataXAPI](trae.md)
- [在扣子 Coze 里用 DataXAPI](coze.md)
- [在 ChatGPT 里用 DataXAPI](chatgpt.md)
- [在 Claude 里用 DataXAPI](claude.md)
- [在飞书里用 DataXAPI](feishu.md)
- [MCP 服务](https://dataxapi.com/zh/mcp/?ref=gh-answers)
- [agent 自己接入时读的那一页](https://dataxapi.com/zh/agents/?ref=gh-answers)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/integrations/dify/?ref=gh-answers)
