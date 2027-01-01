# 在 WorkBuddy 里用 DataXAPI

让 WorkBuddy 读到 94 个平台的公开数据。填一次 4 项配置：5 个工具，546 个接口，一次 $0.0003 起，失败的调用不收费。能不能让 WorkBuddy 查小红书、抖音？可以：接上以后它直接读公开数据，三步接好。

更新于 2026-12-29

## 一条命令接好 WorkBuddy

装好 Node.js 20 或更新版，把 WorkBuddy 打开过一次再退出，然后在终端运行（Windows 按 Win + R 输入 cmd 打开）：

```bash
npx -y dataxapi connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key；还没有账户的，在那一步注册，免费试用。旧配置先备份，只加 DataXAPI 这一项。重开 WorkBuddy，直接提问。

想撤销，运行 `npx -y dataxapi connect --undo`

WorkBuddy 要连的地址：`https://api.dataxapi.com/mcp`. 一个地址，一个请求头：把你的 API Key 作为 Bearer Token。

## 不用 MCP，直接用 Python 调 REST API

让助手把下方代码保存为 search.py。在本机设置环境变量 DATAXAPI_API_KEY，不要把 Key 发进对话。只想免费验证脚本的 Key，可用同一把 Key 作为 Bearer 凭证请求 GET /v1/account，只看 HTTP 状态码，200 表示验证通过，不输出响应正文。运行 python3 search.py 会用标准库依次搜索公众号文章、抖音视频和小红书笔记，各取一页，三次合计 $0.0600。

```python
import json, os
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

key = os.environ["DATAXAPI_API_KEY"]
paths = ["/v1/wechat/posts/search",
         "/v1/douyin/videos/search",
         "/v1/xiaohongshu/notes/search"]
for path in paths:
    params = {"query": "露营装备"}
    if path == paths[0]:
        params["type"] = "article"
    url = "https://api.dataxapi.com" + path + "?" + urlencode(params)
    try:
        with urlopen(Request(url, headers={"Authorization": "Bearer " + key}), timeout=60) as response:
            items = json.load(response)["data"]["items"]
        print(path, [(p.get("title") or p.get("text"), p.get("url")) for p in items[:1]])
    except HTTPError as error:
        print(path, error.code)
```

每个平台只打印第一条的标题或文案和链接。空页显示 []，HTTP 报错显示状态码。仅查公开内容，不能读取私信和账号后台。翻页和详情另计。

[查看机器价目](https://dataxapi.com/prices.json)

## 接入步骤

在 WorkBuddy 里三步。步骤照这个客户端自己的文档写的。

1. 打开添加 MCP 服务的地方：WorkBuddy：插件 → MCP 服务器 → 配置 MCP，或者编辑 ~/.workbuddy/mcp.json，加到 mcpServers 下面

2. 把这几项填上：照这里写的填。Key 是填进客户端、由它保管的。

| 字段 | 填什么 |
| --- | --- |
| 名称 | dataxapi |
| type | streamableHttp |
| url | https://api.dataxapi.com/mcp |
| headers | Authorization：Bearer 加空格加你的 API Key |

3. 保存，然后让它列出工具：应该是下面这五个。

- 个人服务器写在 ~/.workbuddy/mcp.json，项目配置在项目内的 .workbuddy/mcp.json。把带密钥的配置留在个人目录。在 mcpServers.dataxapi 下并排写 type、url、headers。把 Authorization 放在 headers 里面。
- 连接灯为红色时，先核对服务地址和 headers 所在层级，再检查是否误用了另一个项目的配置。列出工具后，在同一连接核授权。遇到 401，检查 Bearer 和 Key 之间的空格。
- 从生效文件的 mcpServers 删除 dataxapi 这一项，其他项目要继续使用时保留它们各自的设置。若专用 Key 也不再使用，在控制台停用。

[WorkBuddy 配置文件位置（2026-12-31 核对）](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide)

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

## 在 WorkBuddy 里的几个提示

- **给它单独一把 Key.** 在控制台建一把叫“WorkBuddy”的 Key，设好每天的预算。预算用完，调用就停，账户里别的不受影响。
- **让不花钱的工具免确认.** 如果 WorkBuddy 运行工具前会先问你，放行 `find`、`describe`、`read_more` 和 `account`。想逐笔确认扣费，就让 `call` 保持“询问”。
- **返回放得进上下文.** DataXAPI 的返回在约 20 KB 处按条目截断，并写明怎么往下读；剩下的用 `read_more` 取，不扣费。
- **给每次调用设最高价.** 让它每次调用都带 `max_price`。可能超过这个价的调用，在扣费前就被拒绝。

## 在 WorkBuddy 里要知道的

- 保存后看服务器旁边的状态标记。一直是红色，就把 `type` 改成 `http` 试试。
- 带 Key 的配置文件不要提交到代码仓库。

### 第一次调用

问它：“用 DataXAPI 列出这个公众号最近的文章。”报 401 就检查 Key 和前面的 Bearer。

照 WorkBuddy 自己的文档写，读取于 2026-11-04。菜单位置会变，和对方页面不一致时以对方为准。

- https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide

## 遇到问题时

| 你看到的 | 原因 | 怎么办 |
| --- | --- | --- |
| WorkBuddy 里看不到 DataXAPI 的工具 | 加配置之前 WorkBuddy 就已经开着了，或者地址和上面的不一样。 | 核对一下配置，然后把 WorkBuddy 退出再打开。 |
| `find` 能用，`call` 报 `unauthorized` | Key 没有从 WorkBuddy 送到服务端。两个不要 Key 的工具照常能用。 | 看看 Key 是不是放在配置读取的那个地方、是不是以 `dx_` 开头，然后重启。 |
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

按目录修订号 7dca118fb25c8e0c、价目版本 197生成。 [网页版](https://dataxapi.com/zh/integrations/workbuddy/?ref=gh-answers)
