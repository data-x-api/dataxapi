# Dify 怎么接公众号数据（MCP）

有 2 种接法：在 Dify 的集成（Integrations）、工具（Tools）、MCP 里添加 https://api.dataxapi.com/mcp，请求头带 Key，Agent 就能读公众号；或者用工作流的 HTTP 请求节点调文章列表接口，每个号 $0.02。查到一个号、列出文章、读其中 3 篇是 $0.1，模型的费用另算。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 Agent：MCP

1. 在集成（Integrations）、工具（Tools）、MCP 里添加 MCP 服务。Dify 只接 HTTP 传输的服务，这个地址就是。URL 填 `https://api.dataxapi.com/mcp`，Name 填 `DataXAPI`，Server Identifier 填 `dataxapi`。在 Advanced Options 的 Custom Headers 里，`Authorization` 填 `Bearer` 加空格加 Key。

2. 建一个 Agent 应用，或在工作流里加 Agent 节点，工具选 DataXAPI。然后问：“用 DataXAPI 找到这个公众号，列出最新的文章，总结其中 3 篇。”

Server Identifier 定了就别改：Dify 的应用靠它找这个服务，改了之后用到它的应用里工具就不能用了。Custom Headers 是 Dify 1.9.0 才有的，自部署的版本更低就没有这一项。工作区里谁用这个服务都花这把 Key 的钱，记得给它设每日上限。

## 流程固定：HTTP 请求节点

1. 加一个 HTTP 请求节点：GET `https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list`，参数 `id` 填公众号原始编号。鉴权选 API Key 的 Bearer，填你的 Key。

2. 文章在响应体的 `data.items` 里，每条有 `id`、`title`、`url`、`published_at`。用 `id` 和存下的比对，留下新的。

3. 要全文，再加一个节点：GET `https://api.dataxapi.com/v1/wechat_mp/articles/get`，`url` 填文章链接，每篇 $0.02。只知道名字，用 `wechat.accounts.search` 查一次原始编号。

## 算一下

这样问一次，是一次 `wechat.accounts.search`（$0.02）、一次 `wechat_mp.accounts.articles.list`（$0.02）和三次 `wechat_mp.articles.get`（每次 $0.02），共 $0.1。问 100 次是 $10。固定流程里 5 个号每天查一次，一个月 150 次，$3。Agent 自己决定调几次，所以每次花费可能不同；失败不收费。步骤按 2026-11-04 读到的 Dify 文档写，界面以你的版本为准。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号实时查找连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.accounts.search` 在 2026-11-02 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 原始编号 (id) | 原创文章数 |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [Dify：工具和 MCP](https://docs.dify.ai/en/cloud/use-dify/workspace/tools)
- [Dify：HTTP 请求节点](https://docs.dify.ai/en/cloud/use-dify/nodes/http-request)
- Dify 1.9.0 发布说明：MCP 服务请求头

## 接着看

- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章怎么自动存进 Obsidian](wechat-articles-to-obsidian.md)
- [扣子怎么接公众号数据](wechat-official-account-coze.md)
- [n8n 怎么自动采集公众号文章](wechat-official-account-n8n.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-dify/
