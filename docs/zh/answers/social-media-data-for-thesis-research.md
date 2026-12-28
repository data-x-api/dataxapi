# 写论文要采集微博评论、小红书笔记，不会写代码怎么办？

让 AI 替你调接口、整理成表。把 DataXAPI 接进 Claude 或 Cursor，说“把这条微博下的评论导出成表格”，它一页页取、写成 CSV。微博评论一页 $0.002（约 20 条），小红书笔记搜索一页 $0.02。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四步做完

1. 定研究对象：一个话题、事件、品牌，或几条具体的微博、笔记，以及时间范围。

2. 接 AI：注册拿到 Key（免费试用，不用绑卡），把接法那句话贴给 AI。

3. 用大白话让它取：“搜微博上 10 月关于‘预制菜进校园’的帖子，取转发最多的 20 条，再把每条下面的评论都取出来，存成一张表，列：帖子链接、评论内容、点赞数、发布时间、IP 属地。”

4. 拿表去分析：CSV 用 Excel 打开，或导入 SPSS、NVivo、Python 做编码、情感和词频分析。

## 能取到哪些字段？

常用的几种如下，字段名所有平台一致，每个接口页上有一份录制的真实返回。

| 要什么 | 接口 | 字段 |
| --- | --- | --- |
| 按关键词找微博 | `weibo.posts.search` | 正文、作者、转评赞、发布时间 |
| 一条微博的评论 | `weibo.posts.comments.list` | 正文、评论者、点赞数、回复数、发布时间、IP 属地 |
| 按关键词找小红书笔记 | `xiaohongshu.notes.search` | 标题、作者、点赞收藏评论数、发布时间 |
| 一篇笔记的正文和评论 | `xiaohongshu.notes.get`、`xiaohongshu.notes.comments.list` | 正文、话题、图片、评论内容和点赞数 |

## 论文里数据来源怎么写？

每次返回都带取数时间 `meta.fetched_at` 和请求编号 `request_id`。把关键词、时间范围、取数日期和用到的接口记下来，写进研究方法，别人可以照着重做。

只读平台上公开可见的内容。论文里引用评论时，建议隐去用户名和头像。

## 大概多少钱？

按页计费，失败不收费。微博评论一页约 20 条，$0.002 一页；20 条微博各取 5 页评论是 100 次调用。免费试用最多 50 次，小样本先用试用跑通再决定。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 微博评论，$0.002 / 次
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微博实时搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`weibo.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- [n8n 怎么接小红书数据](xiaohongshu-n8n.md)
- [小红书开放平台能拿到笔记和评论吗](xiaohongshu-open-platform-api.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/social-media-data-for-thesis-research/
