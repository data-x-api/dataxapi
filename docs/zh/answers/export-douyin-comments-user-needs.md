# 抖音评论怎么批量导出，挖用户需求

先列出视频，一页页取每条的评论，把表交给 AI 按需求归类。取一个账号的一页视频，再取这 20 条各 5 页评论，共 101 次调用，每次 $0.002，$0.202，约 2,000 条评论。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间 | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么做

选视频：账号的用 `douyin.users.videos.list`，话题的用 `douyin.videos.search`，每页约 8 条、$0.02。然后对每条视频跑 `dataxapi run comments platform=douyin id=视频编号 pages=5 --out comments.csv`，写出一张表：评论编号、正文、评论者、点赞、回复数、时间。一轮最多 10 页。

再问 AI：“读这些评论，列出大家在问什么、想要什么，比如‘有没有’‘哪里买’‘能不能’，每类写出现次数和一句原话。”接好 DataXAPI 的话，一句话就能从头做到尾。

## 要知道的

每页是一次调用。回复要另调 `douyin.comments.replies.list`，约 20 条 $0.002。失败不收费。评论者昵称属于个人信息，分享时去掉。

## 按话题取样：搜一页，挑点赞最高的几条，每条取几页

想听一个话题下大家在说什么，而不是只看一个账号：用 `douyin.videos.search` 搜这个话题的 M 种说法（说法传 `query`），每种 1 页。把视频合在一起，同一个 `id` 只留一条，跳过 `metrics.comments` 为 0 的，在搜到的这些里按 `metrics.likes` 从高到低留前 N 条。每条再用 `douyin.videos.comments.list` 取 K 页评论：视频编号传 `id`，下一页把 `page.next_cursor` 作为 `cursor` 传，每页约 20 条。

最多 M + N × K 次调用，预算上限 = M × $0.02（每页搜索）+ N × K × $0.002（每页评论），提前停下就更少。1 种说法、前 5 条、各 2 页最多 11 次，$0.04，按每页约 20 条取满 10 页约 200 条评论；3 种说法最多 13 次，$0.08。

停在哪：一条视频取满 K 页、`page.has_more` 为 false、或某页没有评论，就换下一条；N 条都取完就停。搜到的有评论的视频不够 N 条，就按实际条数交，不再往后翻搜索页凑数。整批的上限用 `POST /v1/runs` 开一轮额度：`max_amount` 写上面算出的预算上限（字符串，如 `0.04`），`max_calls` 写 M + N × K（重试也算一次，要重试就多留几次），`task_id`、`task_revision` 是自己起的两个标签，以字母或数字开头，比如 `douyin-sample` 和 `2026-12-18`。它返回 `data.run_id`，每次调用放在请求头 `X-Run-Id` 里；一轮默认一小时有效，可用 `ttl_seconds` 延长。单次调用用 `X-Max-Price` 封顶。

去重：视频按 `id`，评论按评论自己的 `id`，都当文字存：这些编号太长，转成数字（表格软件、JavaScript）会变。每行带上视频编号和取数时间；下次再取同一个话题，只把表里还没有的评论 `id` 加进去。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.videos.comments.list` 在 2026-10-16 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| …终于有人能懂我设计的意义 | 酒… | 11,209 | 1 | 2026-10-10 07:45 |
| 好聪明呀，瞬间赋予了灵魂… | 🎻… | 2,656 | 1 | 2026-10-10 07:43 |
| 此时的设计师：你看，终于有人能懂… | 浩… | 2,937 | 1 | 2026-10-10 07:44 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音数据怎么导出？](export-douyin-data.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](douyin-mcp.md)
- [小红书 Skill、抖音 Skill 怎么接](xiaohongshu-douyin-skill.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-douyin-comments-user-needs/
