# n8n 怎么自动采集公众号文章

有两种接法。按固定时间跑，用 HTTP Request 节点调 DataXAPI 的文章列表接口，每个号查一次 $0.02。要让 AI 决定读什么，用 MCP Client Tool 节点接 https://api.dataxapi.com/mcp。10 个号每天查一次，一个月 $6，不用微信号，也不用扫码。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 最快：直接导入模板

下载[工作流文件](https://dataxapi.com/templates/n8n-wechat-articles.json)，在 n8n 新建工作流后选 Import from File。把 HTTP Request 节点里的 `id` 换成公众号的原始 ID，再新建一个 Bearer Auth 凭证，只填你的 Key。它每天 9 点跑一次，每篇文章一条。

## 定时跑：HTTP Request 节点

1. Schedule Trigger：设定什么时候跑。

2. HTTP Request：方法 GET，URL 填 `https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list`。打开 Send Query Parameters，`id` 填公众号原始编号。Authentication 选通用凭证里的 Bearer Auth，Token 只填 Key 本身。

3. Split Out：Field to Split Out 填 `data.items`，每条就有 `id`、`title`、`url`、`published_at`。用 `id` 和存下的比对，留下新的。

4. 要全文，再加一个 HTTP Request：`https://api.dataxapi.com/v1/wechat_mp/articles/get`，`url` 填 `{{ $json.url }}`，每篇 $0.02。只知道名字，用 `wechat.accounts.search` 查一次原始编号。

## 让 AI 选：MCP Client Tool 节点

在 AI Agent 节点下挂 MCP Client Tool 节点。Endpoint 填 `https://api.dataxapi.com/mcp`，Server Transport 选 HTTP Streamable，Authentication 选 Bearer Auth，Token 只填 Key 本身。然后从聊天触发器问：“用 DataXAPI 列出这个号最新的文章并总结。”模型的费用另算。

## 一个月多少钱

10 个号每天查一次是 300 次，每次 $0.02，$6。60 篇新文章取全文加 $1.2，共 $7.2。失败不收费。记得在控制台给这把 Key 设每日上限。步骤按文末日期的 n8n 文档写，界面以你的版本为准。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.accounts.articles.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 文章链接（已脱敏） | 作者 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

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

- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章怎么自动存进 Obsidian](wechat-articles-to-obsidian.md)
- [扣子怎么接公众号数据](wechat-official-account-coze.md)
- [Dify 怎么接公众号数据（MCP）](wechat-official-account-dify.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-n8n/
