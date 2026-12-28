# 一个账号发过什么：各平台账号作品列表接口

给一个账号，从新到旧一页页取它发过的内容：DataXAPI 有 19 个这样的接口，覆盖 17 个平台，一次 $0.002 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来导出对标账号的全部作品、每天盯同行更新。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| 知乎 | [知乎用户回答](../apis/zhihu/users/answers/list.md) | `zhihu.users.answers.list` | $0.002 / 次 |
| 知乎 | [知乎用户文章](../apis/zhihu/users/articles/list.md) | `zhihu.users.articles.list` | $0.002 / 次 |
| 知乎 | [知乎用户想法](../apis/zhihu/users/pins/list.md) | `zhihu.users.pins.list` | $0.002 / 次 |
| B站 | [B站用户投稿](../apis/bilibili/users/videos/list.md) | `bilibili.users.videos.list` | $0.002 / 次 |
| 抖音 | [抖音用户视频](../apis/douyin/users/videos/list.md) | `douyin.users.videos.list` | $0.002 / 次 |
| 快手 | [快手用户作品](../apis/kuaishou/users/videos/list.md) | `kuaishou.users.videos.list` | $0.02 / 次；sort=popular 时 $0.002 / 次 |
| Telegram | [Telegram 频道消息](../apis/telegram/channels/messages/list.md) | `telegram.channels.messages.list` | $0.002 / 次 |
| Facebook | [Facebook 主页帖子](../apis/facebook/pages/posts/list.md) | `facebook.pages.posts.list` | $0.002 / 次 |
| LinkedIn | [LinkedIn 公司帖子](../apis/linkedin/companies/posts/list.md) | `linkedin.companies.posts.list` | $0.002 / 次 |
| Threads | [Threads 用户帖子](../apis/threads/users/posts/list.md) | `threads.users.posts.list` | $0.002 / 次 |
| Instagram | [Instagram 用户帖子](../apis/instagram/users/posts/list.md) | `instagram.users.posts.list` | $0.002 / 次 |
| TikTok | [TikTok 用户作品](../apis/tiktok/users/videos/list.md) | `tiktok.users.videos.list` | $0.002 / 次 |
| 微博 | [微博用户微博](../apis/weibo/users/posts/list.md) | `weibo.users.posts.list` | $0.002 / 次 |
| X（推特） | [X 用户帖子列表](../apis/x/users/posts/list.md) | `x.users.posts.list` | $0.002 / 次 |
| 小红书 | [小红书用户笔记](../apis/xiaohongshu/users/notes/list.md) | `xiaohongshu.users.notes.list` | $0.02 / 次 |
| YouTube | [YouTube 频道视频](../apis/youtube/channels/videos/list.md) | `youtube.channels.videos.list` | $0.002 / 次 |
| 微信视频号 | [微信视频号用户作品](../apis/wechat_channels/users/videos/list.md) | `wechat_channels.users.videos.list` | $0.02 / 次 |
| 微信公众号 | [微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md) | `wechat_mp.accounts.articles.list` | $0.02 / 次 |
| Reddit | [Reddit 用户帖子](../apis/reddit/users/posts/list.md) | `reddit.users.posts.list` | $0.002 / 次 |

## 每个接口给什么

- **B站用户投稿**：按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间。
- **抖音用户视频**：按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间。
- **快手用户作品**：按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间。
- **Telegram 频道消息**：按账号名取一页公开 Telegram 频道的消息，从最新的开始：正文、发布时间、浏览数、图片。
- **Facebook 主页帖子**：按主页的编号、账号名或链接取一页 Facebook 主页发的帖子：正文、发布时间、点赞（全部心情）数、评论数、图片。
- **LinkedIn 公司帖子**：按公司的账号名或链接取 LinkedIn 公司主页上公开展示的最近帖子（最多 10 条）：编号、链接、正文、发布时间。
- **Threads 用户帖子**：按账号名取一个 Threads 用户最近发的帖子：正文、发布时间、点赞、回复、转发、图片。
- **Instagram 用户帖子**：按账号名取一页 Instagram 用户发布的帖子，每页 12 条，可只要 Reels：文案、点赞评论播放数、发布时间、图片和视频地址，联名帖的其他作者。
- **TikTok 用户作品**：按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排。
- **微博用户微博**：按用户编号取一页该用户主页上的微博（原创和转发），新的在前：正文（长微博在这里是截短的）、点赞、评论、转发数、视频播放数、图片、话题、IP 属地、是否置顶。
- **X 用户帖子列表**：按账号名取一页该 X 用户主页上的帖子，从最新的开始。
- **小红书用户笔记**：按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶。
- **YouTube 频道视频**：按频道编号或账号名取一页该 YouTube 频道的视频或 Shorts，可按最新或最热排：标题、简介、发布时间、播放数、点赞数、时长。
- **微信视频号用户作品**：按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长。
- **微信公众号文章列表**：按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面。
- **Reddit 用户帖子**：按用户名取一页该 Reddit 用户发布的帖子，从最新的开始。
- **知乎用户回答**：按主页地址里的用户名取一页该知乎用户写的回答，从最新的开始。
- **知乎用户文章**：按主页地址里的用户名取一页该知乎用户写的专栏文章，从最新的开始。
- **知乎用户想法**：按主页地址里的用户名取一页该知乎用户发的想法，从最新的开始：正文、图片、发布时间、点赞、评论、收藏、转发数。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 小红书用户笔记，$0.02 / 次
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# B站用户投稿，$0.002 / 次
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# 抖音用户视频连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.users.videos.list` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁能拒绝深夜失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 9,137 | 822 | 2,501 | 2026-10-28 13:00 |
| 在如此极寒的天气下，居住在这样的庇护所中生存一晚，你愿意… | 荒… | 21,391 | 3,387 | 3,403 | 2026-10-26 13:30 |
| 谁能拒绝晚上失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 15,242 | 5,902 | 3,202 | 2026-10-25 13:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
