# 小红书 300011、300012、300013 错误码是什么意思

300011、300012、300013 是小红书网页版请求被拒时返回的代码，提示语分别说账号异常、网络连接异常、访问频次异常。除了这些提示语，我们没有查到小红书的公开说明。用数据接口时，请求里没有你的账号和网络，失败不收费。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个代码说了什么

这些提示语来自用户反馈和开源代码，不是小红书给的清单。`IP_BLOCK` 这类名字是开源项目自己的理解，不是小红书的叫法。

| 代码 | 提示语 | 在哪看到的 |
| --- | --- | --- |
| `300011` | 检测到账号异常，请稍后重启试试 | MediaCrawler issue 757，和状态码 461 一起出现。它的客户端把这个代码当作账号的安全限制 |
| `300012` | 网络连接异常，请检查网络设置或重启试试 | xhs 库叫它 `IP_BLOCK`，MediaCrawler 叫它 `IP_ERROR_CODE` |
| `300013` | 访问频次异常，请勿频繁操作或重启试试 | MediaCrawler issue 522，取作者主页时；DouyinLiveRecorder issue 887，取直播信息时 |
| `300015` | 浏览器异常，请尝试关闭/卸载风险插件或重启试试！ | xhs 库叫它 `SIGN_FAULT` |
| `300017` | 访问链接异常 | OpenCLI issue 557：打开笔记页时跳到带这个代码的错误页 |

## 为什么会遇到

你自己的程序或工具带着登录账号、用你的浏览器读小红书时会遇到。提示语里的“重启试试”没有说要改什么，各家反馈里读的内容也不一样。怎么绕过，这里不讲。

## 不想管它们怎么办

用关键词调 `xiaohongshu.notes.search`，或者用链接调 `xiaohongshu.notes.get`，每次 $0.02。你只带 Key，不用账号、Cookie 和代理。按链接读 100 篇笔记是 $2。调用失败会返回报错，不收费，什么时候重试由你定。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/search" \
  --data-urlencode "query=咖啡" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- MediaCrawler issue 757：461 和 300011
- MediaCrawler issue 522：300013
- DouyinLiveRecorder issue 887：300013
- OpenCLI issue 557：300017
- MediaCrawler：小红书客户端代码
- xhs 库（开源项目）：错误定义

## 接着看

- [小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选](best-xiaohongshu-data-api.md)
- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- [小红书数据怎么导出？](export-xiaohongshu-data.md)
- [小红书数据怎么采集？官方后台、插件、爬虫、数据接口怎么选](how-to-collect-xiaohongshu-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-300011-300013-error-codes/
