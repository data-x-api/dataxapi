# 怎么批量查账号和评论的 IP 属地？8 个平台 28 个接口逐项对照

28 个接口带 IP 属地，都在完整档的 ext.ip_location 里，请求加 view=full：抖音、小红书、公众号、视频号、微博、知乎、快手的账号或评论，B 站的视频，给的是平台显示的省份，海外为国家；下表逐个平台列出哪个接口有。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |
| 按视频号账号编号取资料：名称、简介、头像、IP 属地、作品数 | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 / 次 |
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按主页地址里的用户名取知乎用户资料：显示名、一句话介绍、是否认证、是不是机构号、粉丝数、回答数、文章数、IP 属地 | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 / 次 |
| 按回答编号取一页知乎评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 / 次 |

出错、超时不收费。这里列了 12 个，参数和返回字段点接口编号看。

## 哪些接口有？

表里 27 个，另一个是视频号账号资料的备用版。

| 平台 | 账号 | 内容和评论 |
| --- | --- | --- |
| 抖音 | `douyin.users.get` | `douyin.videos.comments.list`、`douyin.comments.replies.list` |
| 小红书 | `xiaohongshu.users.get` | `xiaohongshu.notes.get`、`xiaohongshu.videos.get`、`xiaohongshu.notes.comments.list` |
| 公众号 | `wechat_mp.accounts.get` | `wechat_mp.articles.get`（发文属地）、`wechat_mp.articles.comments.list`、`wechat_mp.comments.replies.list` |
| 视频号 | `wechat_channels.users.get` | `wechat_channels.videos.comments.list`、`wechat_channels.comments.replies.list` |
| 微博 | — | `weibo.posts.get`、`weibo.posts.search`、`weibo.users.posts.list`、`weibo.posts.comments.list`、`weibo.comments.replies.list` |
| 知乎 | `zhihu.users.get` | `zhihu.answers.comments.list`、`zhihu.comments.replies.list` |
| 快手 | `kuaishou.users.get` | `kuaishou.videos.comments.list`、`kuaishou.comments.replies.list` |
| B 站 | — | `bilibili.videos.get`、`bilibili.videos.trending` |

## 给的是什么写法？

平台显示什么就给什么：国内一般是省份，海外是国家。小红书给的是英文写法（省份的拼音或英文名），App 里显示中文；抖音账号的属地去掉了“IP属地：”几个字。账号没显示、或者知乎平台开始显示属地之前的老评论，为 null。城市一级平台不显示，取不到。

## 批量统计怎么做？

评论类接口一页一次调用，翻页取完再按 `ext.ip_location` 分组计数；账号类一个账号一次调用。抖音评论一页 $0.002，小红书评论一页 $0.02，失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这个品牌话题下，抖音、小红书、微博各取前 300 条评论，按 IP 属地统计各省人数，三个平台并排比较”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音用户资料，$0.002 / 次
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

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

- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](chinese-social-media-brand-monitoring.md)
- [写论文要采集微博评论、小红书笔记，不会写代码怎么办？](social-media-data-for-thesis-research.md)
- [公众号、视频号 MCP：在 Claude、Cursor 里查微信数据](wechat-mcp.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/ip-location-by-platform/
