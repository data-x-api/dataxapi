# 飞书多维表格怎么同步小红书笔记数据

在多维表格的自动化里加一步“发送 HTTP 请求”，调 DataXAPI：表里新增一行笔记链接，就取回标题、点赞、评论、收藏写回这一行，每篇 $0.02。飞书说明这一步面向开发者；搜索结果在这里拆不成多行。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三步

1. 建一张表，放笔记链接字段，再放标题、点赞、评论、收藏字段。链接原样粘贴就行，带 `xsec_token` 或者是分享链接都可以。

2. 建一个新增记录时运行的自动化，加“发送 HTTP 请求”：方法 GET，URL 填 `https://api.dataxapi.com/v1/xiaohongshu/notes/get`，查询参数 `url` 引用链接字段，请求头 `Authorization` 填 `Bearer` 加空格加 Key。响应体按 JSON 解析。

3. 再加一步修改记录，把 `data.item.title`、`data.item.metrics.likes`、`data.item.metrics.comments`、`data.item.metrics.favorites` 写进对应字段。笔记详情没有阅读数，要看 `xiaohongshu.pgy.creators.notes.list`。

## 飞书这边的限制

按飞书帮助中心，在文末日期核对。

| 限制 | 对这件事的影响 |
| --- | --- |
| URL 不支持带查询参数 | `url`、`query` 要单独填在查询参数里 |
| 数组只能整体引用 | 搜索到的笔记在这里拆不成多行。可以用 n8n 或脚本取，再用飞书开放平台写进表 |
| 定时触发时不支持引用之前步骤的数据 | 投放后要刷新数字，用记录变更触发，或者用脚本定时跑 |
| 响应时长上限 60 秒 | 超时后结果回不到表里，可以在控制台查这次调用 |
| 每月运行次数按企业计算 | 不同版本次数不同，先算好行数 |

## 算一下

100 篇笔记各取一次是 100 次，每次 $0.02，$2。失败不收费。Key 写在自动化里，记得给它设每日上限。步骤按文末日期的飞书文档写，界面上的叫法以实际为准。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.get` 在 2026-10-10 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 这画风，很 J-Hope… |
| 作者 | N… |
| 赞 | 927 |
| 评论 | 122 |
| 分享 | 256 |
| 收藏 | 59 |
| 发布时间 (UTC) | 2026-10-09 01:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [飞书帮助中心：多维表格自动化发送 HTTP 请求](https://www.feishu.cn/hc/zh-CN/articles/410063847664)
- [飞书帮助中心：在自动化流程操作中引用内容](https://www.feishu.cn/hc/zh-CN/articles/658874173365)
- [飞书帮助中心：多维表格自动化流程和每月运行次数](https://www.feishu.cn/hc/zh-CN/articles/665088655709)

## 接着看

- [小红书报备的品牌合作笔记怎么识别？](xiaohongshu-sponsored-note-detection.md)
- [小红书笔记搜索排名怎么批量查](xiaohongshu-search-rank-tracking.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [怎么监控小红书博主更新并自动提醒：博主和关键词每天查，有新笔记推到群里](xiaohongshu-creator-keyword-monitor.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-feishu-base/
