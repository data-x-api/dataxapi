# 快手作品 ID、用户 ID 怎么找？短链接怎么转

作品编号是作品网页链接 kuaishou.com/short-video/ 后面 3x 开头的那一段；用户编号是一串数字，不是快手号。手里只有 v.kuaishou.com 短链接或整段分享文字，原样交给 DataXAPI 的作品详情接口就行，一次 $0.002，返回里带作品编号和作者编号。DataXAPI 有十几个快手接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |
| 按用户编号取快手用户资料：显示名、快手号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 / 次 |
| 按搜索词取一页快手账号，可只看认证账号或正在直播的账号、按性别筛选、按粉丝数排序：用户编号、显示名、快手号、简介、粉丝数等 | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 / 次 |
| 按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在的作品编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间、IP 属地 | [`kuaishou.comments.replies.list`](../apis/kuaishou/comments/replies/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两种编号长什么样？

评论编号在评论接口的返回里，取回复时要和作品编号一起传。

| 编号 | 例子 | 从哪来 |
| --- | --- | --- |
| 作品编号 | `3x5pf8ia4zc76tc` | `kuaishou.com/short-video/3x…`；搜索和作品列表的 `id` |
| 用户编号 | `917792206` | 作品的 `author.id`，或账号搜索的结果 |
| 快手号 | 账号自己设的名字 | 不能直接用；先用 `kuaishou.users.search` 换成用户编号 |

## 分享文字怎么用？

App 里复制出来的是“……点击链接，打开【快手】直接观看！”这样一整段，不用自己挑出链接，整段放进 `url` 即可；短链接由我们打开一次，看它跳到哪条视频。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手作品详情，$0.002 / 次
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# 快手用户资料，$0.02 / 次
npx dataxapi call kuaishou.users.get 'id=917792206'

# 快手用户搜索，$0.02 / 次
npx dataxapi call kuaishou.users.search 'query=人民日报'

# 快手用户搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.users.search 'query=人民日报' --pages 5 --max-spend 0.1 --out 结果.json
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

## 接着看

- [快手数据接口有哪些？视频、用户、评论怎么取](kuaishou-data-apis.md)
- [快手 MCP：在 Claude、Cursor 里查快手数据](kuaishou-mcp.md)
- [快手作品是视频还是图集，接口怎么区分？](kuaishou-photo-set-vs-video.md)
- [怎么批量查账号和评论的 IP 属地？8 个平台 28 个接口逐项对照](ip-location-by-platform.md)
- [社媒数据接口常见问题：按平台说清能取什么、不能取什么](social-media-data-api-faq.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kuaishou-video-user-id/
