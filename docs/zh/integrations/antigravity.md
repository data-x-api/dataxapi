# 在 Antigravity 里用 DataXAPI

让 Antigravity 读到 94 个平台的公开数据。填一次 1 项配置：5 个工具，544 个接口，一次 $0.0003 起，失败的调用不收费。能不能让 Antigravity 查小红书、抖音？可以：接上以后它直接读公开数据，三步接好。

更新于 2026-12-29

Antigravity 要连的地址：`https://api.dataxapi.com/mcp?ch=antigravity`. 一个地址，一个请求头：把你的 API Key 作为 Bearer Token。

## 接入步骤

在 Antigravity 里三步。步骤照这个客户端自己的文档写的。

1. 打开添加 MCP 服务的地方：Antigravity 编辑器：智能体面板顶部的 … → MCP Servers → Manage MCP Servers → View raw config，打开 mcp_config.json。文件是空的就整段粘贴下面的 JSON；已经有 mcpServers 的，只把其中的 dataxapi 这一项并进去，别的服务留着。把“你的 API Key”换成自己的 Key，保留前面的 Bearer 和空格，保存

2. 把这几项填上：照这里写的填。Key 是填进客户端、由它保管的。

| 字段 | 填什么 |
| --- | --- |
| JSON | {"mcpServers":{"dataxapi":{"serverUrl":"https://api.dataxapi.com/mcp?ch=antigravity","headers":{"Authorization":"Bearer 你的 API Key"}}}} |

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

## 在 Antigravity 里的几个提示

- **给它单独一把 Key.** 在控制台建一把叫“Antigravity”的 Key，设好每天的预算。预算用完，调用就停，账户里别的不受影响。
- **让不花钱的工具免确认.** 如果 Antigravity 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在 Antigravity 里要知道的

- 不需要抖音、TikTok、小红书等平台的账号：Antigravity 通过 DataXAPI 读公开数据，调用要 DataXAPI 的 Key（或者下面说的登录授权）。
- Antigravity 命令行（agy）一条命令就加好：`agy mcp add -H "Authorization: Bearer 你的 API Key" dataxapi "https://api.dataxapi.com/mcp?ch=antigravity"`（参数要写在名字前面）。再跑 `agy mcp list`，dataxapi 显示 enabled 说明配置加上了；Key 对不对，看第一次调用 `account` 能不能返回余额。
- 不用 Key、改用登录授权：地址写不带 `?ch=` 的 `https://api.dataxapi.com/mcp`（Antigravity 会核对地址和服务端声明的一致），去掉 `headers`。然后在应用的 MCP Servers 里点这个服务旁边的 Authenticate（命令行里输入 `/mcp` 选 Authenticate），在浏览器里登录 DataXAPI 并批准，复制授权码，粘到 Enter authorization code 里点 Submit（命令行里直接粘到终端）。之后的调用从这个账户的余额扣。
- `~/.gemini/config/mcp_config.json` 对所有项目生效；项目里的 `.agents/mcp_config.json` 只对这个项目生效。Key 是明文写在文件里的，这个文件不要提交到代码仓库。
- Antigravity 的远程服务只支持 Streamable HTTP，地址写在 `serverUrl`（写 `url` 也认）；旧的 HTTP+SSE 传输和 `httpUrl`、`sseUrl` 字段不支持。
- 2026-12-10 用 Antigravity 命令行、请求头带 Key 实测：列出 `find`、`describe`、`call`、`read_more`、`account` 五个工具，用 `find` 搜 “tiktok account recent videos”，第一个就是 `tiktok.users.videos.list`。

### 第一次调用

在智能体对话里先问：“用 DataXAPI 的 account 工具看一下我的余额。”这一步不收费；能返回余额就说明 Key（或登录授权）生效了，报 `unauthorized` 或 401 就检查 Key 和前面的 `Bearer `。再问：“用 DataXAPI 列出这个公众号最近的文章”，后面写上公众号名。

照 Antigravity 自己的文档写，读取于 2026-12-10。菜单位置会变，和对方页面不一致时以对方为准。

- https://antigravity.google/docs/mcp

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| Antigravity 里看不到 DataXAPI 的工具 | 加配置之前 Antigravity 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把 Antigravity 退出再打开。 |
| `find` 能用，`call` 报 `unauthorized` | Key 没有从 Antigravity 送到服务端。两个不要 Key 的工具照常能用。 | 看看 Key 是不是放在配置读取的那个地方、是不是以 `dx_` 开头，然后重启。 |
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
- [在 Claude 里用 DataXAPI](claude.md)
- [在飞书里用 DataXAPI](feishu.md)
- [MCP 服务](https://dataxapi.com/zh/mcp/?ref=gh-answers)
- [agent 自己接入时读的那一页](https://dataxapi.com/zh/agents/?ref=gh-answers)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/integrations/antigravity/?ref=gh-answers)
