# 小红书笔记评论怎么批量导出，分析用户痛点

搜出这个话题的笔记，一页页取每篇的评论，把表交给 AI 按痛点归类。搜一页，再取 20 篇笔记各 3 页评论，共 61 次调用，每次 $0.02，$1.22，约 600 条评论。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按评论编号和它所在的笔记编号取一页回复：正文、回复者、点赞数、发布时间、回复的是哪一条 | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么做

接好 DataXAPI 的 AI，直接说：“在小红书搜这个产品，取前 20 篇笔记各 3 页评论，列出用户在抱怨什么：问题、出现次数、一句原话。”

不用 AI：`xiaohongshu.notes.search` 给笔记；`xiaohongshu.notes.comments.list` 收笔记编号或链接，每页约 10 条，从新到旧，带正文、评论者、点赞、回复数、时间。用 `dataxapi call` 加 `--pages` 和 `--out` 写进文件。`dataxapi run comments` 这个 Skill 能直接出 CSV，但一轮封顶 $0.05，在这里是 2 页。

## 要知道的

这里取的是一级评论。回复要另调 `xiaohongshu.comments.replies.list`，每页约 5 条、$0.02，只取要紧的评论下面的就够。先按点赞排：很多人点赞的抱怨，比只出现一次的更值得看。

评论者昵称属于个人信息，分析和分享时去掉。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书评论回复，$0.02 / 次
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

# 小红书笔记评论连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| “胜利属于最坚韧的… | 茵… | 0 | 0 | 2026-10-11 13:28 |
| 今天我看了… | 王… | 0 | 0 | 2026-10-11 13:26 |
| 麻烦给郑钦文定制一双合脚的鞋，大家都要抵制你啦… | 大… | 0 | 0 | 2026-10-08 02:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么低成本发现小红书上关于自己品牌的负面](spot-xiaohongshu-brand-complaints.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- [n8n 怎么接小红书数据](xiaohongshu-n8n.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-xiaohongshu-comments-pain-points/
