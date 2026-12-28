# B 站评论怎么批量导出

1,000 条评论约 $0.1：按 BV 号一页页调 bilibili.videos.comments.list，每页 20 条、$0.002，写成表格。回复要另调一个接口。弹幕数也能取。DataXAPI 有十几个B站接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在视频的 BV 号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间 | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么做

装了 uv 的一行就行：`uvx bilibili-comments-export BV号 --pages 50` 直接存成 CSV，加 `--replies` 连回复一起，先报价再取。这是我们开源的 [bilibili-comments-export](https://github.com/data-x-api/bilibili-comments-export)。

一条视频，200 条以内：`dataxapi run comments platform=bilibili id=BV号 pages=10 --out comments.csv`，写出一张表：评论编号、正文、评论者、点赞、回复数、时间，$0.02。一轮不超过 10 页。

更多的话：`dataxapi call bilibili.videos.comments.list id=BV号 --pages 50 --max-spend 0.1 --out comments.json`，约 1,000 条、$0.1，结果是 JSON，几行代码或者你的 AI 就能转成 CSV 或 Excel。写代码就把 `page.next_cursor` 作为 `cursor` 传回去，直到 `page.has_more` 为 false，游标一小时内有效。

评论接口要 BV 号，`BV1` 开头共 12 位，视频地址里就有。手里只有 b23.tv 短链接，用 `bilibili.videos.get` 传链接就能拿到，$0.002。

## 回复，和很多条视频

评论按热门排在前。回复要评论的 `id` 和 `post_id`，评论列表里都有。找视频：UP 主的用 `bilibili.users.videos.list`，每页约 30 条；话题的用 `bilibili.videos.search`，每页约 20 条。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 一条视频 1,000 条评论 | 50 × $0.002 | $0.1 |
| 50 条评论下各取一页回复 | 50 × $0.002 | $0.1 |
| 一位 UP 主的 10 条视频，各 5 页评论 | 1 × $0.002 + 50 × $0.002 | $0.102 |

## 弹幕

弹幕数加 `view=full` 就有：`bilibili.users.videos.list` 的每条视频和 `bilibili.videos.get` 都在 `ext.danmaku` 里给。

## 要知道的

要从表里看大家想要什么、抱怨什么，让 AI 分类，写出现次数和一句原话，先按点赞排。分享时去掉评论者昵称。DataXAPI 只读公开数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站评论回复，$0.002 / 次
npx dataxapi call bilibili.comments.replies.list 'id=316663705296' 'post_id=BV1iWtR6pEFP'

# B站视频详情，$0.002 / 次
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# B站视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`bilibili.videos.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 贵公司财务真是一个充满挑战性的岗位… | 碎… | 730 | 16 | 2026-10-09 09:14 |
| tim,和lks一起出一期互相锐评对方的图一乐！这个点子怎么样？… | 头… | 231 | 4 | 2026-10-09 10:13 |
| 强烈建议Tim去搞个自动炒菜机，上次关注这个行业已经是五六年前了… | 怪… | 692 | 60 | 2026-10-09 09:19 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [B 站视频评论怎么按最新时间取？](bilibili-comments-newest-first.md)
- [B站 API 有哪些？视频、评论、UP 主数据怎么取](bilibili-data-apis.md)
- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](bilibili-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测](social-media-api-token-benchmark.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-bilibili-comments/
