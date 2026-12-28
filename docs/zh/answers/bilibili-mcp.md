# B站 MCP：在 Claude、Cursor 里查 B站视频和评论

DataXAPI 的 MCP 服务里有十几个 B 站接口：视频搜索、视频详情、评论和回复、UP 主和投稿、综合热门和热搜。接进 Claude、Cursor 或 ChatGPT 后用一句话查，每次 $0.002，不用你的账号，也不用处理 wbi 签名。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |
| 取 B 站当前的热搜词榜，最多 50 个词，带名次、热度和榜单上显示的那句话 | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 / 次 |
| 取一页 B 站综合热门视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、分区、IP 属地、推荐理由 | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在 AI 里能问 B站的什么？

贴视频链接、b23.tv 短链接或 BV 号都行。

| 你说 | 它调的接口 |
| --- | --- |
| B站上播放最多的“机械键盘”测评视频，列 20 个 | `bilibili.videos.search` |
| 这个视频的热门评论在说什么 | `bilibili.videos.comments.list` |
| 这个 UP 主最近 30 个投稿的播放和弹幕数 | `bilibili.users.videos.list` |
| B站现在的热搜和综合热门 | `bilibili.trends.list`、`bilibili.videos.trending` |

## 要知道的

只读公开数据，不能投稿、评论或发弹幕。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频搜索，$0.002 / 次
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站用户投稿，$0.002 / 次
npx dataxapi call bilibili.users.videos.list 'id=8047632'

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

## 接着看

- [B站 API 有哪些？视频、评论、UP 主数据怎么取](bilibili-data-apis.md)
- [B 站评论怎么批量导出](export-bilibili-comments.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [B 站视频评论怎么按最新时间取？](bilibili-comments-newest-first.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/bilibili-mcp/
