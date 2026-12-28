# 快手 did、kww 是什么

截至 2026 年，did 是快手网页版上的一个 Cookie，kww 是它部分请求上带的值。我们没有查到快手的公开说明；有文章把 did 说成设备编号，有个开源客户端发送的 kww 取自名为 kwfv1 的 Cookie。用数据接口都不用处理：一条视频详情 $0.002。DataXAPI 有十几个快手接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |
| 按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间 | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 / 次；sort=popular 时 $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么会遇到

自己写程序读快手时会遇到。DouyinLiveRecorder 的快手请求带着 `did=web_…` 这样的 Cookie。直播客户端 dart_simple_live 从 Cookie 里读 `did`，并发送 `Kww` 请求头，代码注释说 `kwfv1` 是快手网页端生成的值。KS-Downloader 要的是快手网页版 Cookie，并说明不用登录。它们怎么生成，这里不讲。

## 不想管它们怎么办

每件事一次调用，不用你的 Cookie。按链接取视频：`kuaishou.videos.get`，$0.002。取评论：`kuaishou.videos.comments.list`，一页 $0.002。搜索：`kuaishou.videos.search`，一页 $0.02。取账号的视频：`kuaishou.users.videos.list`，一页 $0.02。5 个词每天各搜一页，一个月 $3；100 条视频的第一页评论是 $0.2。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手作品详情，$0.002 / 次
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# 快手作品评论，$0.002 / 次
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc'

# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 快手作品评论连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.videos.comments.list 'id=3x5pf8ia4zc76tc' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`kuaishou.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 作者 | 人… |
| 赞 | 214,274 |
| 评论 | 2,420 |
| 分享 | 1,615 |
| 播放 | 4,677,862 |
| 发布时间 (UTC) | 2026-10-07 02:29 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- dart_simple_live：快手客户端代码
- DouyinLiveRecorder：请求头
- KS-Downloader 的 README
- 一篇把 did 说成设备识别码的文章

## 接着看

- [快手 MCP：在 Claude、Cursor 里查快手数据](kuaishou-mcp.md)
- [快手作品是视频还是图集，接口怎么区分？](kuaishou-photo-set-vs-video.md)
- [快手数据接口有哪些？视频、用户、评论怎么取](kuaishou-data-apis.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](social-listening-api-china.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](one-key-china-social-data-api.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kuaishou-did-kww/
