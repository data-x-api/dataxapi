# 快手 MCP：在 Claude、Cursor 里查快手数据

DataXAPI 的 MCP 服务里有十几个快手接口：视频和账号搜索、作品详情、评论和回复、账号作品、热榜。接进 Claude、Cursor 或 ChatGPT 后用一句话查，不用你的快手账号和设备，作品详情一次 $0.002。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 / 次 |
| 按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间 | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 / 次；sort=popular 时 $0.002 / 次 |
| 取快手热榜：50 个热点词连同平台置顶的条目，带名次和热度 | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 / 次 |
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在 AI 里能问快手的什么？

贴作品链接或整段分享文字都行，AI 会原样交给接口。

| 你说 | 它调的接口 |
| --- | --- |
| 快手上讲“露营装备”的视频，列播放最多的 | `kuaishou.videos.search` |
| 这条作品的评论里大家关心什么 | `kuaishou.videos.comments.list` |
| 这个账号最热门的 20 个作品 | `kuaishou.users.videos.list` |
| 快手现在的热榜 | `kuaishou.trends.list` |

## 要知道的

用户编号是一串数字，不是快手号；只知道快手号时，先用账号搜索找到编号。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 快手作品评论，$0.002 / 次
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

# 快手用户作品，$0.02 / 次；sort=popular 时 $0.002 / 次
npx dataxapi call kuaishou.users.videos.list 'id=917792206'

# 快手视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`kuaishou.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 顺… | 0 | 0 | 0 | 4 | 2026-10-10 23:04 |
| 顺… | 0 | 0 | 0 | 23 | 2026-10-09 22:45 |
| 顺… | 0 | 0 | 0 | 48 | 2026-10-10 03:01 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [快手数据接口有哪些？视频、用户、评论怎么取](kuaishou-data-apis.md)
- [快手作品是视频还是图集，接口怎么区分？](kuaishou-photo-set-vs-video.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](social-listening-api-china.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](one-key-china-social-data-api.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kuaishou-mcp/
