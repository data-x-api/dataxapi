# 在 Claude 里用 DataXAPI

可以：在 Claude 里加一个 MCP 地址，就能直接查小红书、抖音、公众号、TikTok 的公开数据，三步接好。登录 DataXAPI 点批准，不用复制 Key：5 个工具，94 个平台 546 个接口，一次 $0.0003 起，失败的调用不收费。

更新于 2026-12-29

Claude 要连的地址：`https://api.dataxapi.com/mcp`. 只要一个地址。登录 DataXAPI 点批准，哪里都不用复制 Key。

## 连接步骤

在 Claude 里三步：填地址，再登录 DataXAPI 点批准，哪里都不用填 Key。步骤照这个客户端自己的文档写的。

1. 打开添加 MCP 服务的地方：网页版或桌面版：Customize → Connectors → + Add → Add custom connector，填名称和 MCP 地址，认证选 Sign in now（团队版和企业版由所有者在 Organization settings → Connectors 里先加）

2. 把这几项填上：只要一个地址。登录 DataXAPI 点批准，哪里都不用复制 Key。

| 字段 | 填什么 |
| --- | --- |
| Name | DataXAPI |
| URL | https://api.dataxapi.com/mcp |
| Authentication | OAuth：登录 DataXAPI 并批准 |

3. 保存，然后让它列出工具：应该是下面这五个。

## 确认账户已授权

列工具和用 find 查价都免费。再用同一 MCP 连接的 account 查询 {"what":"balance"}，能查到余额才算授权成功。不用付费调用来验证。

> 列出 DataXAPI 的工具。

> 列出 DataXAPI 的工具，再用同一 MCP 连接的 account 查询 {"what":"balance"}，只确认是否已授权，不显示余额，不调用付费接口。

DataXAPI 列出了 5 个工具：`find` 按需求找接口，`describe` 看参数和价格，`call` 调用（只有它扣费），`read_more` 在 24 小时内重读结果，`account` 看余额。目录里有 94 个平台的 546 个接口。

## 第一次对话

一个问题、它调了哪几次、每次多少钱。

> 这个公众号最近发了哪些文章？

|  |  |  |
| --- | --- | --- |
| `find({ query: "公众号 最近 文章" })` | 找到 wechat_mp.accounts.articles.list · 微信公众号文章列表 · 一次 $0.0200 | 免费 |
| `call({ capability: "wechat_mp.accounts.articles.list", id: "gh_13c97ab93ce8", max_price: "0.02" })` | 一页约 10 篇文章 · 精简档 | $0.0200 |

2 次工具调用 · 1 次扣费 · $0.0200

## 在 Claude 里的几个提示

- **登录授权.** 只要一个地址。登录 DataXAPI 点批准，哪里都不用复制 Key。
- **让不花钱的工具免确认.** 如果 Claude 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在 Claude 里要知道的

- 免费版只能加 1 个自定义连接器。团队版和企业版只有所有者能加，成员再点 Connect。
- 部分组织还能看到 Request headers（测试功能），可以在 `authorization` 里填 `Bearer ` 加 Key 来代替登录；看不到就用 OAuth 登录。
- 连接器加好后认证方式改不了，要改就删掉重加。

### 第一次调用

在对话框点 + → Connectors 打开 DataXAPI，再问：“用 DataXAPI 查抖音上‘露营装备’的热门视频。”Claude 请求运行工具时选允许。

照 Claude 自己的文档写，读取于 2026-10-29。菜单位置会变，和对方页面不一致时以对方为准。

- https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp
- https://claude.com/docs/connectors/custom/add-unlisted

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| Claude 里看不到 DataXAPI 的工具 | 加配置之前 Claude 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把 Claude 退出再打开。 |
| unauthorized | 连接器尚未授权，或授权已失效。 | 重新连接并在浏览器里批准，再查余额。 |
| `call` 报 `insufficient_balance` 或 `key_budget_exceeded` | 余额或这把 Key 的预算不够这一次的价格。没有扣费。 | 让它跑一次 `account`，然后充值或者调高这把 Key 的预算。 |

## 全部客户端

- [在 Claude Code 里用 DataXAPI](claude-code.md)
- [在 Cursor 里用 DataXAPI](cursor.md)
- [在 Codex 里用 DataXAPI](codex.md)
- [在 n8n 里用 DataXAPI](n8n.md)
- [在 Cherry Studio 里用 DataXAPI](cherry-studio.md)
- [在 Trae 里用 DataXAPI](trae.md)
- [在扣子 Coze 里用 DataXAPI](coze.md)
- [在 Dify 里用 DataXAPI](dify.md)
- [在 ChatGPT 里用 DataXAPI](chatgpt.md)
- [在飞书里用 DataXAPI](feishu.md)
- [MCP 服务](https://dataxapi.com/zh/mcp/?ref=gh-answers)
- [agent 自己接入时读的那一页](https://dataxapi.com/zh/agents/?ref=gh-answers)

---

按目录修订号 7dca118fb25c8e0c、价目版本 197生成。 [网页版](https://dataxapi.com/zh/integrations/claude/?ref=gh-answers)
