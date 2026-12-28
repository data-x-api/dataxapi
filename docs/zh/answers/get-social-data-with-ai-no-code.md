# 不写代码，怎么让 AI 帮你取公众号、小红书、抖音数据（可复制的话）

先看 1 件事：你的 AI 能不能加工具。能加（Claude Code、Cursor、Codex 这类），贴一句话它自己接好；只能聊天的，让它写一个你电脑上运行的小脚本。一次调用 $0.002 起，失败不收费。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## AI 能加工具

注册后复制你的 Key，贴这句话：“读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。”把 dx_… 换成你自己的 Key。

## AI 只能聊天

它自己调不了，但能替你写脚本。贴这段话，里面没有 Key：“我要用 DataXAPI 把 ＿＿ 的数据导出成表格，接口说明在 https://dataxapi.com/agents.md 。你不能直接调用，请给我写一个在我电脑上运行的 Python 脚本，Key 从环境变量 DATAXAPI_API_KEY 读，结果存成 CSV，并告诉我怎么运行、最多花多少钱。”

不要把 Key 贴进聊天窗口，脚本会从你的电脑上读。

## 可以直接这样说

每句后面加一句“开始前先告诉我要调几次、花多少钱”，花多少由你定。

| 想要什么 | 这样说 | 每次 |
| --- | --- | --- |
| 一个公众号的历史文章 | “把这个公众号最近 100 篇文章的标题、链接、发布时间导出成表格：＿＿” | $0.02 |
| 同行最近发了什么 | “列出这 5 个公众号这周发的文章和阅读数：＿＿” | $0.02 |
| 用户在抱怨什么 | “读这几篇小红书笔记的评论，把抱怨按出现次数排序：＿＿” | $0.02 |
| 一个词的热度 | “看这个词最近 30 天的抖音指数变化：＿＿” | $0.006 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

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

## 接着看

- [千问办公怎么查小红书、抖音、公众号的数据？加一个连接器](qwenwork-social-media-data.md)
- [给 AI agent 用的社媒数据 MCP 有哪些？WorkBuddy、豆包、千问办公、扣子、Dify 都能接的那种](social-media-data-mcp-for-ai-agents.md)
- [在 Claude Code、Codex 里怎么取抖音、公众号、小红书数据？](claude-code-codex-china-social-data.md)
- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](skill-feishu-cli-write-base.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/get-social-data-with-ai-no-code/
