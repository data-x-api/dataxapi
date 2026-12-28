# 飞书多维表格怎么同步公众号文章数据

在多维表格的自动化里加一步“发送 HTTP 请求”，调 DataXAPI：表里新增一行文章链接，就取回标题、阅读和点赞写回这一行，文章 $0.02、互动数 $0.02。飞书说明这一步面向开发者；文章列表在这里拆不成多行。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三步

1. 建一张表，放文章链接字段，再放标题、阅读、点赞字段。链接用带 `__biz`、`mid`、`idx`、`sn` 的长链接，互动数接口只收这种。

2. 建一个新增记录时运行的自动化，加“发送 HTTP 请求”：方法 GET，URL 填 `https://api.dataxapi.com/v1/wechat_mp/articles/metrics`，查询参数 `url` 引用链接字段，请求头 `Authorization` 填 `Bearer` 加空格加 Key。响应体按 JSON 解析。

3. 再加一步修改记录，把 `data.item.metrics.views`、`data.item.metrics.likes` 写进对应字段。要标题和正文，再发一次请求到 `https://api.dataxapi.com/v1/wechat_mp/articles/get`，取 `data.item.title`、`data.item.text`。阅读数很高时可能是下限，返回里的 `approximate` 会标出来。

## 飞书这边的限制

按飞书帮助中心，在文末日期核对。

| 限制 | 对这件事的影响 |
| --- | --- |
| URL 不支持带查询参数 | `url` 要单独填在查询参数里 |
| 数组只能整体引用 | 一个号的文章列表在这里拆不成多行。可以用 n8n 或脚本取，再用飞书开放平台写进表 |
| 定时触发时不支持引用之前步骤的数据 | 写回这一步适合用记录变更触发，不适合定时触发 |
| 响应时长上限 60 秒 | 超时后结果回不到表里，可以在控制台查这次调用 |
| 每月运行次数按企业计算 | 不同版本次数不同，先算好行数 |

## 算一下

50 篇文章，每篇取标题和互动数，是 100 次，每次 $0.02，$2。失败不收费。Key 写在自动化里，记得给它设每日上限。步骤按文末日期的飞书文档写，界面上的叫法以实际为准。

所在企业开通了飞书 aily（豆包工作伙伴）的话，也可以把 `https://api.dataxapi.com/mcp` 加成智能体的自定义 MCP 服务，直接用话问，不用配表格步骤。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.articles.metrics` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 赞 | 2,235 |
| 评论 | 6 |
| 分享 | 9,041 |
| 收藏 | 97 |
| 推荐（原在看，full） | 605 |
| 阅读 | ≥ 100,001 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [飞书帮助中心：多维表格自动化发送 HTTP 请求](https://www.feishu.cn/hc/zh-CN/articles/410063847664)
- [飞书帮助中心：在自动化流程操作中引用内容](https://www.feishu.cn/hc/zh-CN/articles/658874173365)
- [飞书帮助中心：多维表格自动化流程和每月运行次数](https://www.feishu.cn/hc/zh-CN/articles/665088655709)

## 接着看

- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- [公众号历史读完后，每天只取新文章怎么做：去重和算账](wechat-backfill-then-new-articles.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](skill-feishu-cli-write-base.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-feishu-base/
