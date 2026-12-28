# B站 API 有哪些？视频、评论、UP 主数据怎么取

B 站开放平台给 UP 主管理自己频道用，权限里没有搜索；要按关键词找视频、读任一视频的详情和评论、任一 UP 主的投稿和热门榜，用第三方数据接口。DataXAPI 有十几个 B 站接口，每次 $0.002 起，不用你的账号和 Cookie，也不用处理 wbi 签名。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按用户编号取 B 站用户资料：昵称、签名、头像、是否认证和认证说明、粉丝数、关注数、投稿视频数、累计获赞、账号等级等 | [`bilibili.users.get`](../apis/bilibili/users/get.md) | $0.002 / 次 |
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |
| 取一页 B 站综合热门视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、分区、IP 属地、推荐理由 | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 / 次 |
| 取 B 站当前的热搜词榜，最多 50 个词，带名次、热度和榜单上显示的那句话 | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## B 站有官方 API 吗？

有。B 站开放平台列出的权限是 `USER_INFO`、`USER_DATA`、`ARC_BASE`、`ARC_DATA`、`ATC_DATA` 和 `LIVE_ROOM_DATA`，对应授权用户自己的资料、数据、视频、专栏和直播间，其中没有搜索。

网页上那些不登录也能调的接口要 wbi 签名，频率一高返回 412 或 -352。

## DataXAPI 的 B 站接口能取什么？

视频用 BV 号（BV1 开头共 12 位），也可以原样粘贴视频链接或 b23.tv 短链接；UP 主用用户编号（mid），就是空间链接 space.bilibili.com/ 后面的数字。

| 想取 | 接口 | 返回 |
| --- | --- | --- |
| 按关键词找视频 | `bilibili.videos.search` | 标题、UP 主、播放、点赞、收藏、评论数；可按最新或播放最多排 |
| 一个视频 | `bilibili.videos.get` | 播放、点赞、投币、收藏、弹幕数、时长 |
| 评论和回复 | `bilibili.videos.comments.list`、`bilibili.comments.replies.list` | 热门的在前，带点赞和回复数 |
| UP 主和投稿 | `bilibili.users.get`、`bilibili.users.videos.list` | 粉丝数、投稿数；投稿新的在前，一页约 30 条 |
| 热门和热搜 | `bilibili.videos.trending`、`bilibili.trends.list` | 综合热门视频，热搜词最多 50 个 |

## 一次调研多少钱？

搜 3 页视频，再取前 30 个视频各 2 页评论：3 + 60 = 63 次，每次 $0.002，共 $0.126。100 个 UP 主每周查一次投稿，一个月约 400 次，$0.8。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频搜索，$0.002 / 次
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# B站视频详情，$0.002 / 次
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`bilibili.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [B 站开放平台：权限列表](https://member.bilibili.com/arcopen/user/config/scopetype)

## 接着看

- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](bilibili-mcp.md)
- [B 站评论怎么批量导出](export-bilibili-comments.md)
- [B 站视频评论怎么按最新时间取？](bilibili-comments-newest-first.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/bilibili-data-apis/
