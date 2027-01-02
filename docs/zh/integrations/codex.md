# 在 Codex 里用 DataXAPI

让 Codex 读到 94 个平台的公开数据。贴一段提示词，它自己接好：5 个工具，544 个接口，一次 $0.0003 起，失败的调用不收费。能不能让 Codex 查小红书、抖音？可以：接上以后它直接读公开数据，三步接好。

更新于 2026-12-29

## 一条命令接好 Codex

装好 Node.js 20 或更新版，把 Codex 打开过一次再退出，然后在终端运行（Windows 按 Win + R 输入 cmd 打开）：

```bash
npx -y dataxapi connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key；还没有账户的，在那一步注册，免费试用。旧配置先备份，只加 DataXAPI 这一项。重开 Codex，直接提问。

想撤销，运行 `npx -y dataxapi connect --undo`

把这段话贴进 Codex：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

Codex 会去读那一页，当场就能取数，再把连接存好。提示词里有你的 Key，别发到公开的地方。

## 或者手动配

手动配置时，启动 Codex 的进程需要读到 DATAXAPI_API_KEY。登录命令行工具不会设置这个变量。写入前先检查已有配置。

1. 把 Key 放进环境变量：在本机为启动 Codex 的进程设置变量。别把 Key 提交到代码仓库，也别贴到公开的地方。

```bash
export DATAXAPI_API_KEY="dx_…"
```

2. 加上这个服务：一条命令，或者把同样的内容写进 `~/.codex/config.toml`。

使用 setup 命令前，在 Node.js 20 或更高版本下运行 npm install -g dataxapi，也可以用 npx dataxapi 代替 dataxapi。客户端进程要能读到 DATAXAPI_API_KEY。

```bash
dataxapi setup --client codex
```

```toml
[mcp_servers.dataxapi]
url = "https://api.dataxapi.com/mcp"
bearer_token_env_var = "DATAXAPI_API_KEY"
```

3. 重启 Codex：然后让它列出 DataXAPI 的工具，应该是下面这五个。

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

## 在 Codex 里的几个提示

- **给它单独一把 Key.** 在控制台建一把叫“Codex”的 Key，设好每天的预算。预算用完，调用就停，账户里别的不受影响。
- **让不花钱的工具免确认.** 如果 Codex 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在 Codex 里要知道的

- 浏览器授权与手动密钥配置二选一。用浏览器授权时，先确认没有同名配置，再运行 `codex mcp add dataxapi --url https://api.dataxapi.com/mcp`。没有自动弹出授权时再运行 `codex mcp login dataxapi`。这条路径不要加 bearer_token_env_var。

### 第一次调用

在终端里启动 Codex，问：“用 DataXAPI 取这条抖音视频的评论”，后面贴上链接。它请求调用 `call` 时点批准。

照 Codex 自己的文档写，读取于 2026-10-29。菜单位置会变，和对方页面不一致时以对方为准。

- https://learn.chatgpt.com/docs/extend/mcp?surface=cli

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| Codex 里看不到 DataXAPI 的工具 | 加配置之前 Codex 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把 Codex 退出再打开。 |
| `find` 能用，`call` 报 `unauthorized` | Key 没有从 Codex 送到服务端。两个不要 Key 的工具照常能用。 | 看看 Key 是不是放在配置读取的那个地方、是不是以 `dx_` 开头，然后重启。 |
| `call` 报 `insufficient_balance` 或 `key_budget_exceeded` | 余额或这把 Key 的预算不够这一次的价格。没有扣费。 | 让它跑一次 `account`，然后充值或者调高这把 Key 的预算。 |

## 全部客户端

- [在 Claude Code 里用 DataXAPI](claude-code.md)
- [在 Cursor 里用 DataXAPI](cursor.md)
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

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/integrations/codex/?ref=gh-answers)
