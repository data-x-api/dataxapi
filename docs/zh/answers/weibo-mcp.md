# 微博 MCP：在 Claude、Cursor 里查微博和热搜

DataXAPI 的 MCP 服务里有十几个微博接口：实时搜索、微博全文、评论和回复、点赞用户、账号和粉丝、热搜榜。接进 Claude、Cursor 或 ChatGPT 后用一句话查，每次 $0.002，不用你的微博账号。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |
| 按用户编号取一页该用户主页上的微博（原创和转发），新的在前：正文（长微博在这里是截短的）、点赞、评论、转发数、视频播放数等 | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 / 次 |
| 按用户编号取微博用户资料：昵称、简介、头像、是否认证和认证说明、粉丝数、关注数、微博数，主页上的转评赞总数、获赞总数等 | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 / 次 |
| 按微博编号取一条微博：全文（长微博也是全文）、作者、点赞、评论、转发、阅读数（视频微博是播放数）、图片、话题、IP 属地 | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在 AI 里能问微博的什么？

贴微博链接或说关键词都行。

| 你说 | 它调的接口 |
| --- | --- |
| 现在微博上关于某品牌的讨论，按时间列 50 条 | `weibo.posts.search` |
| 这条微博的评论里正面和负面各占多少 | `weibo.posts.comments.list` |
| 热搜榜前 20，每个词点开看最新几条 | `weibo.trends.list`、`weibo.posts.search` |
| 这个账号最近发的 30 条和粉丝数 | `weibo.users.posts.list`、`weibo.users.get` |

## 要知道的

搜索和账号微博里长微博是截短的，要全文用微博详情。只读公开数据，失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 微博评论，$0.002 / 次
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# 微博热搜榜，$0.002 / 次
npx dataxapi call weibo.trends.list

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

- [微博数据接口哪里有？帖子、评论、热搜怎么取](weibo-data-apis.md)
- [微博爬虫被封之后怎么办](weibo-scraper-blocked.md)
- [微博视频的播放量怎么用 API 取？](weibo-video-play-count.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](chinese-social-media-brand-monitoring.md)
- [写论文要采集微博评论、小红书笔记，不会写代码怎么办？](social-media-data-for-thesis-research.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/weibo-mcp/
