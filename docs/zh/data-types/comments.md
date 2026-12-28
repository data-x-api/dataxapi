# 评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复

取一条内容下面的评论，再取某条评论下的回复：DataXAPI 有 25 个这样的接口，覆盖 14 个平台，一次 $0.002 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来导出评论做口碑分析、找用户痛点、看评论里的地域分布。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| 抖音 | [抖音评论回复](../apis/douyin/comments/replies/list.md) | `douyin.comments.replies.list` | $0.002 / 次 |
| 抖音 | [抖音视频评论](../apis/douyin/videos/comments/list.md) | `douyin.videos.comments.list` | $0.002 / 次 |
| B站 | [B站评论回复](../apis/bilibili/comments/replies/list.md) | `bilibili.comments.replies.list` | $0.002 / 次 |
| B站 | [B站视频评论](../apis/bilibili/videos/comments/list.md) | `bilibili.videos.comments.list` | $0.002 / 次 |
| 快手 | [快手评论回复](../apis/kuaishou/comments/replies/list.md) | `kuaishou.comments.replies.list` | $0.002 / 次 |
| 快手 | [快手作品评论](../apis/kuaishou/videos/comments/list.md) | `kuaishou.videos.comments.list` | $0.002 / 次 |
| Instagram | [Instagram 评论回复](../apis/instagram/comments/replies/list.md) | `instagram.comments.replies.list` | $0.002 / 次 |
| Instagram | [Instagram 帖子评论](../apis/instagram/posts/comments/list.md) | `instagram.posts.comments.list` | $0.002 / 次 |
| TikTok | [TikTok 评论回复](../apis/tiktok/comments/replies/list.md) | `tiktok.comments.replies.list` | $0.002 / 次 |
| TikTok | [TikTok 视频评论](../apis/tiktok/videos/comments/list.md) | `tiktok.videos.comments.list` | $0.002 / 次 |
| 微博 | [微博评论回复](../apis/weibo/comments/replies/list.md) | `weibo.comments.replies.list` | $0.002 / 次 |
| 微博 | [微博评论](../apis/weibo/posts/comments/list.md) | `weibo.posts.comments.list` | $0.002 / 次 |
| 小红书 | [小红书评论回复](../apis/xiaohongshu/comments/replies/list.md) | `xiaohongshu.comments.replies.list` | $0.02 / 次 |
| 小红书 | [小红书笔记评论](../apis/xiaohongshu/notes/comments/list.md) | `xiaohongshu.notes.comments.list` | $0.02 / 次 |
| YouTube | [YouTube 评论回复](../apis/youtube/comments/replies/list.md) | `youtube.comments.replies.list` | $0.002 / 次 |
| YouTube | [YouTube 视频评论](../apis/youtube/videos/comments/list.md) | `youtube.videos.comments.list` | $0.002 / 次 |
| 微信视频号 | [微信视频号作品评论](../apis/wechat_channels/videos/comments/list.md) | `wechat_channels.videos.comments.list` | $0.02 / 次 |
| 微信视频号 | [微信视频号评论回复](../apis/wechat_channels/comments/replies/list.md) | `wechat_channels.comments.replies.list` | $0.015 / 次 |
| 微信公众号 | [微信公众号文章评论](../apis/wechat_mp/articles/comments/list.md) | `wechat_mp.articles.comments.list` | $0.02 / 次 |
| 微信公众号 | [微信公众号评论回复](../apis/wechat_mp/comments/replies/list.md) | `wechat_mp.comments.replies.list` | $0.02 / 次 |
| 知乎 | [知乎回答评论](../apis/zhihu/answers/comments/list.md) | `zhihu.answers.comments.list` | $0.002 / 次 |
| 知乎 | [知乎评论回复](../apis/zhihu/comments/replies/list.md) | `zhihu.comments.replies.list` | $0.002 / 次 |
| Facebook | [Facebook 帖子评论](../apis/facebook/posts/comments/list.md) | `facebook.posts.comments.list` | $0.002 / 次 |
| X（推特） | [X 帖子回复列表](../apis/x/posts/replies/list.md) | `x.posts.replies.list` | $0.002 / 次 |
| Reddit | [Reddit 帖子评论](../apis/reddit/posts/comments/list.md) | `reddit.posts.comments.list` | $0.002 / 次 |

## 每个接口给什么

- **抖音评论回复**：按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间。
- **B站评论回复**：按评论编号和它所在视频的 BV 号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间。
- **B站视频评论**：按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间。
- **抖音视频评论**：按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间。
- **快手评论回复**：按评论编号和它所在的作品编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间、IP 属地。
- **快手作品评论**：按作品编号取一页快手视频的一级评论：正文、评论者、点赞数、发布时间、IP 属地。
- **Facebook 帖子评论**：按帖子编号取一页 Facebook 帖子或 Reel 下的评论：正文、评论者、心情数、回复数、发布时间。
- **Instagram 评论回复**：按评论编号和它所在的帖子短码取一页回复：正文、回复者、发布时间。
- **Instagram 帖子评论**：按帖子短码或链接取一页 Instagram 评论，每页约 15 条，最新在前：正文、评论者、点赞数、发布时间。
- **TikTok 评论回复**：按评论编号和它所在的视频编号取一页回复，每页 20 条：正文、回复者、点赞数、发布时间、回复的是哪一条。
- **TikTok 视频评论**：按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数、发布时间。
- **微博评论回复**：按评论编号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间、IP 属地。
- **微博评论**：按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地。
- **X 帖子回复列表**：按帖子编号取一页这条 X 帖子下面的回复，按平台的相关度排。
- **小红书评论回复**：按评论编号和它所在的笔记编号取一页回复：正文、回复者、点赞数、发布时间、回复的是哪一条。
- **小红书笔记评论**：按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间。
- **YouTube 评论回复**：用评论列表给的回复标识，取一页这条 YouTube 评论下的回复：正文、回复者、点赞数。
- **YouTube 视频评论**：按视频编号或链接取一页 YouTube 评论，可按热门或最新排：正文、评论者、点赞数、回复数，以及取回复用的标识。
- **微信视频号作品评论**：按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地。
- **微信公众号文章评论**：按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶。
- **微信公众号评论回复**：按评论编号和文章链接取公众号文章一条评论下面的回复：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条。
- **微信视频号评论回复**：按评论编号和作品编号取一页视频号评论下面的回复（二级评论）：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条。
- **Reddit 帖子评论**：按帖子编号或链接取一页 Reddit 评论：正文、评论者、得分、回复数、发布时间，含前几层回复。
- **知乎回答评论**：按回答编号取一页知乎评论：正文、评论者、点赞数、回复数、发布时间、IP 属地。
- **知乎评论回复**：按一级评论的编号取一页它下面的回复：正文、回复者、点赞数、回复的是哪一条、IP 属地。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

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

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
