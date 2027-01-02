# 在扣子 Coze 里用 DataXAPI

让扣子 Coze 读到 94 个平台的公开数据。填一次 5 项配置：5 个工具，544 个接口，一次 $0.0003 起，失败的调用不收费。能不能让扣子 Coze 查小红书、抖音？可以：接上以后它直接读公开数据，三步接好。

更新于 2026-12-29

扣子 Coze 要连的地址：`https://api.dataxapi.com/mcp`. 一个地址，一个请求头：把你的 API Key 作为 Bearer Token。

## 接入步骤

在扣子 Coze 里三步。步骤照这个客户端自己的文档写的。

1. 打开添加 MCP 服务的地方：登录 TRAE 编程轻量版（原扣子编程），在首页右上角点“回到旧版”进低代码项目 → 选工作空间 → 左侧“资源库”→ 右上角“+资源”→“插件”，类型选 MCP；建好、发布后在智能体或工作流里添加这个插件

2. 把这几项填上：照这里写的填。Key 是填进客户端、由它保管的。

| 字段 | 填什么 |
| --- | --- |
| 插件 URL | https://api.dataxapi.com/mcp |
| 授权方式 | Service → Service token / API key |
| 位置 | Header |
| Parameter name | Authorization |
| Service token / API key | Bearer 加一个空格，再加你的 API Key |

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

## 在扣子 Coze 里的几个提示

- **给它单独一把 Key.** 在控制台建一把叫“扣子 Coze”的 Key，设好每天的预算。预算用完，调用就停，账户里别的不受影响。
- **让不花钱的工具免确认.** 如果扣子 Coze 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在扣子 Coze 里要知道的

- coze.cn 改名了：扣子现在叫 TRAE 轻量版，扣子编程叫 TRAE 编程轻量版，这里的步骤是后者的低代码项目。TRAE 轻量版的网页和桌面端另有“扩展 → MCP → 添加自定义 MCP”，粘贴带 `url` 的 JSON；那一页没写能不能带请求头。coze.com 的文档里没有 MCP 类型的插件。
- 整个插件共用一把 Key，谁用这个插件都花这把 Key 的钱：只自己用，不要上架商店，并给这把 Key 设每天的上限。
- 保存后先在试运行里跑一个工具（`find` 不收费），再发布；发布后才能加到智能体里。

### 第一次调用

把插件加到智能体里，在对话里问：“用 DataXAPI 查一下小红书上‘防晒’的热门笔记。”

照扣子 Coze 自己的文档写，读取于 2026-12-25。菜单位置会变，和对方页面不一致时以对方为准。

- https://docs.coze.cn/guides_create_a_plugin_based_on_mcp
- https://docs.coze.cn/mcp
- https://www.coze.com/open/docs/guides/plugin

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| 扣子 Coze 里看不到 DataXAPI 的工具 | 加配置之前扣子 Coze 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把扣子 Coze 退出再打开。 |
| `find` 能用，`call` 报 `unauthorized` | Key 没有从扣子 Coze 送到服务端。两个不要 Key 的工具照常能用。 | 看看 Key 是不是放在配置读取的那个地方、是不是以 `dx_` 开头，然后重启。 |
| `call` 报 `insufficient_balance` 或 `key_budget_exceeded` | 余额或这把 Key 的预算不够这一次的价格。没有扣费。 | 让它跑一次 `account`，然后充值或者调高这把 Key 的预算。 |

## 全部客户端

- [在 Claude Code 里用 DataXAPI](claude-code.md)
- [在 Cursor 里用 DataXAPI](cursor.md)
- [在 Codex 里用 DataXAPI](codex.md)
- [在 n8n 里用 DataXAPI](n8n.md)
- [在 Cherry Studio 里用 DataXAPI](cherry-studio.md)
- [在 Trae 里用 DataXAPI](trae.md)
- [在 Dify 里用 DataXAPI](dify.md)
- [在 ChatGPT 里用 DataXAPI](chatgpt.md)
- [在 Claude 里用 DataXAPI](claude.md)
- [在飞书里用 DataXAPI](feishu.md)
- [MCP 服务](https://dataxapi.com/zh/mcp/?ref=gh-answers)
- [agent 自己接入时读的那一页](https://dataxapi.com/zh/agents/?ref=gh-answers)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/integrations/coze/?ref=gh-answers)
