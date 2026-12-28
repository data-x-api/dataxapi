# 社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？

先换返回干净的接口，再只取要的字段。AI 通过 DataXAPI 读到的比平台原始 JSON 少 95% 的 token；再加 view: "compact"，一页 20 条抖音评论只要 2,996 token。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么会塞满？

很多数据接口把平台的原始 JSON 原样转给你。那是平台给自家界面用的格式，一条内容就带几十个用不上的字段。一页 30 条 TikTok 视频搜索结果，原始 JSON 是 91.9 万 token，超过多数模型的上下文窗口，AI 读不完，只能截断或报错。

## 四个办法

从效果最大的开始。

| 办法 | 怎么做 | 效果 |
| --- | --- | --- |
| 换干净的返回 | 通过 DataXAPI 的 MCP 读 | 那页 TikTok 搜索降到 5,767 token |
| 直接调接口时只留核心字段 | `view: "compact"` | JSON 降到 5,963 token |
| 点名要的字段 | `fields: ["text", "metrics.likes"]` | 只回你点名的 |
| 少拿几条、分页读 | 支持 `limit` 的列表接口用它，下一页用 `page.next_cursor` | 一次只进一页 |

## DataXAPI 的返回干净在哪？

只回定义好的字段：每个接口的字段在接口页上逐个列出，平台给自己界面用的样式、埋点、多套尺寸的图片地址一律不带。

所有平台同一套字段名：作者在 `author`，点赞、评论、播放在 `metrics`，时间是 ISO 8601 的 UTC 时间 `published_at`，翻页用 `page.next_cursor`。抖音换成小红书，AI 不用重新理解一遍结构。

平台不给的字段明说：`meta.unavailable` 列出这次没有的字段和原因，AI 不会把缺的值当成 0 去猜。

## 在 MCP 里怎么用？

接好后，AI 调 `call` 时可以自己带上 `view` 和 `fields`。一次返回太长时，MCP 会截断并告诉 AI，`read_more` 免费读后面的部分。结果保留 24 小时，凭请求号换个档位再读，不扣费。

## 这些数字怎么来的？

怎么算的：每个接口取一份录制的真实返回（接口页上的那份）。原始 JSON 是平台接口返回的原样；DataXAPI JSON 是直接调接口拿到的默认返回，`meta`、计费信息都算在内；AI 读到的是 MCP 交给模型的文本（精简档，带第一行的说明）。用 GPT-4o 的 o200k 分词器数，2026-11-06 统计。少数本来只有几个数字的接口（阅读数、转写这类），加上统一的外壳后反而多几十到几百 token。

| 一次调用 | 条数 | 平台原始 JSON | DataXAPI JSON | AI 经 MCP 读到 | AI 读到的少 |
| --- | --- | --- | --- | --- | --- |
| 抖音视频搜索 | 7 | 18.7 万 | 2,329 | 1,622 | 99% |
| TikTok 视频搜索 | 30 | 91.9 万 | 1.1 万 | 5,767 | 99% |
| 微博搜索 | 9 | 14.5 万 | 2,715 | 1,530 | 99% |
| 快手视频搜索 | 10 | 10 万 | 2,248 | 1,521 | 98% |
| 小红书笔记搜索 | 15 | 5.1 万 | 1 万 | 3,600 | 93% |
| 抖音视频评论 | 20 | 2.3 万 | 4,403 | 2,978 | 87% |
| 小红书笔记详情 | 1 | 9,619 | 1,442 | 417 | 96% |
| 公众号文章正文 | 1 | 7,198 | 949 | 686 | 90% |
| 视频号视频搜索 | 10 | 8,252 | 2,668 | 1,476 | 82% |
| B站视频搜索 | 20 | 1 万 | 4,576 | 3,325 | 67% |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# TikTok 视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`tiktok.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测](social-media-api-token-benchmark.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](chinese-social-media-brand-monitoring.md)
- [BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据](bettafish-data-source.md)
- [用户口碑怎么批量取？小红书、抖音评论和电商评价](product-reviews-chinese-social-media.md)
- [小红书 Skill、抖音 Skill 怎么接](xiaohongshu-douyin-skill.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/api-response-too-many-tokens/
