# 微博爬虫被封之后怎么办

不再自己爬，还有 2 条路：微博开放平台的商业数据 API，面向企业接入者，部分收费；或者按次计费的数据接口，比如 weibo.posts.search，一页约 10 条，$0.002。后者用 weibo.posts.comments.list 取评论，一页约 20 条，价钱一样，一把 Key，不用你的账号和 Cookie。DataXAPI 有十几个微博接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 按微博编号取一条微博：全文（长微博也是全文）、作者、点赞、评论、转发、阅读数（视频微博是播放数）、图片、话题、IP 属地 | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 / 次 |
| 按评论编号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间、IP 属地 | [`weibo.comments.replies.list`](../apis/weibo/comments/replies/list.md) | $0.002 / 次 |
| 按用户编号取一页该用户主页上的微博（原创和转发），新的在前：正文（长微博在这里是截短的）、点赞、评论、转发数、视频播放数等 | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 / 次 |
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 微博自己有什么

它的普通 API 列表围绕授权用户：`statuses/user_timeline` 取授权用户发布的微博，`comments/show` 取某条微博的评论。这份列表里我们没有看到按关键词搜微博。

它的商业数据 API 写的是给做数据分析、舆情监控这类服务的企业接入者。REST 列表里有 `search/statuses/limited`（搜索含某关键词的微博）、`search/statuses/historical/create`（检索历史数据）、`comments/show/all`（一条微博的全部评论）。页面说部分收费；我们 2026-11-04 读到的页面没有写价格，其中两页写着 2025 年 5 月更新。

## 原来的功能对应哪个接口

每次都是 $0.002。加 `view=full`，搜索和评论多一个 `ext.ip_location`，搜索还多一个 `ext.text_truncated`，说明这条有没有被截短。

| 功能 | 接口 | 返回什么 |
| --- | --- | --- |
| 关键词搜索，新的在前 | `weibo.posts.search` | 每页约 10 条：正文、作者和粉丝数、点赞、评论、转发、图片、话题 |
| 长微博全文和阅读数 | `weibo.posts.get` | 按编号或链接取一条；`metrics.views` 是阅读数，原创视频微博是播放数，两样都不显示的微博为 null |
| 评论 | `weibo.posts.comments.list` | 每页约 20 条：正文、评论者、点赞、回复数、时间 |
| 评论下的回复 | `weibo.comments.replies.list` | 每页约 20 条，传评论的 `id` |
| 一个账号的微博 | `weibo.users.posts.list` | 每页约 20 条，新的在前，传用户编号 |
| 热搜榜 | `weibo.trends.list` | 50 个词，带名次和热度 |

## 按任务算多少钱

命令行：`dataxapi call weibo.posts.comments.list url=微博链接 --pages 5 --max-spend 0.01 --out comments.json`。或者跟你的 AI 说：“每小时在微博搜这几个词，把新微博存进一张表。”

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 10 个词每小时一次，一个月 | 7,200 × $0.002 | $14.4 |
| 50 条微博各 5 页评论，约 5,000 条 | 250 × $0.002 | $0.5 |
| 热搜榜每小时一次，一个月 | 720 × $0.002 | $1.44 |

## 要知道的

搜索只收 `query`：新的在前，没有日期和排序。要留记录，就定时跑，按 `id` 存下每条。长微博在搜索和账号列表里是截短的，这两处也没有阅读数，要紧的用 `weibo.posts.get` 再取。游标一小时内有效，失败不收费。只读公开数据，不能发布。怎么让爬虫不被封，这一页不讲。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 微博评论，$0.002 / 次
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# 微博详情，$0.002 / 次
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# 微博实时搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/weibo/posts/search" \
  --data-urlencode "query=新能源汽车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [微博开放平台：微博 API](https://open.weibo.com/wiki/API)
- [微博开放平台：商业数据 API](https://open.weibo.com/wiki/%E5%95%86%E4%B8%9A%E6%95%B0%E6%8D%AEAPI)
- [微博开放平台：Business API 文档](https://open.weibo.com/wiki/Business_API%E6%96%87%E6%A1%A3)

## 接着看

- [微博 MCP：在 Claude、Cursor 里查微博和热搜](weibo-mcp.md)
- [微博数据接口哪里有？帖子、评论、热搜怎么取](weibo-data-apis.md)
- [微博视频的播放量怎么用 API 取？](weibo-video-play-count.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](chinese-social-media-brand-monitoring.md)
- [写论文要采集微博评论、小红书笔记，不会写代码怎么办？](social-media-data-for-thesis-research.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/weibo-scraper-blocked/
